import pytest
from unittest.mock import mock_open, patch
from ejercicio_extra_3_unit_testing import read_lines

#Test 1 unittest.mock
def test_read_lines():
    # Arrange
    mock_file = mock_open(read_data="Hola\nPython\nEstoy aprendiendo\n")
    expected = ["Hola\n", "Python\n", "Estoy aprendiendo\n"]

    # Act
    with patch("builtins.open", mock_file):
        result = read_lines("archivo.txt")

    # Assert
    assert result == expected



#Test 2 file not found
def test_read_lines_file_not_found():
    # Arrange
    with patch("builtins.open", side_effect=FileNotFoundError):

        # Act & Assert
        with pytest.raises(FileNotFoundError):
            read_lines("file.txt")