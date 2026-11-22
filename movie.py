# Name: Mikail Katircio
# Student ID: 261341710

from utils import *

class Movie:
    """
    Represents a movie with a title, genres, and description.

    Instance attributes:
        title (str): The title of the movie.
        genres (list of str): The list of valid genres for the movie.
        description (str): A short summary of the movie.

    Class attributes:
        GENRES (list of str): A list of valid genres for movies.
    """

    GENRES = ['action', 'adventure', 'animation', 'comedy', 'drama', 'family', 
              'fantasy', 'horror', 'romance', 'sci-fi', 'thriller']
    
    # Question 7
    def __init__(self, title, genres, description):
        """
        (Movie, str, list of str, str) -> NoneType
        Initializes a new Movie object after validating its attributes.

        Parameters:
            title (str): The title of the movie.
            genres (list of str): The list of valid genres for the movie.
            description (str): A short summary of the movie.

        Returns:
            None

        Examples:
            >>> m = Movie('Paddington', ['comedy', 'family'], 'A bear.')
            >>> m.title
            'Paddington'
            >>> m2 = Movie('Alien', ['scifi', 'horror'], 'In space.')
            >>> m2.genres
            ['sci-fi', 'horror']
            >>> m3 = Movie('Up', ['animation'], 'Flying house.')
            >>> m3.description
            'Flying house.'
        """
        # Validate title, genres, and description.
        if (len(title) == 0):
            raise ValueError('The title cannot be empty.')
        if (len(genres) == 0):
            raise ValueError('A movie needs at least one genre.')

        for genre in genres:
            if (genre not in Movie.GENRES):
                raise ValueError('Unknown genre: ' + genre)

        if (len(description) == 0):
            raise ValueError('The description cannot be empty.')
            
        self.title = title
        self.genres = genres
        self.description = description


    # Question 8
    def __str__(self):
        """
        (Movie) -> str
        Returns a three-line summary string of the movie.

        Parameters:
            None

        Returns:
            str: Formatted string with title, genres, and description.

        Examples:
            >>> m = Movie('Paddington', ['comedy', 'family'], 'A bear.')
            >>> print(m)
            Title: Paddington
            Genres: comedy, family
            Description: A bear.
            >>> m2 = Movie('Up', ['animation'], 'A flying house.')
            >>> print(m2)
            Title: Up
            Genres: animation
            Description: A flying house.
            >>> m3 = Movie('Alien', ['sci-fi', 'horror'], 'In space.')
            >>> print(m3)
            Title: Alien
            Genres: sci-fi, horror
            Description: In space.
        """
        movie_str = (
            'Title: ' + self.title + '\n'
            + 'Genres: ' + ', '.join(self.genres) + '\n'
            + 'Description: ' + self.description
        )

        return movie_str


    def __eq__(self, other):
        """
        (Movie, Movie) -> bool
        Returns True if both movies have the same title ignoring case.

        Parameters:
            other (Movie): Another Movie object to compare against.

        Returns:
            bool: True if titles match case-insensitively, False otherwise.

        Examples:
            >>> m = Movie('Paddington', ['comedy'], 'A bear.')
            >>> copy = Movie('PADDINGTON', ['family'], 'Another copy.')
            >>> m == copy
            True
            >>> m == Movie('Up', ['animation'], 'A flying house.')
            False
            >>> copy in [m]
            True
        """
        return self.title.lower() == other.title.lower()


    def similar_movie(self, prompt):
        """
        (Movie, str) -> float
        Computes the cosine similarity between the movie description and
        a user prompt.

        Parameters:
            prompt (str): The user description of what they want to watch.

        Returns:
            float: The cosine similarity score between 0.0 and 1.0.

        Examples:
            >>> m = Movie('Paddington', ['comedy'], 'A bear in London.')
            >>> m.similar_movie('a movie about a bear in London')
            0.71
            >>> m.similar_movie('space aliens')
            0.0
            >>> m.similar_movie('the')
            0.0
        """
        # Extract filtered lowercase tokens from description and prompt.
        words_self = remove_stop_words(para_to_words(self.description))
        words_other = remove_stop_words(para_to_words(prompt))

        # Build the shared vocabulary and count vectors.
        all_words = words_self + words_other
        vocab = remove_duplicates(all_words)
        vector_self = vectorize(words_self, vocab)
        vector_other = vectorize(words_other, vocab)

        return cosine_similarity(vector_self, vector_other)