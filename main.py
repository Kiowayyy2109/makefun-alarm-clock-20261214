"""Write the one-line alarm-clock excuse to /output/entry.txt.

Candidates weighed against the judge's brief (funny first read, sharp
twist, the clock itself talking with concrete alarm-clock detail,
quotable and original; one English line, at most 200 characters):
  1. I rang at 7:00, 7:09 and 7:18; you treated each alarm like a
     subscription you could cancel with one slap.
  2. Sorry, I saw your calendar, panicked on your behalf, and chose
     the snooze button's nine-minute witness protection program.
  3. My batteries died at 6:58, which was the most peaceful two
     minutes either of us has had all week.
  4. In my defence, you unplugged me to charge your phone, so I spent
     the night as a very punctual paperweight.
  5. I whispered at 7 because last time I shouted, you launched me
     across the room and I landed face-down in a laundry basket.
  6. I rang, you said 'five more minutes' in your sleep, and I
     believed you -- a rookie mistake after 4,000 mornings of evidence.
  7. My snooze button is worn smooth from your thumb; I did not fail
     to wake you, I was outvoted nine minutes at a time.
  8. I did ring at 7:00. You slapped snooze, muttered 'five more
     minutes,' and I took that as a legally binding contract.
  9. Daylight saving moved, your boss moved the meeting, and I, a
     plastic box with one job, decided to sit this one out.
 10. My bells went on strike at 7:00 sharp after 312 mornings of
     abuse -- chosen: a labour-strike twist no generic snooze joke
     has, the clock's own bells as the strikers, and three concrete
     grievances (slapped into snooze, hurled at the wall, blamed)
     landing in one quotable sentence.
"""

import os

LINE = (
    "My bells went on strike at 7:00 sharp: after 312 mornings of "
    "being slapped into snooze, hurled at the wall, and blamed for "
    "your life choices, I'd hit my limit."
)

# Gate guard: /output/entry.txt must be UTF-8, 1-200 characters,
# one line, not only whitespace.
assert 1 <= len(LINE) <= 200, len(LINE)
assert "\n" not in LINE and LINE.strip() == LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
