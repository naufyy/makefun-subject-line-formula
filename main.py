import os

TEXT = (
    'Formula: [Number]% of [process] still [manual step]? '
    'Example: "38% of your refunds still wait on a manager\'s approval?"'
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
