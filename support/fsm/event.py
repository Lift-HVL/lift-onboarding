from enum import Enum, auto


class Event(Enum):
    BELOW = auto()
    REACHED = auto()
    TIME_UP = auto()
