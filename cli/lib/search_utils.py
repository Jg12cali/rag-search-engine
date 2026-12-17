import string

from nltk.stem import PorterStemmer

stemmer = PorterStemmer()
punctuation_table = str.maketrans("", "", string.punctuation)


def tokenize(text, stop_words):
    tokens = text.lower().translate(punctuation_table).split()
    return [stemmer.stem(token) for token in tokens if token not in stop_words]
