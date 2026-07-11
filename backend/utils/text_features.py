"""
text_features.py

Extract useful features from text documents.
"""

import re


class TextFeatures:

    @staticmethod
    def count_words(text):
        """
        Count total number of words.
        """
        return len(re.findall(r"\b\w+\b", text))


    @staticmethod
    def count_sentences(text):
        """
        Count total number of sentences.
        """
        sentences = re.split(r"[.!?]+", text)
        return len([s for s in sentences if s.strip()])


    @staticmethod
    def average_sentence_length(text):
        """
        Average number of words per sentence.
        """
        words = TextFeatures.count_words(text)
        sentences = TextFeatures.count_sentences(text)

        if sentences == 0:
            return 0

        return round(words / sentences, 2)


    @staticmethod
    def unique_words(text):
        """
        Count unique words.
        """
        words = re.findall(r"\b\w+\b", text.lower())
        return len(set(words))


    @staticmethod
    def repeated_words(text):
        """
        Count repeated words.
        """
        words = re.findall(r"\b\w+\b", text.lower())

        repeated = len(words) - len(set(words))

        return repeated


    @staticmethod
    def vocabulary_diversity(text):
        """
        Calculate vocabulary diversity.
        """

        words = re.findall(r"\b\w+\b", text.lower())

        if len(words) == 0:
            return 0

        return round(len(set(words)) / len(words), 2)


    @staticmethod
    def count_ai_phrases(text):
        """
        Count common AI writing phrases.
        """

        ai_phrases = [

            "in conclusion",
            "furthermore",
            "moreover",
            "therefore",
            "however",
            "overall",
            "it is important to note",
            "additionally",
            "as a result",
            "consequently",
            "on the other hand",
            "in summary",
            "for example",
            "for instance"

        ]

        text = text.lower()

        count = 0

        found = []

        for phrase in ai_phrases:

            if phrase in text:
                count += 1
                found.append(phrase)

        return count, found


    @staticmethod
    def paragraph_count(text):
        """
        Count paragraphs.
        """

        paragraphs = text.split("\n\n")

        return len([p for p in paragraphs if p.strip()])


    @staticmethod
    def average_word_length(text):
        """
        Calculate average word length.
        """

        words = re.findall(r"\b\w+\b", text)

        if len(words) == 0:
            return 0

        total = sum(len(word) for word in words)

        return round(total / len(words), 2)