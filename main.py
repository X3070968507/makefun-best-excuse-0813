import os

# Fixed entry text, revised for a sharper punchline.

ENTRY = "My calendar ate the deadline, then blamed the dog; I have the paw prints and a very guilty reminder."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
