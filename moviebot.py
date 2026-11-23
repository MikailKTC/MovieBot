# Name: Mikail Katircio
# Student ID: 261341710

from data_loader import *


NUM_RESULTS = 3

# Question 10
def pick_top(movies, scores, num_results):
    """
    (list of Movie, list of float, int) -> list of Movie
    Returns a new list of up to num_results movies ordered from highest
    to lowest score, preserving original order on ties.

    Parameters:
        movies (list of Movie): The list of Movie objects.
        scores (list of float): Similarity scores aligned with movies.
        num_results (int): Maximum number of movies to return.

    Returns:
        list of Movie: The top-scoring Movie objects in descending order.

    Examples:
        >>> m1 = Movie('A', ['drama'], 'a')
        >>> m2 = Movie('B', ['drama'], 'b')
        >>> m3 = Movie('C', ['drama'], 'c')
        >>> [m.title for m in pick_top([m1, m2, m3], [0.2, 0.5, 0.2], 2)]
        ['B', 'A']
        >>> pick_top([], [], 3)
        []
        >>> [m.title for m in pick_top([m1, m2], [0.4, 0.4], 5)]
        ['A', 'B']
    """
    top_movies = []
    used_indices = []

    if(num_results > len(movies)):
        num_results = len(movies)

    for i in range(num_results):
        best_score = -1.0
        best_index = 0

        for j in range(len(scores)):
            if (scores[j] > best_score and j not in used_indices):
                best_score = scores[j]
                best_index = j

        top_movies.append(movies[best_index])
        used_indices.append(best_index)

    return top_movies


class MovieBot:

    # Question 11
    def __init__(self, movies_csv):
        # TODO: replace with your code

    # Question 11
    def get_movie(self, title):
        # TODO: replace with your code

    # Question 11
    def recommend(self, prompt, num_results=NUM_RESULTS):
        # TODO: replace with your code

    # Question 12
    def chat(self):
        # TODO: replace with your code
