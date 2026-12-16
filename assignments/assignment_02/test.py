from types import SimpleNamespace
from main import VehicleState, update


def message(kind="GLOBAL_POSITION_INT", system=1, component=1, h=1250, v=-50, t=2500):
    return SimpleNamespace(get_type=lambda: kind, get_srcSystem=lambda: system,
                           get_srcComponent=lambda: component, relative_alt=h,
                           vz=v, time_boot_ms=t, alt=150000)


state = VehicleState()
assert update(state, message()) is True, "En gyldig måling skal gi True"
assert state == VehicleState(1.25, 0.5, 2.5), f"Sjekk enheter og fortegn: {state}"
for msg in (message("HEARTBEAT", h=0), message(system=2, h=0), message(component=2, h=0)):
    assert update(state, msg) is False, "Feil avsender eller meldingstype"
    assert state == VehicleState(1.25, 0.5, 2.5), "Ignorerte meldinger endret state"
assert update(state, message(h=-80, v=120, t=3500)) is True
assert state == VehicleState(-0.08, -1.2, 3.5), f"Siste måling mangler: {state}"
print("OK · meldingsfilter og VehicleState")
