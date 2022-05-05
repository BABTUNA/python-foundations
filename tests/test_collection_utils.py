import pytest

from python_foundations import collection_utils


def test_unique_in_order_removes_later_duplicates():
    values = ["b", "a", "b", "c", "a"]
    assert collection_utils.unique_in_order(values) == ["b", "a", "c"]
    assert values == ["b", "a", "b", "c", "a"]


def test_unique_in_order_handles_empty_input():
    assert collection_utils.unique_in_order([]) == []


def test_group_by_initial_ignores_blanks_and_sorts_names():
    assert collection_utils.group_by_initial(["grace", "Ada", "alan", " "]) == {
        "A": ["Ada", "alan"],
        "G": ["grace"],
    }


def test_word_counts_normalizes_case_and_whitespace():
    assert collection_utils.word_counts([" Python", "pytest", "PYTHON", ""]) == {
        "python": 2,
        "pytest": 1,
    }


@pytest.mark.parametrize(
    "minimum, expected",
    [(60, [60, 75, 100]), (80, [100]), (101, [])],
)
def test_passing_scores(minimum, expected):
    assert collection_utils.passing_scores([40, 60, 75, 100], minimum) == expected


def test_invert_mapping_groups_duplicate_values():
    assert collection_utils.invert_mapping({"a": 1, "b": 2, "c": 1}) == {
        1: ["a", "c"],
        2: ["b"],
    }


def test_sort_records_uses_requested_field():
    records = [{"name": "Ada", "score": 90}, {"name": "Grace", "score": 95}]
    sorted_records = collection_utils.sort_records(records, "score", reverse=True)
    assert sorted_records[0]["name"] == "Grace"


def test_coordinate_grid_and_common_values():
    assert collection_utils.coordinate_grid(2, 2) == [(0, 0), (1, 0), (0, 1), (1, 1)]
    assert collection_utils.common_values([1, 2, 3], [2, 3, 4]) == {2, 3}
