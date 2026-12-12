
from unittest.mock import Mock
import sys
import os

# Add the application folder to Python's import path
sys.path.insert(
    0,
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "../app")
    )
)

import main


def test_hello_http_default_name():
    request = Mock()
    request.args.get.return_value = "World"

    body, status_code, headers = main.hello_http(request)

    assert status_code == 200
    assert "Hello, World!" in body


def test_hello_http_custom_name():
    request = Mock()
    request.args.get.return_value = "Harness"

    body, status_code, headers = main.hello_http(request)

    assert status_code == 200
    assert "Hello, Harness!" in body
