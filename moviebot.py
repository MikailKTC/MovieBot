from data_loader import *


INFO_PREFIX = 'info '
NUM_RESULTS = 3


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
            >>> top = pick_top([m1, m2, m3], [0.2, 0.5, 0.2], 2)
            >>> (top[0].title, top[1].title)
            ('B', 'A')
            >>> pick_top([], [], 3)
            []
            >>> top2 = pick_top([m1, m2], [0.4, 0.4], 5)
            >>> (top2[0].title, top2[1].title)
            ('A', 'B')
    """
    top_movies = []
    remaining_movies = movies[:]
    remaining_scores = scores[:]

    if (num_results > len(movies)):
        num_results = len(movies)

    # Repeatedly extract the highest-scoring movie while preserving ties.
    for i in range(num_results):
        best_index = 0

        for j in range(1, len(remaining_scores)):
            if (remaining_scores[j] > remaining_scores[best_index]):
                best_index = j

        top_movies.append(remaining_movies.pop(best_index))
        remaining_scores.pop(best_index)

    return top_movies

class MovieBot:
    """
    Chatbot that manages a movie inventory and recommends films based on
    text similarity.

    Instance attributes:
        movies (dict of {str: Movie}): Maps lowercase titles to Movie objects.
    """
    
    def __init__(self, movies_csv):
        """
        (MovieBot, str) -> NoneType
        Initializes MovieBot by loading movies from a CSV file into a
        dictionary keyed by lowercase title.

        Parameters:
            movies_csv (str): The path to the CSV file of movies.

        Returns:
            None

        Examples:
            >>> bot = MovieBot('movies.csv')
            >>> len(bot.movies)
            8
            >>> bot.movies['up'].title
            'Up'
            >>> empty_bot = MovieBot('missing.csv')
            File not found: missing.csv
            >>> len(empty_bot.movies)
            0
        """
        self.movies = {}
        movies_list = create_movie_list(movies_csv)

        # Store each unique movie by lowercase title, skipping duplicates.
        for movie in movies_list:
            if (movie.title.lower() not in self.movies):
                self.movies[movie.title.lower()] = movie
            else:
                print('Duplicate movie: ' + str(movie.title))

    def get_movie(self, title):
        """
        (MovieBot, str) -> Movie
        Returns the Movie matching title or raises a KeyError if not found.

        Parameters:
            title (str): The title of the movie to retrieve.

        Returns:
            Movie: The matching Movie object.

        Examples:
            >>> bot = MovieBot('movies.csv')
            >>> bot.get_movie('JUMANJI').title
            'Jumanji'
            >>> bot.get_movie('  alien  ').title
            'Alien'
            >>> bot.get_movie('Toy Story').genres
            ['animation', 'comedy', 'family']
        """
        clean_title = title.lower().strip()

        # Return the matching movie or raise a KeyError if not found.
        if (clean_title in self.movies):
            return self.movies[clean_title]
        else:
            raise KeyError(title)    

    def recommend(self, prompt, num_results=NUM_RESULTS):
        """
        (MovieBot, str, int) -> list of Movie
        Returns up to num_results movies with non-zero similarity to
        prompt, ordered from highest to lowest similarity.

        Parameters:
            prompt (str): The user description of what they want to watch.
            num_results (int): Maximum number of recommendations to return.

        Returns:
            list of Movie: The top matching Movie objects.

        Examples:
            >>> bot = MovieBot('movies.csv')
            >>> recs = bot.recommend('young man fall in love')
            >>> (recs[0].title, recs[1].title)
            ('The Notebook', 'Paddington')
            >>> recs2 = bot.recommend('ocean adventure', 2)
            >>> (recs2[0].title, recs2[1].title)
            ('Finding Nemo', 'Paddington')
            >>> bot.recommend('the')
            []
        """
        scores = []
        matching_movies = []

        # Compute similarity scores and exclude movies with 0.0 similarity.
        for movie_title in self.movies:
            movie = self.movies[movie_title]
            similarity = movie.similar_movie(prompt)
            if (similarity != 0.0):
                matching_movies.append(movie)
                scores.append(similarity)

        return pick_top(matching_movies, scores, num_results)

    def chat(self):
        """
        (MovieBot) -> NoneType
        Runs an interactive chat session with the user to recommend movies.

        Parameters:
            None

        Returns:
            None

        Examples:
            >>> bot = MovieBot('movies.csv')
            >>> bot.chat()  # doctest: +SKIP
            Welcome to MovieBot!
            What do you want to watch? kids play a game
            1. Jumanji
            What do you want to watch? quit
            Goodbye!
            >>> bot2 = MovieBot('movies.csv')
            >>> bot2.chat()  # doctest: +SKIP
            Welcome to MovieBot!
            What do you want to watch? INFO Shrek
            I do not know that movie.
            What do you want to watch? QUIT
            Goodbye!
            >>> bot3 = MovieBot('movies.csv')
            >>> bot3.chat()  # doctest: +SKIP
            Welcome to MovieBot!
            What do you want to watch? the
            Sorry, I could not find a match.
            What do you want to watch? Quit
            Goodbye!
        """
        print('Welcome to MovieBot!')

        while (True):
            user_input = input('What do you want to watch? ').lower().strip()

            if (user_input == 'quit'):
                print('Goodbye!')
                break

            # Look up and display details when the user asks for movie info.
            elif (user_input[:len(INFO_PREFIX)] == INFO_PREFIX):
                try:
                    title = user_input[len(INFO_PREFIX):].strip()
                    movie = self.get_movie(title)
                    print(movie)
                except KeyError:
                    print('I do not know that movie.')

            # Recommend matching movies based on the user's description.
            else:
                recommended_movies = self.recommend(user_input)
                if (len(recommended_movies) == 0):
                    print('Sorry, I could not find a match.')
                else:
                    for i in range(len(recommended_movies)):
                        title = recommended_movies[i].title
                        print(str(i + 1) + '. ' + title)