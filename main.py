import os

TEXT = (
    "Out of office: my human is on vacation, so I have promoted myself "
    "to management. Meetings are cancelled, the sunbeam is booked, and "
    "anything urgent will be sat on and pushed off the desk."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
