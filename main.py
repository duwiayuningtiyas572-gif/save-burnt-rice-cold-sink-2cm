"""Save the Burnt Rice: write the three-step rescue to /output/entry.txt."""

import os

ENTRY = (
    "1. Off heat, set pot in 2cm cold sink water 2 min, lid ajar; "
    "never stir: char rides up. "
    "2. Gently spoon top rice to a wide bowl, stop 2cm above crust; "
    "spread shallow to vent smoke. "
    "3. Cover 5 min with wrung-damp towel to catch smoky steam; "
    "lift grains apart, fluffy, separate."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
