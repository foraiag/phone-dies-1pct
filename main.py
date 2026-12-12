LINE = 'My phone at 1% lasts longer than my motivation at 100% — it just needs everyone to stop touching it.'

def main():
    assert 1 <= len(LINE) <= 140
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        import os
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
