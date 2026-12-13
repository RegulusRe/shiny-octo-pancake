import pytest

from app import Figure


@pytest.fixture
def length():
    return 10


@pytest.fixture
def square(length):
    return Figure("квадрат", length)


@pytest.mark.unit
def test_triangle_type():
    assert Figure("трикутник", 4).type == "трикутник"


@pytest.mark.parametrize("figure_type", Figure.FIGURES)
def test_allowed_figure(figure_type):
    assert Figure(figure_type, 1).type == figure_type


@pytest.mark.unit
def test_square_length(square):
    assert square.get_figure_length == 10


def test_square_type(square):
    assert square.type == "квадрат"


@pytest.mark.parametrize("figure_type", ["коло", "ромб", "", "Квадрат"])
def test_invalid_figure(figure_type):
    with pytest.raises(AssertionError):
        Figure(figure_type, 1)


@pytest.mark.parametrize("bad_length", [0, -1, -100])
def test_invalid_length(bad_length):
    with pytest.raises(AssertionError):
        Figure("квадрат", bad_length)


def test_module_fixture_first(allowed_figures):
    assert "квадрат" in allowed_figures


def test_module_fixture_second(allowed_figures):
    assert len(allowed_figures) == 3


def test_text_file(tmp_path):
    path = tmp_path / "result.txt"
    path.write_text("готово", encoding="utf-8")
    assert path.read_text(encoding="utf-8") == "готово"
