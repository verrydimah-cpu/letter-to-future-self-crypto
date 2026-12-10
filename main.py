import os

LETTER = """Dear future me,

Remember 2:14 a.m., fourteen alarms for a free mint, thumb shaking over refresh. I missed it anyway. Then a "second chance" link appeared, and in ninety seconds of panic I signed away a wallet I'd spent a year filling, coin by coin, from night shifts.

I still hear the silence when balance hit zero. So when urgency starts shouting, breathe: real chances survive one slow minute; scams cannot. If it needs you panicked, it was never yours.

— me, still learning"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
