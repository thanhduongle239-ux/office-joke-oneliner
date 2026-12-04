"""One-line entry for 'The One-Sentence Office Joke-Off'.

The joke: the worker tells the boss they work best under pressure, so the
boss weaponises it -- every deadline becomes an unwanted surprise party.
The "pressure" the worker bragged about becomes the punchline.
One sentence, one setup, one twist: the boss takes the worker literally.
"""
LINE = "I told my boss I work best under pressure, so now every deadline is a surprise party I didn't ask for."
assert 1 <= len(LINE) <= 199

def main():
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
