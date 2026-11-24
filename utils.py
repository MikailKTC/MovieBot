import math


DECIMAL_PLACES = 2
PUNCTUATION = ['.', '!', '?', ',']
STOP_WORDS = [
    'a', 'an', 'the', 'and', 'or', 'but', 'of', 'to', 'in', 'on', 'at', 'by',
    'for', 'from', 'with', 'into', 'onto', 'that', 'this', 'is', 'are', 'was',
    'be', 'it', 'its', 'he', 'she', 'they', 'his', 'her', 'their', 'them',
    'who', 'when', 'until'
]


def para_to_words(paragraph):
    """
    (str) -> list of str
    Converts a paragraph into a list of lowercase words with trailing
    punctuation removed.

    Parameters:
        paragraph (str): The input paragraph to be processed.

    Returns:
        list of str: A list of lowercase words from the paragraph.

    Examples:
        >>> para_to_words('What a movie!! Woody, Buzz... are back?')
        ['what', 'a', 'movie', 'woody', 'buzz', 'are', 'back']
        >>> para_to_words('Hello, world! ... Python 3.14.')
        ['hello', 'world', 'python', '3.14']
        >>> para_to_words('   ... ?!  ')
        []
    """
    raw_words = paragraph.lower().split()
    words = []

    # Remove all trailing punctuation and keep non-empty words.
    for word in raw_words:
        while (len(word) > 0 and word[-1] in PUNCTUATION):
            word = word[:-1]

        if (len(word) > 0):
            words.append(word)

    return words


def remove_duplicates(words):
    """
    (list of str) -> list of str
    Returns a new list containing only the unique words from words.

    Parameters:
        words (list of str): A list of words that may contain duplicates.

    Returns:
        list of str: A new list of unique words in their original order.

    Examples:
        >>> remove_duplicates(['The', 'movie', 'is', 'a', 'movie', 'great'])
        ['The', 'movie', 'is', 'a', 'great']
        >>> remove_duplicates(['The', 'the', 'THE'])
        ['The', 'the', 'THE']
        >>> remove_duplicates([])
        []
    """
    unique_words = []

    for word in words:
        if (word not in unique_words):
            unique_words.append(word)

    return unique_words


def remove_stop_words(words):
    """
    (list of str) -> list of str
    Returns a new list containing the words from words that are not in
    STOP_WORDS, preserving their original case.

    Parameters:
        words (list of str): A list of words to filter.

    Returns:
        list of str: A new list of words with stop words removed.

    Examples:
        >>> remove_stop_words(['The', 'toys', 'are', 'in', 'THE', 'box'])
        ['toys', 'box']
        >>> remove_stop_words(['A', 'and', 'Of', 'To'])
        []
        >>> remove_stop_words(['Woody', 'Buzz'])
        ['Woody', 'Buzz']
    """
    filtered_words = []

    for word in words:
        if (word.lower() not in STOP_WORDS):
            filtered_words.append(word)

    return filtered_words


def count_words(tokens):
    """
    (list of str) -> dict of {str: int}
    Returns a dictionary mapping each lowercase word in tokens to its
    number of occurrences.

    Parameters:
        tokens (list of str): A list of words to count.

    Returns:
        dict of {str: int}: A dictionary of word frequencies.

    Examples:
        >>> count_words(['Toys', 'kids', 'toys', 'TOYS'])
        {'toys': 3, 'kids': 1}
        >>> count_words([])
        {}
        >>> count_words(['Buzz', 'Woody', 'buzz'])
        {'buzz': 2, 'woody': 1}
    """
    word_counts = {}

    for token in tokens:
        if (token.lower() not in word_counts):
            word_counts[token.lower()] = 1
        else:
            word_counts[token.lower()] += 1

    return word_counts


def vectorize(tokens, vocab):
    """
    (list of str, list of str) -> list of int
    Converts a list of tokens into a count vector aligned with the given
    lowercase vocabulary.

    Parameters:
        tokens (list of str): A list of word tokens to count.
        vocab (list of str): A list of lowercase vocabulary words.

    Returns:
        list of int: A list of word counts matching the order of vocab.

    Examples:
        >>> vectorize(['drama', 'toys', 'TOYS'], ['drama', 'romance', 'toys'])
        [1, 0, 2]
        >>> vectorize(['kids'], ['comedy', 'romance'])
        [0, 0]
        >>> vectorize([], ['action', 'drama'])
        [0, 0]
    """
    counts = [0] * len(vocab)
    word_counts = count_words(tokens)

    for i in range(len(vocab)):
        if (vocab[i] in word_counts):
            counts[i] = word_counts[vocab[i]]

    return counts


def cosine_similarity(vector1, vector2):
    """
    (list of num, list of num) -> float
    Computes the cosine similarity between two numeric vectors of equal
    length, rounded to two decimal places.

    Parameters:
        vector1 (list of num): The first numeric vector.
        vector2 (list of num): The second numeric vector.

    Returns:
        float: The cosine similarity between vector1 and vector2.

    Examples:
        >>> cosine_similarity([1, 2, 0], [0, 1, 1])
        0.63
        >>> cosine_similarity([0, 0, 0], [1, 2, 3])
        0.0
        >>> cosine_similarity([2, 0], [4, 0])
        1.0
    """
    # Ensure both vectors have the same length.
    if (len(vector1) != len(vector2)):
        raise ValueError('Vectors must have the same length.')

    dot_product = 0
    sum_norm1 = 0
    sum_norm2 = 0

    # Accumulate the dot product and squared norms across all dimensions.
    for i in range(len(vector1)):
        dot_product += vector1[i] * vector2[i]
        sum_norm1 += vector1[i] ** 2
        sum_norm2 += vector2[i] ** 2

    # Return 0.0 if either vector has a zero Euclidean norm.
    if (sum_norm1 == 0 or sum_norm2 == 0):
        return 0.0

    norm_product = math.sqrt(sum_norm1) * math.sqrt(sum_norm2)
    sim = round(dot_product / norm_product, DECIMAL_PLACES)

    return sim