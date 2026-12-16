"""MAVLink i den lokale kurs-VM-en."""
from pymavlink import mavutil


class MAVLinkClient:
    def __init__(self):
        self.connection = mavutil.mavlink_connection(
            "udpin:127.0.0.1:14552", source_system=254
        )

    def drain(self, state, now):
        count = 0
        while True:
            msg = self.connection.recv_match(blocking=False)
            if msg is None:
                return count
            if msg.get_type() != "BAD_DATA":
                self._apply_message(state, msg, now)
                count += 1

    def _apply_message(self, state, message, now):
        if message.get_type() == "HEARTBEAT" and message.get_srcSystem() == 1 and message.get_srcComponent() == 1:
            state.connected = True
            state.last_heartbeat_time = now

    def close(self):
        self.connection.close()
