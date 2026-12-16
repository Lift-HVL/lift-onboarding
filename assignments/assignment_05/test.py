from main import FSM, State, Event, generate_event

controller = FSM()
for height, seconds, event, expected in [
    (4.49, 0, Event.BELOW, State.CLIMB),
    (4.5, 0, Event.REACHED, State.HOLD),
    (5, 9.9, Event.REACHED, State.HOLD),
    (4, 11, Event.BELOW, State.CLIMB),
    (5, 0, Event.REACHED, State.HOLD),
    (5, 10, Event.TIME_UP, State.DONE),
    (0, 0, Event.BELOW, State.DONE),
]:
    actual = generate_event(height, seconds)
    assert actual == event, f"{height} m, {seconds} s: ventet {event}, fikk {actual}"
    result = controller.handle(actual)
    assert result == expected and controller.state == expected, f"{actual}: ventet {expected}, fikk {result}"
print("OK · 7 hendelser og overganger")
