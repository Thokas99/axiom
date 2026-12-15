import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from posts import post_url  # noqa: E402
from slug import slugify  # noqa: E402
from tags import tag_key  # noqa: E402


def test_basic():
    assert slugify("Hello World") == "hello-world"


def test_url():
    assert post_url("Hello World") == "/blog/hello-world"


def test_tag_key():
    assert tag_key("Machine Learning") == "machine_learning"
