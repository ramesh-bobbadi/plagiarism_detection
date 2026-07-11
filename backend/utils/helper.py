"""
helper.py
"""

import os


class Helper:

    @staticmethod
    def get_extension(filename):

        return os.path.splitext(filename)[1].lower()

    @staticmethod
    def is_code(extension):

        return extension in [
            ".java",
            ".py",
            ".cpp",
            ".c",
            ".js",
            ".ts",
            ".cs"
        ]

    @staticmethod
    def is_document(extension):

        return extension in [
            ".txt",
            ".pdf",
            ".doc",
            ".docx"
        ]