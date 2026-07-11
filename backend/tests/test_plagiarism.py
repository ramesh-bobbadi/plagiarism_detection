"""
test_plagiarism.py
"""

import requests


BASE_URL = "http://127.0.0.1:8000"


def test_plagiarism_api():

    response = requests.get(f"{BASE_URL}/plagiarism/")

    print(response.json())


if __name__ == "__main__":
    test_plagiarism_api()