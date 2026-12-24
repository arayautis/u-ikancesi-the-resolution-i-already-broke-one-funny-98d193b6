import os

LINE = (
    "Maya swore she'd run at 5 a.m.; Jan 2, 7:14 a.m., her new running "
    "shoes, tags still on, were propping the bedroom door shut while she "
    "whispered, 'Rest day.'"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
