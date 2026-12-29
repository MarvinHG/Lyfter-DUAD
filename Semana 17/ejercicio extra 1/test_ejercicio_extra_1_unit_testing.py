import pytest
from ejercicio_extra_1_unit_testing import MathOperations

class TestMathOperations:
    #----------------------------------------------------------------------
    #------------------------- Positive Numbers ---------------------------
    #----------------------------------------------------------------------
    def test_sum_with_positive_numbers(self):
        # Arrange
        math = MathOperations(10, 20)
        expected = 30
        # Act
        result = math.sum_numbers()
        # Assert
        assert result == expected


    def test_calculate_average_with_positive_numbers(self):
        # Arrange
        math = MathOperations(10, 20)
        expected = 15
        #Act
        result = math.calculate_average()
        #Assert
        assert result == expected


    def test_divide_numbers_with_positive_numbers(self):
        # Arrange
        math = MathOperations(10, 20)
        expected = 0.5       
        #Act
        result = math.divide_numbers()       
        #Assert
        assert result == expected


    #----------------------------------------------------------------------
    #------------------------- Negative Numbers ---------------------------
    #----------------------------------------------------------------------

    def test_sum_with_negative_numbers(self):
        # Arrange
        math = MathOperations(-10, -20)
        expected = -30
        # Act
        result = math.sum_numbers()
        # Assert
        assert result == expected


    def test_calculate_average_with_negative_numbers(self):
        # Arrange
        math = MathOperations(-10, -20)
        expected = -15
        #Act
        result = math.calculate_average()
        #Assert
        assert result == expected


    def test_divide_numbers_with_negative_numbers(self):
        # Arrange
        math = MathOperations(-10, -20)
        expected = 0.5        
        #Act
        result = math.divide_numbers()       
        #Assert
        assert result == expected

    #----------------------------------------------------------------------
    #------------------------------ By Zero -------------------------------
    #----------------------------------------------------------------------

    def test_sum_with_zero(self):
        # Arrange
        math = MathOperations(10, 0)
        expected = 10
        # Act
        result = math.sum_numbers()
        # Assert
        assert result == expected


    def test_calculate_average_by_zero(self):
        # Arrange
        math = MathOperations(0, 0)
        expected = 0
        #Act
        result = math.calculate_average()
        #Assert
        assert result == expected


    def test_divide_by_zero(self):
        # Arrange
        math = MathOperations(10, 0)
        # Act & Assert
        with pytest.raises(ZeroDivisionError):
            math.divide_numbers()
