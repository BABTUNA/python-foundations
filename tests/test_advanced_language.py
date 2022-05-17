import pytest

from python_foundations import decorators, iterators


def test_countdown_implements_iterator_protocol():
    countdown = iterators.Countdown(2)
    assert iter(countdown) is countdown
    assert list(countdown) == [2, 1, 0]


def test_generators_are_lazy_and_batch_partial_input():
    values = (number * 2 for number in range(5))
    assert list(iterators.batched(values, 2)) == [(0, 2), (4, 6), (8,)]


def test_running_totals_and_transform_pipeline():
    assert list(iterators.running_totals([2, 3, 5])) == [2, 5, 10]
    pipeline = iterators.transform_pipeline([1, 2, 3], lambda value: value * 2, str)
    assert list(pipeline) == ["2", "4", "6"]


def test_read_nonblank_lines_closes_file(tmp_path):
    source = tmp_path / "notes.txt"
    source.write_text("first\n\n second \n", encoding="utf-8")
    assert list(iterators.read_nonblank_lines(source)) == ["first", "second"]
    source.unlink()


def test_count_calls_preserves_name_and_tracks_calls():
    @decorators.count_calls
    def double(value):
        return value * 2

    assert double(4) == 8
    assert double.calls == 1
    assert double.__name__ == "double"


def test_retry_returns_after_transient_failures():
    attempts = []

    @decorators.retry(attempts=3, exceptions=(RuntimeError,))
    def sometimes_fails():
        attempts.append(1)
        if len(attempts) < 3:
            raise RuntimeError("try again")
        return "ok"

    assert sometimes_fails() == "ok"
    assert len(attempts) == 3


def test_retry_reraises_final_error():
    @decorators.retry(attempts=2, exceptions=(RuntimeError,))
    def always_fails():
        raise RuntimeError("still broken")

    with pytest.raises(RuntimeError, match="still broken"):
        always_fails()


def test_open_text_closes_resource_after_error(tmp_path):
    destination = tmp_path / "output.txt"
    managed_file = None

    with pytest.raises(RuntimeError):
        with decorators.open_text(destination, "w") as text_file:
            managed_file = text_file
            text_file.write("saved")
            raise RuntimeError("stop")

    assert managed_file.closed
    assert destination.read_text(encoding="utf-8") == "saved"
