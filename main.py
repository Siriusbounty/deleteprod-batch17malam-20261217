"""Delete Prod, Say Please — The Regret Card.

A formal RSVP regret card for the worst possible production incident:
polite, brief, and already on its way out the door. The manners are the
joke — gratitude and a graceful exit wrapped around a deleted database.
"""

import os

ENTRY = "Thank you kindly for trusting me with production; I regret to confirm I have deleted the database, and I shall see myself out."


def main():
    output_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
