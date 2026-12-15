import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import api  # noqa: E402
import app  # noqa: E402
import utils  # noqa: E402


def test_greet():
    assert app.greet(1) == "Hello, Ada"


def test_api():
    assert api.user_json(2) == {"id": 2, "name": "Lin", "total": 2}


def test_prefs():
    assert app.prefs(1)["user"] == "Ada"
    assert utils.get_user_count() == 2
