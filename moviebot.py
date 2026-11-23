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

# Question 11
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
        dictionary keyed by title.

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

        # Store each unique movie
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
            >>> [m.title for m in bot.recommend('young man fall in love')]
            ['The Notebook', 'Paddington']
            >>> [m.title for m in bot.recommend('ocean adventure', 2)]
            ['Finding Nemo', 'Paddington']
            >>> bot.recommend('the')
            []
        """
        scores = []
        matching_movies = []

        # Compute similarity scores and exclude movies with 0.0 similarity.
        for title_movie in self.movies:
            movie = self.movies[title_movie]
            similarity = movie.similar_movie(prompt.lower().strip())
            if (similarity != 0.0):
                matching_movies.append(movie)
                scores.append(similarity)

        return pick_top(matching_movies, scores, num_results)


    # Question 12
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
            elif (user_input[:5] == 'info '):
                try:
                    movie = self.get_movie(user_input[5:].strip())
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
                        print(str(i + 1) + '. ' + recommended_movies[i].title)
