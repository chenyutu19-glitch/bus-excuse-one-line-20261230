import os

# One sentence, spoken by the bus itself: mirror, cord, coffee, schedule.
ENTRY = (
    "I saw you waving in my side mirror, but the lady in row three had just "
    "balanced a lidless coffee on the stop-request cord, so braking for you "
    "would have baptized three schoolbags and I chose cowardice at 28 mph."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
