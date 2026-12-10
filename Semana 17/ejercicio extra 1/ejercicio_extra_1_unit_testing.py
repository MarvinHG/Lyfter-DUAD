'''
Ejercicio Extra 1 de Unit Testing

Cree una clase de pruebas que contenga al menos 3 funciones que operen con números 
(como suma, promedio, conversión, etc.) y escriba:
    - Un caso con números positivos
    - Un caso con números negativos
    - Un caso con ceros
'''

class MathOperations():
    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2

    def sum_numbers(self):
        return self.num1 + self.num2


    def calculate_average(self):
        return (self.num1 + self.num2)/2


    def divide_numbers(self):
        return (self.num1/self.num2)


math = MathOperations(10 , 20)
print(math.sum_numbers())
print(math.calculate_average())
print(math.divide_numbers())
