import os

ENTRY = (
    "Please, five more minutes \u2014 I'm mid-argument with a penguin "
    "who owes me money, and for once in my life, I'm winning."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
