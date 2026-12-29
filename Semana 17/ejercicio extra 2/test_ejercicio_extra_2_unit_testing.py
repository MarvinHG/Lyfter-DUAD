import pytest
from ejercicio_extra_2_unit_testing import divide


# Test 1: positive numbers
def test_divide_positive_numbers():
    # Arrange
    num1 = 10
    num2 = 2
    expected = 5.0
    
    #Act
    result = divide(num1, num2)
    
    #Assert
    assert result == expected

# Test 2: divide by 0
def test_divide_by_zero_error_message():
    # Arrange
    num1 = 10
    num2 = 0
    expected = "No se puede dividir por cero"

    # Act & Assert
    with pytest.raises(ValueError, match=expected):
        divide(num1, num2)

# Test 2: divide by 0
def test_divide_by_string():
    # Arrange
    num1 = 10
    num2 = "0"

    # Act & Assert
    with pytest.raises(TypeError):
        divide(num1, num2)