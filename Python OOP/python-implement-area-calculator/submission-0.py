import math

class AreaCalc:
    # TODO: Implement calculate method
    def calculate(self, length: int, width = None) -> int:
        if width is None:
            result = math.pi * length * length
            return round(result, 2)
        else:
            return length * width

# Don't modify the following code
calc = AreaCalc()
print(calc.calculate(5))    
print(calc.calculate(4, 6))
