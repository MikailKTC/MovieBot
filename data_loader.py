from movie import *


FIELD_SEPARATOR = ','
GENRE_SEPARATOR = ';'
NUM_FIELDS = 3


def create_movie_list(csv_filename):
    """
    (str) -> list of Movie
    Reads a CSV file of movies and returns a list of valid Movie objects
    in the order they appear in the file.

    Parameters:
        csv_filename (str): The path to the CSV file to read.

    Returns:
        list of Movie: A list of Movie objects parsed from valid rows.

    Examples:
        >>> create_movie_list('missing.csv')
        File not found: missing.csv
        []
        >>> len(create_movie_list('movies.csv'))
        8
        >>> create_movie_list('movies.csv')[0].title
        'Toy Story'
    """
    movie_list = []

    # Open the CSV file and handle missing file errors.
    try:
        file = open(csv_filename, 'r')
    except FileNotFoundError:
        print('File not found: ' + csv_filename)
        return movie_list

    # Skip the header line.
    file.readline()

    for line in file:
        if (line.strip() == ''):
            continue

        # Split the row into fields and verify the minimum field count.
        movie_data = line.strip().split(FIELD_SEPARATOR)
        if (len(movie_data) < NUM_FIELDS):
            print('Skipping row: A row needs at least '
                  + str(NUM_FIELDS) + ' fields.')
            continue

        title = movie_data[0].strip()
        raw_genres = movie_data[1].strip().lower().split(GENRE_SEPARATOR)
        desc_parts = movie_data[NUM_FIELDS - 1:]
        description = FIELD_SEPARATOR.join(desc_parts).strip()

        # Clean each genre and remove empty genres.
        genres = []
        for genre in raw_genres:
            if (len(genre.strip()) != 0):
                genres.append(genre.strip())

        # Instantiate a Movie object and skip rows with invalid attributes.
        try:
            movie = Movie(title, genres, description)
            movie_list.append(movie)
        except ValueError as error:
            print('Skipping row: ' + str(error))

    file.close()
    return movie_list