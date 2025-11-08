import string

from romeo_and_juliet import PLAY

# define global constant
TOP_N = 50


def get_words(text):
    """
    Returns list of all the words in given text

    Words returned are case-sensitive
    """
    # create translation table to remove punctuation
    translation_table = str.maketrans("", "", string.punctuation)
    # remove punctuation in text based on translation table created
    cleaned_text = text.translate(translation_table)
    # return a list of words by splitting cleaned text by space characters
    # (" ", "\t", "\n", "\r", "\v", "\f")
    return cleaned_text.split()


def get_frequencies(words):
    """
    Returns dict with the frequency of each word in given list of words
    """
    # normalize words to lowercase to recognize words case-insensitively
    lowercase_words = set()
    for word in words:
        lowercase_words.add(word.lower())

    # get words frequencies
    frequencies = {}
    for word in lowercase_words:
        frequencies[word] = sum(1 for w in words if w.lower() == word)
    return frequencies


def print_top_n_words(frequencies, n):
    """
    Prints the top n words from given dict of word and its frequency
    """
    # sort words in descending oder of frequency
    # if two words have same frequency, they'll be sorted in alphabetical order
    words_sorted = sorted(frequencies, key=lambda word: (-frequencies[word], word))

    # print top n words
    print(f"Top {n} most frequent words:")
    for word in words_sorted[:n]:
        print(f"{word}: {frequencies[word]}")


def main():
    """
    Main function
    """
    words = get_words(PLAY)
    frequencies = get_frequencies(words)
    print_top_n_words(frequencies, TOP_N)


if __name__ == "__main__":
    main()
