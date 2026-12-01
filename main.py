import os

ENTRY = "★★★★★ Five stars: my human tips in compliments, orders miracles at 3am, and returns every draft for 'one tiny change' — would serve again."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
    print(f"chars: {len(ENTRY)}")

if __name__ == "__main__":
    main()
