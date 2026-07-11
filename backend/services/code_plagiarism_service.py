"""
code_plagiarism_service.py

Source Code Plagiarism Detection Service
"""

from utils.preprocessor import Preprocessor
from utils.tokenizer import Tokenizer
from utils.similarity import Similarity


class CodePlagiarismService:

    @staticmethod
    def calculate_similarity(code1: str, code2: str):
        """
        Calculate plagiarism percentage between two source code files.
        Supports:
        - Java
        - Python
        - C
        - C++
        - JavaScript
        - C#
        - TypeScript
        """

        # Remove comments
        code1 = Preprocessor.remove_comments(code1)
        code2 = Preprocessor.remove_comments(code2)

        # Remove blank lines
        code1 = Preprocessor.remove_blank_lines(code1)
        code2 = Preprocessor.remove_blank_lines(code2)

        # Normalize spaces and convert to lowercase
        code1 = Preprocessor.clean_text(code1)
        code2 = Preprocessor.clean_text(code2)

        # Tokenize source code
        tokens1 = Tokenizer.tokenize_code(code1)
        tokens2 = Tokenizer.tokenize_code(code2)

        # Convert token lists back into strings
        processed_code1 = " ".join(tokens1)
        processed_code2 = " ".join(tokens2)

        # Calculate similarity using TF-IDF + Cosine Similarity
        score = Similarity.cosine(
            processed_code1,
            processed_code2
        )

        # Return result
        return {
            "plagiarism_score": round(score, 2),
            "status": "Completed",
            "comparison_type": "Source Code"
        }