from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "support"))
from mavlink.client import MAVLinkClient
from mavlink.vehicle_state import VehicleState
import time


def update(state: VehicleState, msg) -> bool:
    # TODO 1: Returner False for andre meldingstyper og avsendere.
    # TODO 2: Oppdater altitude_relative_m, climb_rate_m_s og time_s på state.
    # TODO 3: Returner True når du har behandlet en posisjonsmelding.
    raise NotImplementedError("Fullfør update")


class TelemetryClient(MAVLinkClient):
    def _apply_message(self, state, message, now):
        super()._apply_message(state, message, now)
        update(state, message)


def main():
    state = VehicleState()
    client = TelemetryClient()
    count = 0
    deadline = time.monotonic() + 20
    try:
        while count < 10 and time.monotonic() < deadline:
            previous = state.time_s
            client.drain(state, time.monotonic())
            if state.time_s != previous:
                count += 1
                print(f"{state.time_s:.2f} s  {state.altitude_relative_m:.2f} m  {state.climb_rate_m_s:.2f} m/s")
            time.sleep(0.05)
        if count < 10:
            print("For få målinger. Sjekk simulatoren og meldingsfilteret.")
    finally:
        client.close()


if __name__ == "__main__":
    main()
