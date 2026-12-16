from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "support"))
import sim


def main():
    # TODO: Velg selv hva du vil prøve i Gazebo.
    # Eksempelet venter tre sekunder i lufta og lander.
    pause = 3
    points = []
    sim.fly(sim.wait_at_height(pause), points)


if __name__ == "__main__":
    main()
