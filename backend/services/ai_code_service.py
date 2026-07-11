"""
ai_code_service.py

Rule-Based AI Detection for Source Code
"""

from utils.code_features import CodeFeatures


class AICodeService:

    @staticmethod
    def detect(code):

        score = 0
        reasons = []

        # -----------------------------
        # Extract Features
        # -----------------------------

        lines = CodeFeatures.count_lines(code)
        comments = CodeFeatures.count_comments(code)
        functions = CodeFeatures.count_functions(code)
        variables = CodeFeatures.count_variables(code)

        # -----------------------------
        # Rule 1 : No comments
        # -----------------------------

        if comments == 0:
            score += 20
            reasons.append("No comments found")

        # -----------------------------
        # Rule 2 : Too many variables
        # -----------------------------

        if variables > 40:
            score += 15
            reasons.append("Large number of variables")

        # -----------------------------
        # Rule 3 : Too many functions
        # -----------------------------

        if functions > 10:
            score += 10
            reasons.append("Many functions detected")

        # -----------------------------
        # Rule 4 : Very large file
        # -----------------------------

        if lines > 300:
            score += 15
            reasons.append("Large source file")

        # -----------------------------
        # Rule 5 : Extremely small file
        # -----------------------------

        if lines < 20:
            score += 10
            reasons.append("Very small source file")

        # -----------------------------
        # Limit score
        # -----------------------------

        if score > 100:
            score = 100

        # -----------------------------
        # Final Decision
        # -----------------------------

        if score >= 70:
            result = "Likely AI Generated"

        elif score >= 40:
            result = "Possibly AI Assisted"

        else:
            result = "Likely Human Written"

        confidence = 100 - abs(50 - score)

        return {
            "ai_detection": result,
            "confidence": confidence,
            "ai_score": score,
            "reasons": reasons
        }