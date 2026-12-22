import os

PROFILE = (
    "Single, well-chilled, and available at 2 a.m.; keeps oat milk, "
    "three hot sauces, and one wilting basil plant he's been "
    "'meaning to cook with' since March."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        assert len(PROFILE) <= 200
        fh.write(PROFILE.strip())


if __name__ == "__main__":
    main()
