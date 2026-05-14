import pytest
from app import add, is_even

@pytest.fixture
def sample_data():
    return 10

def test_fixture(sample_data):
    assert sample_data == 10

@pytest.mark.parametrize("a,b,result", [
    (2, 3, 5),
    (5, 5, 10),
    (0, 1, 1)
])
def test_add(a, b, result):
    assert add(a, b) == result