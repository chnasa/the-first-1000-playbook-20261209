"""The First $1,000 Playbook — make.fun entry.

Writes one short playbook (874 characters) to /output/entry.txt.
Deterministic: fixed text, no network, no randomness, no clock.
"""

from pathlib import Path

TEXT = (
    "Day 1: sell a booking chatbot to salons and clinics. Your agent lists 50 "
    "salons on Instagram with no online booking, reads their pinned posts and "
    "reviews, and drafts a chatbot that answers prices, hours, and books "
    "appointments into Google Calendar. You DM 30 owners on day 1 and 20 on day "
    "2, with a 40-second demo video the agent scripted from their own menu. "
    "Price is $260 setup, paid before install. Target 5 installs, expect 1 to "
    "drop out, so 4 pay. That is 4 x $260 = $1,040. Card fees take about $30, "
    "leaving $1,010. Days 3 to 6 you install one bot a day, each taking 90 "
    "minutes because the agent writes the answers and you test them with two "
    "fake bookings before handover. Day 7 you follow up with every salon and "
    "ask each for one referral. Cost to start: $0, free chatbot trial and "
    "Calendar. First action today: build the demo bot for one salon and DM it "
    "before noon."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
