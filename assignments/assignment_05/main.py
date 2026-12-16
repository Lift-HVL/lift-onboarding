from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "support"))
import sim
from fsm.event import Event
from fsm.states import State


def generate_event(height, elapsed):
    # TODO: Velg Event.BELOW, Event.REACHED eller Event.TIME_UP.
    raise NotImplementedError("Fullfør generate_event")


class FSM:
    def __init__(self):
        self.state = State.CLIMB

    def handle(self, event):
        # TODO: Oppdater self.state fra hendelsen. DONE er endelig.
        raise NotImplementedError("Fullfør FSM.handle")
        return self.state


if __name__ == "__main__":
    controller = FSM()

    def step(state, height, elapsed):
        event = generate_event(height, elapsed)
        phase = controller.handle(event)
        return "LAND" if phase is State.DONE else phase.name

    step("CLIMB", 0, 0)
    sim.fly(step)
