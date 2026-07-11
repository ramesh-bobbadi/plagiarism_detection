"""
test_ai.py
"""

import requests


BASE_URL = "http://127.0.0.1:8000"


def test_ai_api():

    response = requests.get(f"{BASE_URL}/ai/")

    print(response.json())


if __name__ == "__main__":
    test_ai_api()