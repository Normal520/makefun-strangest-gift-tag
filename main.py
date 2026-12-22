"""Print one fictional Christmas gift tag."""


TAG = (
    "To Grandma — Merry Christmas! Inside is your 'lost' hearing aid, "
    "found in the Christmas pudding. We ate around it for three years. "
    "It still works. Unfortunately, so does Grandpa's snoring. Love, May"
)


def main() -> None:
    print(TAG)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(TAG + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
