import pandas as pd
import numpy as np

movies = {
    "Title": ["Inception", "The Dark Knight", "Interstellar", "The Matrix",
              "Avengers", "Iron Man", "Titanic", "Avatar", "Joker",
              "Parasite", "The Godfather", "Pulp Fiction", "Fight Club",
              "Forrest Gump", "The Shawshank Redemption"],
    "Genre": ["Sci-Fi", "Action", "Sci-Fi", "Sci-Fi",
              "Action", "Action", "Romance", "Sci-Fi", "Drama",
              "Thriller", "Crime", "Crime", "Drama",
              "Drama", "Drama"],
    "Rating": [8.8, 9.0, 8.6, 8.7, 8.0, 7.9, 7.8, 7.9, 8.4,
               8.6, 9.2, 8.9, 8.8, 8.8, 9.3],
    "Year": [2010, 2008, 2014, 1999, 2012, 2008, 1997, 2009, 2019,
             2019, 1972, 1994, 1999, 1994, 1994],
    "Duration": [148, 152, 169, 136, 143, 126, 194, 162, 122,
                 132, 175, 154, 139, 142, 142]
}

df = pd.DataFrame(movies)

genre = input("Enter your genre: ").lower()
min_rating = float(input("Enter rating: "))
min_year = int(input("Enter movie year: "))

recommended = df[
    (df["Genre"].str.lower() == genre) &
    (df["Rating"] >= min_rating) &
    (df["Year"] >= min_year)
]

recommended = recommended.sort_values(by="Rating", ascending=False)

if recommended.empty:
    print("No movies found")
else:
    print("\nRecommended movies:")
    print(recommended[["Title","Genre", "Rating", "Year"]])