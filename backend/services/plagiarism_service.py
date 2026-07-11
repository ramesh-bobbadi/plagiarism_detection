"""
plagiarism_service.py
"""

from utils.similarity import Similarity


class PlagiarismService:

    @staticmethod
    def calculate_similarity(text1, text2):

        score = Similarity.cosine(text1, text2)

        return round(score, 2)