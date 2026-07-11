"""
tokenizer.py

Tokenizer for normal text and source code.
"""

import re


class Tokenizer:

    @staticmethod
    def tokenize(text):
        """
        Tokenize normal text.
        Example:
        'Hello World!' -> ['hello', 'world']
        """
        return re.findall(r"\b\w+\b", text.lower())

    @staticmethod
    def tokenize_code(code):
        """
        Tokenize programming source code.
        Supports Java, Python, C, C++, JavaScript, C#, etc.
        """

        pattern = (
            r"[A-Za-z_][A-Za-z0-9_]*"      # Identifiers & Keywords
            r"|==|!=|<=|>=|&&|\|\|"        # Multi-character operators
            r"|[{}()\[\];,.+\-*/%=<>]"     # Symbols & Operators
        )

        return re.findall(pattern, code)