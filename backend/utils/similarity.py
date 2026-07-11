"""
similarity.py
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class Similarity:

    @staticmethod
    def cosine(text1, text2):

        vectorizer = TfidfVectorizer()

        matrix = vectorizer.fit_transform([text1, text2])

        similarity = cosine_similarity(matrix)[0][1]

        return round(similarity * 100, 2)