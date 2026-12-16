from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "support"))
import sim
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from assignment_02.main import update
from assignment_05.main import FSM, generate_event, State
from mavlink.vehicle_state import VehicleState


def square(side):
    # TODO 1: Fire punkter i NED-planet, siste punkt er start.
    return []


class Mission:
    def __init__(self):
        self.vehicle = VehicleState()
        self.controller = FSM()
        self.since = None

    def step(self, msg):
        # TODO 2: Kall update og beregn tid i HOLD med self.vehicle.time_s.
        # TODO 3: Lag en hendelse med generate_event og send den til handle.
        # TODO 4: Returner fasens navn. Når ventingen er ferdig, velg "ROUTE".
        raise NotImplementedError("Fullfør Mission.step")


if __name__ == "__main__":
    points = square(6)
    if len(points) != 4:
        raise SystemExit("Ruten må ha fire punkter.")
    sim.exercise(Mission().step, points)
