"""
code_features.py

Extract useful features from source code.
"""

import re


class CodeFeatures:

    @staticmethod
    def count_lines(code):
        return len(code.splitlines())

    @staticmethod
    def count_comments(code):

        single = len(re.findall(r"//.*|#.*", code))
        multi = len(re.findall(r"/\*.*?\*/", code, flags=re.DOTALL))

        return single + multi

    @staticmethod
    def count_functions(code):

        patterns = [
            r"\bdef\s+\w+",
            r"\bpublic\s+\w+",
            r"\bprivate\s+\w+",
            r"\bprotected\s+\w+",
            r"\bfunction\s+\w+"
        ]

        total = 0

        for pattern in patterns:
            total += len(re.findall(pattern, code))

        return total

    @staticmethod
    def count_variables(code):

        pattern = r"\b[a-zA-Z_][a-zA-Z0-9_]*\b"

        words = re.findall(pattern, code)

        keywords = {
            "if","else","while","for","return","class","public",
            "private","protected","static","void","int","float",
            "double","String","true","false","null","import",
            "from","def","function","new","this","try","catch"
        }

        variables = [w for w in words if w not in keywords]

        return len(set(variables))