import pytest
from calculator_27_08 import addition, normal_division

@pytest.mark.smoke
def test_add_positive_numbers():
    assert addition(2, 3) == 5
    
def test_add_negative_numbers():
    assert addition(-2, -3) == -5
    
@pytest.mark.slow
def test_divide():
    assert normal_division(10, 2) == 5
    
def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        normal_division(10, 0)
        
        
    """
    python.exe -m pip install --upgrade pip
     
    python -m pip install pytest 
    
    cd Calculator_27_08
      
    python -m unittest test_calculator_26_11.py -v
    
    output: test_addition_false (test_calculator_26_11.TestAddition.test_addition_false) ... ok
            test_addition_true (test_calculator_26_11.TestAddition.test_addition_true) ... ok
            test_addition_type_error (test_calculator_26_11.TestAddition.test_addition_type_error) ... ok
            test_division (test_calculator_26_11.TestDivision.test_division) ... ok
            test_division_by_zero (test_calculator_26_11.TestDivision.test_division_by_zero) ... ok

            ----------------------------------------------------------------------
            Ran 5 tests in 0.001s

            OK
    
    
    PS F:\python Programs 2\Calculator_27_08> python -m unittest test_calculator_26_11.py
    .....
    ----------------------------------------------------------------------
    Ran 5 tests in 0.001s

    OK
    
    
    
    PYTEST OUTPUTS:
    
    
    
    PS F:\python Programs 2\Calculator_27_08> python -m pytest test_calc_pytest_26_11.py -v                           
======================================================== test session starts ========================================================
platform win32 -- Python 3.14.7, pytest-9.2.0, pluggy-1.7.0 -- C:\Program Files\Python314\python.exe
cachedir: .pytest_cache
rootdir: F:\python Programs 2\Calculator_27_08
collected 4 items                                                                                                                    

test_calc_pytest_26_11.py::test_add_positive_numbers PASSED                                                                    [ 25%]
test_calc_pytest_26_11.py::test_add_negative_numbers PASSED                                                                    [ 50%]
test_calc_pytest_26_11.py::test_divide PASSED                                                                                  [ 75%]
test_calc_pytest_26_11.py::test_divide_by_zero PASSED                                                                          [100%]

========================================================= 4 passed in 0.03s =========================================================
    
    
    
  PS F:\python Programs 2\Calculator_27_08> python -m pytest test_calc_pytest_26_11.py::test_add_positive_numbers -v
======================================================== test session starts ========================================================
platform win32 -- Python 3.14.7, pytest-9.2.0, pluggy-1.7.0 -- C:\Program Files\Python314\python.exe
cachedir: .pytest_cache
rootdir: F:\python Programs 2\Calculator_27_08
collected 1 item                                                                                                                     

test_calc_pytest_26_11.py::test_add_positive_numbers PASSED                                                                    [100%]

========================================================= 1 passed in 0.03s =========================================================



PS F:\python Programs 2\Calculator_27_08> python -m pytest test_calc_pytest_26_11.py::test_divide -v              
======================================================== test session starts ========================================================
platform win32 -- Python 3.14.7, pytest-9.2.0, pluggy-1.7.0 -- C:\Program Files\Python314\python.exe
cachedir: .pytest_cache
rootdir: F:\python Programs 2\Calculator_27_08
collected 1 item                                                                                                                     

test_calc_pytest_26_11.py::test_divide PASSED                                                                                  [100%]

========================================================= 1 passed in 0.03s =========================================================



SMOKE AND SLOW THINGS output:

========================================================= warnings summary ==========================================================
test_calc_pytest_26_11.py:41
  F:\python Programs 2\Calculator_27_08\test_calc_pytest_26_11.py:41: SyntaxWarning: "\p" is an invalid escape sequence. Such sequences will not work in the future. Did you mean "\\p"? A raw string is also an option.
    PS F:\python Programs 2\Calculator_27_08> python -m unittest test_calculator_26_11.py

test_calc_pytest_26_11.py:4
  F:\python Programs 2\Calculator_27_08\test_calc_pytest_26_11.py:4: PytestUnknownMarkWarning: Unknown pytest.mark.smoke - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    @pytest.mark.smoke

test_calc_pytest_26_11.py:11
  F:\python Programs 2\Calculator_27_08\test_calc_pytest_26_11.py:11: PytestUnknownMarkWarning: Unknown pytest.mark.slow - is this a typo?  You can register custom marks to avoid this warning - for details, see https://docs.pytest.org/en/stable/how-to/mark.html
    @pytest.mark.slow

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
=========================================== 1 passed, 13 deselected, 3 warnings in 0.05s ============================================



when after added pytest.ini file
 
 the output:
 
 PS F:\python Programs 2\Calculator_27_08> python -m pytest -m smoke
======================================================== test session starts ========================================================
platform win32 -- Python 3.14.7, pytest-9.2.0, pluggy-1.7.0
rootdir: F:\python Programs 2\Calculator_27_08
configfile: pytest.ini
collected 14 items / 13 deselected / 1 selected                                                                                      

test_calc_pytest_26_11.py .                                                                                                    [100%]

================================================= 1 passed, 13 deselected in 0.03s ==================================================
    """