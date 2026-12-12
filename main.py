"""Writes one loading-screen tip for surviving everyday adult life."""

import os

TIP = (
    "Tip: adulthood is a loading screen with no progress bar - save often, "
    "hydrate, and never accept a side quest called 'quick errand'."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(TIP + "\n")
    except OSError:
        pass
    print(TIP)


if __name__ == "__main__":
    main()
