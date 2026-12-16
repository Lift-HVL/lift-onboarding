from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "support"))
import sim
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assignment_02.main import update
from mavlink.vehicle_state import VehicleState


class Flight:
    def __init__(self):
        self.vehicle = VehicleState()
        self.since = None

    def step(self, msg):
        # TODO 1: Oppdater self.vehicle med update fra oppgave 2.
        # TODO 2: Under 4,5 m, nullstill self.since og returner "CLIMB".
        # TODO 3: Lagre første tidspunkt over grensen. Vent 10 s i "HOLD".
        # TODO 4: Returner "LAND" når ventetiden er over.
        raise NotImplementedError("Fullfør Flight.step")


if __name__ == "__main__":
    sim.exercise(Flight().step)
