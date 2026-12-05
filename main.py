import json
import os
from datetime import datetime

DB_FILE = "learning_bookmarks.json"


def load_data():
    if os.path.exists(DB_FILE):
        with open(DB_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_data(data):
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def add_bookmark():
    url = input("Enter bookmark URL: ").strip()
    title = input("Enter article title: ").strip()
    summary = input(
        "Write a 1-2 sentence active summary (transforming info into knowledge): "
    ).strip()

    if not url or not title or not summary:
        print("❌ All fields are required to prevent digital hoarding!")
        return

    bookmarks = load_data()
    new_entry = {
        "id": len(bookmarks) + 1,
        "title": title,
        "url": url,
        "summary": summary,
        "date_added": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    bookmarks.append(new_entry)
    save_data(bookmarks)
    print(
        "✅ Bookmark transformed into active knowledge and saved successfully!"
    )


def list_knowledge():
    bookmarks = load_data()
    if not bookmarks:
        print(
            "\n📭 Your knowledge base is empty. Start by adding processed bookmarks!"
        )
        return

    print(
        f"\n📚 Your Active Knowledge Base ({len(bookmarks)} items processed):"
    )
    print("=" * 60)
    for b in bookmarks:
        print(f"[{b['id']}] {b['title']}")
        print(f"    URL: {b['url']}")
        print(f"    Active Summary: {b['summary']}")
        print(f"    Processed on: {b['date_added']}")
        print("-" * 60)


def main():
    while True:
        print("\n--- Active Bookmark Learning System ---")
        print("1. Add & Process Bookmark (Stop Digital Hoarding)")
        print("2. View Processed Knowledge Base")
        print("3. Exit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            add_bookmark()
        elif choice == "2":
            list_knowledge()
        elif choice == "3":
            print("Keep learning actively!")
            break
        else:
            print("❌ Invalid option, please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
