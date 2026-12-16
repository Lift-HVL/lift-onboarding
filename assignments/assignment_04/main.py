from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "support"))
import sim


def route():
    # TODO: Legg inn tre (nord, øst)-punkter relativt til start.
    return []

if __name__ == "__main__":
    points = route()
    if len(points) != 3:
        raise SystemExit("Fyll inn tre punkter i route().")
    sim.fly(sim.wait_at_height(2), points)
