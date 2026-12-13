import pytest

from app import Figure


@pytest.fixture(scope="module")
def allowed_figures():
    print("\n[створюю allowed_figures один раз на модуль]")
    return list(Figure.FIGURES)
