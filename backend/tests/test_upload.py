"""
test_upload.py

Basic upload API test
"""

import requests


BASE_URL = "http://127.0.0.1:8000"


def test_upload_api():

    response = requests.get(f"{BASE_URL}/upload/")

    print(response.json())


if __name__ == "__main__":
    test_upload_api()