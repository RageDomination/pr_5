import pytest
from app import divide

def test_divide_zero():
    with pytest.raises(ZeroDivisionError):
        divide(10, 0)


# skip
@pytest.mark.skip(reason="демо skip")
def test_skip():
    assert 1 == 2


# xfail
@pytest.mark.xfail
def test_xfail():
    assert 1 == 2