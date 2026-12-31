import sys
from pathlib import Path

# judge.py is one folder up, so add that folder to where Python looks for modules
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from judge import parse_line, score_answer, score_from_checks



def test_socre_answer():
    assert score_answer("Here is my verdict:\nApology: no\nEmpathy: yes\nHelp: no")

def test_parse_line():
    assert parse_line("no") is False
    assert parse_line("yes") is True
    assert parse_line(" Yes ") is True


def test_score_from_checks():
    assert score_from_checks(False, True, False) == 2  # row 1: what do you expect?
    assert score_from_checks(False, False, False) == 1  # expect 1
    assert score_from_checks(True, False, True) == 3  # expect 3
    assert score_from_checks(True, True, True) == 4  # expect 4