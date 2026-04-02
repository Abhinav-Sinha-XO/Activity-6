import pandas as pd
import random
from textblob import TextBlob
from colorama import Fore, init

init(autoreset=True)

# Load dataset
import os

data_path = "imdb_top_1000.csv"
if not os.path.isfile(data_path):
    # allow running from different current working directories
    data_path = os.path.join(os.path.dirname(__file__), "imdb_top_1000.csv")

try:
    df = pd.read_csv(data_path, on_bad_lines='skip')
except Exception as e:
    print(Fore.RED + f"Dataset error: {e}")
    print(Fore.RED + "Dataset not found or invalid CSV format. Please ensure imdb_top_1000.csv is in the script directory and is valid CSV.")
    exit()

# Clean genres
genres = sorted({g.strip() for x in df["Genre"].dropna().str.split(", ") for g in x})

def show_movie(movie):
    sentiment = TextBlob(str(movie["Overview"])).sentiment.polarity
    mood = "Positive 😊" if sentiment > 0 else "Negative 😞" if sentiment < 0 else "Neutral 😐"

    print(Fore.CYAN + "\n🎬 Movie Recommendation:")
    print(Fore.GREEN + f"Title: {movie['Series_Title']}")
    print(Fore.YELLOW + f"Genre: {movie['Genre']}")
    print(Fore.BLUE + f"Rating: {movie['IMDB_Rating']}")
    print(Fore.MAGENTA + f"Sentiment: {mood}")

def ai_recommend():
    print(Fore.GREEN + "\nAvailable Genres:")
    for i, g in enumerate(genres, 1):
        print(f"{i}. {g}")

    choice = input("Choose genre: ").strip()
    
    if choice.isdigit():
        genre = genres[int(choice)-1]
    else:
        genre = choice.title()

    mood = input("How do you feel today? ").strip()
    rating_input = input("Minimum rating (or skip): ").strip()

    rating = None
    if rating_input.lower() != "skip":
        try:
            rating = float(rating_input)
        except:
            rating = None

    data = df

    if genre:
        data = data[data["Genre"].str.contains(genre, case=False, na=False)]

    if rating:
        data = data[data["IMDB_Rating"] >= rating]

    if data.empty:
        print(Fore.RED + "No movies found!")
        return

    # Analyze mood sentiment
    mood_sentiment = TextBlob(mood).sentiment.polarity if mood else 0

    # Shuffle data
    data = data.sample(frac=1)

    for _, row in data.iterrows():
        polarity = TextBlob(str(row["Overview"])).sentiment.polarity

        # Match sentiment: positive with positive, negative with negative, neutral with anything
        if (mood_sentiment > 0 and polarity > 0) or (mood_sentiment < 0 and polarity < 0) or (mood_sentiment == 0):
            show_movie(row)
            return

    print(Fore.RED + "No suitable movie found!")

def random_recommend():
    movie = df.sample(1).iloc[0]
    show_movie(movie)

def main():
    print(Fore.BLUE + "🎥 Movie Recommendation System\n")

    name = input("Enter your name: ").strip()
    if not name:
        name = "User"

    while True:
        print(Fore.YELLOW + "\n1. AI Recommendation")
        print("2. Random Recommendation")
        print("3. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            ai_recommend()
        elif choice == "2":
            random_recommend()
        elif choice == "3":
            print(Fore.GREEN + f"Goodbye {name}!")
            break
        else:
            print(Fore.RED + "Invalid choice")

if __name__ == "__main__":
    main()