from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "support"))
from mavlink.client import MAVLinkClient
import time


def main():
    client = MAVLinkClient()
    try:
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            # TODO 1: Hent neste melding fra client.connection.recv_match(blocking=False).
            msg = None
            if msg is None:
                time.sleep(0.01)
                continue
            # TODO 2: Ignorer andre meldinger enn HEARTBEAT fra 1:1.
            # TODO 3: Skriv ut typen og begge ID-ene. Avslutt med return.
        print("Ingen HEARTBEAT fra 1:1 innen 15 sekunder.")
    finally:
        client.close()


if __name__ == "__main__":
    main()
