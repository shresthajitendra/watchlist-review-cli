import os
import json
FILE_NAME = "watchlist.json"

def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r" , encoding="utf-8") as file:
            return json.load(file)
    else:
        return {}

def save_data(data):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

def view_watchlist(data):
    if not data:
        print("Your watchlist is empty.")
        return
    else:
        print("Your watchlist:")
        for title, details in data.items():
            category = details.get("category", "N/A")
            rating = details.get("rating", "N/A")
            genre = details.get("genre", "N/A")
            review = details.get("review", "N/A")
            release_year = details.get("release_year", "N/A")
            print(f"Title: {title}")
            print(f"Category: {category}")
            print(f"Rating: {rating}")
            print(f"Genre: {genre}")
            print(f"Review: {review}")
            print(f"Release Year: {release_year}")
            print("-" * 30)

def add_item(data):
    title = input("Enter the title of the item: ").strip()
    if not title:
        print("Title cannot be empty.")
        return
    if any(existing_title.lower() == title.lower() for existing_title in data):
        print(f"{title} is already in your watchlist.")
        return
    category = input("Enter the category (movie, series, etc.): ").strip()
    while True:
        rating_input = input("Enter your rating (1-10): ").strip()
        try:
            rating = float(rating_input)
            if 1 <= rating <= 10:
                break
            print("Rating must be between 1 and 10.")
        except ValueError:
            print("Please enter a valid number.")
    genre = input("Enter the genre: ").strip()
    review = input("Enter your review: ").strip()
    while True:
        year_input = input("Enter the release year: ").strip()
        try:
            release_year = int(year_input)
            break
        except ValueError:
            print("Please enter a valid year (whole number).")

    data[title] = {
        "category": category,
        "rating": rating,
        "genre": genre,
        "review": review,
        "release_year": release_year
    }
    save_data(data)
    print(f"{title} has been added to your watchlist.")

def search_item(data):
    if not data:
        print("Your Watchlist is empty!")
        return
    query = input("Enter the title to search :").strip().lower()
    if not query:
        print("Search query cannot be empty.")
        return
    found = False
    for title, details in data.items():
        if query in title.lower():
            found = True
            category = details.get("category", "N/A")
            rating = details.get("rating", "N/A")
            genre = details.get("genre", "N/A")
            review = details.get("review", "N/A")
            release_year = details.get("release_year", "N/A")
            print(f"Title: {title}")
            print(f"Category: {category}")  
            print(f"Rating: {rating}")
            print(f"Genre: {genre}")
            print(f"Review: {review}")
            print(f"Release Year: {release_year}")
            print("-" * 30)
    if not found:
        print("No items found matching your search query.")

def main():
    data = load_data()
    print("Welcome to your Watchlist Manager!")
    while True:
        print("\n---Personal Watchlist---")
        print("1. View Watchlist")
        print("2. Add Item")
        print("3. Search Item")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ").strip()
        if choice == "1":
            view_watchlist(data)
        elif choice == "2":
            add_item(data)
        elif choice == "3":
            search_item(data)
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")
if __name__ == "__main__":
    main()