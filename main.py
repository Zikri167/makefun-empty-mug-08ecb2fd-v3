import os

TEXT = "3 PM and I've been empty so long the intern uses me as a phone stand. I'm a mug, not furniture. Refill me, or rent's due."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
