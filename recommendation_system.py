import random

# Lista de películas con géneros
movies = {
    "The Shawshank Redemption": ["Drama"],
    "The Godfather": ["Crime", "Drama"],
    "The Dark Knight": ["Action", "Crime", "Drama"],
    "Pulp Fiction": ["Crime", "Drama"],
    "Forrest Gump": ["Drama", "Romance"],
    "Inception": ["Action", "Sci-Fi", "Thriller"],
    "The Matrix": ["Action", "Sci-Fi"],
    "Titanic": ["Drama", "Romance"],
    "Avatar": ["Action", "Adventure", "Sci-Fi"],
    "Interstellar": ["Adventure", "Drama", "Sci-Fi"]


def recommend_movies(favorite_genre, num_recommendations=3):
    # Filtrar películas por género favorito
    matching_movies = [movie for movie, genres in movies.items() if favorite_genre in genres]
    
    # Si no hay suficientes, devolver todas
    if len(matching_movies) <= num_recommendations:
        return matching_movies
    else:
        # Recomendar aleatoriamente
        return random.sample(matching_movies, num_recommendations)

# Ejemplo de uso
if __name__ == "__main__":
    genre = input("Ingresa tu género favorito (ej. Drama, Action): ").strip()
    recommendations = recommend_movies(genre)
    if recommendations:
        print("Películas recomendadas:")
        for movie in recommendations:
            print(f"- {movie}")
    else:
        print("No se encontraron películas para ese género.")
