"""Lokal Iris-simulator. Kjør bare mot kursets SITL-instans."""
import time
import math
from pymavlink import mavutil

def connect():
    return mavutil.mavlink_connection("udpin:127.0.0.1:14552", source_system=254)

def receive(link, kind, accept=lambda m: True, timeout=12):
    deadline = time.monotonic()+timeout
    while time.monotonic()<deadline:
        m = link.recv_match(type=kind, blocking=True, timeout=1)
        if m and m.get_srcSystem()==1 and m.get_srcComponent()==1 and accept(m):
            return m
    raise TimeoutError(f"No matching {kind}. Check Gazebo Play and the SITL terminal.")


def exercise(step, route=()):
    """Kjør en kort prøve med syntetiske data før den lokale simuleringen."""
    from types import SimpleNamespace
    sample = SimpleNamespace(get_type=lambda: "GLOBAL_POSITION_INT",
                             get_srcSystem=lambda: 1, get_srcComponent=lambda: 1,
                             relative_alt=0, vz=0, time_boot_ms=0)
    if step(sample) != "CLIMB":
        raise ValueError("Første fase skal være CLIMB")
    fly(None, route, finish="ROUTE" if route else "LAND", step=step)


def fly(phase, route=(), finish="LAND", step=None):
    # Punktene er absolutte forskyvninger fra startposisjonen, i meter.
    points = list(route)
    if len(points)>5 or any(not (-10 <= n <= 10 and -10 <= e <= 10) for n,e in points):
        raise ValueError("Hold ruten innenfor øvingsområdet.")
    link=connect()
    try:
        m=mavutil.mavlink
        receive(link,"HEARTBEAT",lambda h: h.autopilot==m.MAV_AUTOPILOT_ARDUPILOTMEGA
                and h.type==m.MAV_TYPE_QUADROTOR)
        run(link,m,phase,points,finish,step=step)
    finally:
        link.close()

def run(link,m,phase,points,finish,step=None):
    # Only proceed after the local simulator reports a simulation parameter.
    link.mav.param_request_read_send(1,1,b"SIM_SPEEDUP",-1)
    receive(link, "PARAM_VALUE", lambda p: p.param_id=="SIM_SPEEDUP")
    armed = lambda h: bool(h.base_mode & m.MAV_MODE_FLAG_SAFETY_ARMED)
    if armed(receive(link,"HEARTBEAT")):
        raise RuntimeError("Start with a fresh, disarmed simulation.")
    def mode(name):
        code=link.mode_mapping()[name]
        link.set_mode(code)
        receive(link,"HEARTBEAT",lambda h:h.custom_mode==code)
    def command(cmd,*args):
        link.mav.command_long_send(1,1,cmd,0,*args)
        ack=receive(link,"COMMAND_ACK",lambda a:a.command==cmd)
        if ack.result not in (m.MAV_RESULT_ACCEPTED,m.MAV_RESULT_IN_PROGRESS):
            raise RuntimeError(f"Command {cmd} refused ({ack.result}). Check SITL messages and GPS readiness.")
    base=receive(link,"LOCAL_POSITION_NED")
    mode("GUIDED")
    try:
        command(m.MAV_CMD_COMPONENT_ARM_DISARM,1,0,0,0,0,0,0)
        receive(link,"HEARTBEAT",armed)
        command(m.MAV_CMD_NAV_TAKEOFF,0,0,0,0,0,0,5)

        state, start = "CLIMB", None
        deadline=time.monotonic()+150
        while time.monotonic()<deadline:
            pos=receive(link,"GLOBAL_POSITION_INT",timeout=6)
            height=pos.relative_alt/1000
            now=pos.time_boot_ms/1000
            elapsed=0 if start is None else now-start
            state=step(pos) if step else phase(state,height,elapsed)
            print(f"{state:6}  {height:.2f} m  {elapsed:.1f} s")
            if state==finish:
                break
            if state=="CLIMB":
                start=None
            elif state=="HOLD":
                if start is None:
                    start=now
            else:
                raise ValueError("Ukjent tilstand")
        else:
            raise TimeoutError("Tidsgrense for stigning og venting")
        for north,east in points:
            x,y=base.x+north,base.y+east
            print(f"Mål fra start: N {north} m, Ø {east} m")
            until=time.monotonic()+45
            while time.monotonic()<until:
                p=receive(link,"LOCAL_POSITION_NED",timeout=6)
                link.mav.set_position_target_local_ned_send(
                    p.time_boot_ms,1,1,m.MAV_FRAME_LOCAL_NED,3576,
                    x,y,base.z-5,0,0,0,0,0,0,0,0)
                if math.hypot(p.x-x,p.y-y)<0.6:
                    print(f"Nådd: N {p.x-base.x:.1f} m, Ø {p.y-base.y:.1f} m")
                    break
            else:
                raise TimeoutError("Punkt ikke nådd")
    finally:
        print("Ber simulatoren lande")
        mode("LAND")
    receive(link,"HEARTBEAT",lambda h:not armed(h),timeout=90)
    print("SITL: motorene er av.")

def wait_at_height(seconds):
    def phase(state,h,t):
        if h<4.5:
            return "CLIMB"
        return "HOLD" if t<seconds else "LAND"
    return phase
