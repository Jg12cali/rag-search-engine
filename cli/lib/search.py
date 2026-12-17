from data.datasets import movies, stop_words

from .search_utils import tokenize


class InvertedIndex:

    index = {}

    docmap = {}

    def add_document(self, doc_id, text):
        output = tokenize(text)


def search_and_print_data(query):
    results = []

    query_tokens = tokenize(query, stop_words)

    for query_token in query_tokens:
        for movie in movies:
            title = movie["title"]
            title_tokens = tokenize(title, stop_words)

            for title_token in title_tokens:
                if query_token in title_token:
                    results.append(title)
                    break

    for index, title in enumerate(results):
        print(f"{index}: {title}")


