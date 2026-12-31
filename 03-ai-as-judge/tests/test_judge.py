from judge import score_answer, parse_line, score_from_checks


assert score_answer("Here is my verdict:\nApology: no\nEmpathy: yes\nHelp: no")


assert parse_line("no") is False
assert parse_line("yes") is True
assert parse_line(" Yes ") is True

assert score_from_checks(False, True, False) == 2  # row 1: what do you expect?
assert score_from_checks(False, False, False) == 1  # expect 1
assert score_from_checks(True, False, True) == 3  # expect 3
assert score_from_checks(True, True, True) == 4  # expect 4