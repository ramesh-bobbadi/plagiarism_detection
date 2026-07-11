"""
preprocessor.py

Clean and normalize text/code.
"""

import re


class Preprocessor:

    @staticmethod
    def clean_text(text):

        text = text.lower()

        text = re.sub(r"\s+", " ", text)

        return text.strip()

    @staticmethod
    def remove_comments(code):

        code = re.sub(r"//.*", "", code)

        code = re.sub(r"/\*.*?\*/", "", code, flags=re.DOTALL)

        code = re.sub(r"#.*", "", code)

        return code

    @staticmethod
    def remove_blank_lines(text):

        return "\n".join(
            line for line in text.splitlines()
            if line.strip()
        )