# A dog with a phone texts its owner a serious security update.
# The squirrel has a name, a schedule, and now, unfortunately, the address.
import os

LINE = (
    "update on Kevin the squirrel: he was back on the fence at 4:12, "
    "I barked until he left, but come home soon, he knows where we live now"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
