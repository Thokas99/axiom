import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from export import export_rows  # noqa: E402


def test_basic():
    assert export_rows([{"id": 1, "name": "Ada"}], ["id", "name"]) == "id,name\n1,Ada\n"


def test_comma_in_name():
    out = export_rows([{"id": 1, "name": "Smith, Ada"}], ["id", "name"])
    assert out == 'id,name\n1,"Smith, Ada"\n'
