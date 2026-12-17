import os

TEXT = (
    "My GPS said 'recalculating' so many times I assumed we were "
    "both lost and pulled over to comfort it."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
