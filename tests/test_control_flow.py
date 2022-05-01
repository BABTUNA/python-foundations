import pytest

from python_foundations import control_flow


@pytest.mark.parametrize(
    "score, expected",
    [(100, "A"), (90, "A"), (89, "B"), (70, "C"), (60, "D"), (0, "F")],
)
def test_letter_grade(score, expected):
    assert control_flow.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, 101])
def test_letter_grade_rejects_out_of_range_scores(score):
    with pytest.raises(ValueError, match="between 0 and 100"):
        control_flow.letter_grade(score)


@pytest.mark.parametrize("number, expected", [(0, 1), (1, 1), (5, 120), (10, 3628800)])
def test_factorial(number, expected):
    assert control_flow.factorial(number) == expected


def test_fizz_buzz_boundary_values():
    assert control_flow.fizz_buzz(0) == []
    assert control_flow.fizz_buzz(15)[-3:] == ["13", "14", "FizzBuzz"]


@pytest.mark.parametrize(
    "command, expected",
    [
        ("quit", "stop"),
        ("OPEN notes.txt", "open:notes.txt"),
        ("save", "save:current"),
        ("save report.txt", "save:report.txt"),
        ("delete all", "unknown"),
    ],
)
def test_describe_command(command, expected):
    assert control_flow.describe_command(command) == expected


@pytest.mark.parametrize("candidate", [2, 3, 5, 97])
def test_is_prime(candidate):
    assert control_flow.is_prime(candidate)


@pytest.mark.parametrize("candidate", [-1, 0, 1, 4, 100])
def test_is_not_prime(candidate):
    assert not control_flow.is_prime(candidate)


def test_multiplication_table_honors_requested_size():
    assert control_flow.multiplication_table(3, 4) == [3, 6, 9, 12]
    assert control_flow.multiplication_table(3, 0) == []
