from enum import Enum, auto


class State(Enum):
    CLIMB = auto()
    HOLD = auto()
    DONE = auto()
