"""
ai_text_service.py

Rule-Based AI Detection for Documents
"""

from utils.text_features import TextFeatures


class AITextService:

    @staticmethod
    def detect(text):

        score = 0
        reasons = []

        # -----------------------------
        # Extract Features
        # -----------------------------

        words = TextFeatures.count_words(text)
        sentences = TextFeatures.count_sentences(text)
        avg_sentence_length = TextFeatures.average_sentence_length(text)
        unique_words = TextFeatures.unique_words(text)
        repeated_words = TextFeatures.repeated_words(text)

        # -----------------------------
        # Rule 1 : Very long document
        # -----------------------------

        if words > 500:
            score += 15
            reasons.append("Very long document")

        # -----------------------------
        # Rule 2 : Long average sentence
        # -----------------------------

        if avg_sentence_length > 20:
            score += 20
            reasons.append("Long and consistent sentence structure")

        # -----------------------------
        # Rule 3 : Too many repeated words
        # -----------------------------

        if repeated_words > 50:
            score += 15
            reasons.append("Many repeated words")

        # -----------------------------
        # Rule 4 : Low vocabulary diversity
        # -----------------------------

        if words > 0:

            diversity = unique_words / words

            if diversity < 0.45:
                score += 20
                reasons.append("Low vocabulary diversity")

        # -----------------------------
        # Rule 5 : Common AI transition words
        # -----------------------------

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
            "consequently"
        ]

        text_lower = text.lower()

        for phrase in ai_phrases:

            if phrase in text_lower:
                score += 5
                reasons.append(f'Contains phrase: "{phrase}"')

        # -----------------------------
        # Limit Score
        # -----------------------------

        score = min(score, 100)

        # -----------------------------
        # Final Decision
        # -----------------------------

        if score >= 70:
            result = "Likely AI Generated"

        elif score >= 40:
            result = "Possibly AI Assisted"

        else:
            result = "Likely Human Written"

        confidence = max(60, 100 - abs(50 - score))

        return {

            "ai_detection": result,
            "confidence": confidence,
            "ai_score": score,
            "reasons": reasons

        }