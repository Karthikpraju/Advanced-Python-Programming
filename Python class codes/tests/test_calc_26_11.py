import pytest

def is_even(number):
    return number % 2 == 0

@pytest.mark.parametrize("number, expected", [(2, True),(7, False), (0, True), (-4, True), (-3, False),],)
def test_is_even(number, expected):
    assert is_even(number) == expected
    
    """
    PS F:\python Programs 2\Calculator_27_08> python -m pytest test_calc_26_11.py -v
======================================================== test session starts ========================================================
platform win32 -- Python 3.14.7, pytest-9.2.0, pluggy-1.7.0 -- C:\Program Files\Python314\python.exe
cachedir: .pytest_cache
rootdir: F:\python Programs 2\Calculator_27_08
collected 5 items                                                                                                                    

test_calc_26_11.py::test_is_even[2-True] PASSED                                                                                [ 20%]
test_calc_26_11.py::test_is_even[7-False] PASSED                                                                               [ 40%]
test_calc_26_11.py::test_is_even[0-True] PASSED                                                                                [ 60%]
test_calc_26_11.py::test_is_even[-4-True] PASSED                                                                               [ 80%]
test_calc_26_11.py::test_is_even[-3-False] PASSED                                                                              [100%]

========================================================= 5 passed in 0.04s =========================================================


    """