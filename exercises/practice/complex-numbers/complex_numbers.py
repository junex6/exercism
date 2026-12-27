import math

class ComplexNumber:
    def __init__(self, real, imaginary):
        self.real = real
        self.imaginary = imaginary

    @classmethod
    def _complexify(cls, other):
        if isinstance(other, cls):
            return other
        if isinstance(other, (int, float)):
            return cls(other, 0)
        return None

    def __eq__(self, other):
        other_c = self._complexify(other)
        return self.real == other_c.real and self.imaginary == other_c.imaginary

    def conjugate(self):
        return ComplexNumber(self.real, -self.imaginary)

    def __abs__(self):
        return (self.real ** 2 + self.imaginary ** 2) ** 0.5
        
    def __add__(self, other):
        other_c = self._complexify(other)
        return ComplexNumber(self.real + other_c.real, self.imaginary + other_c.imaginary)

    def __radd__(self, other):
        other_c = self._complexify(other)
        return other_c + self

    def __sub__(self, other):
        other_c = self._complexify(other)
        return ComplexNumber(self.real - other_c.real, self.imaginary - other_c.imaginary)

    def __rsub__(self, other):
        other_c = self._complexify(other)
        return other_c - self

    def __mul__(self, other):
        other_c = self._complexify(other)
        real = self.real * other_c.real - self.imaginary * other_c.imaginary
        imaginary = self.imaginary * other_c.real + self.real * other_c.imaginary
        return ComplexNumber(real, imaginary)

    def __rmul__(self, other):
        other_c = self._complexify(other)
        return other_c * self

    def __truediv__(self, other):
        other_c = self._complexify(other)
        real = (self.real * other_c.real + self.imaginary * other_c.imaginary) / (other_c.real ** 2 + other_c.imaginary ** 2)
        imaginary = (self.imaginary * other_c.real - self.real * other_c.imaginary) / (other_c.real ** 2 + other_c.imaginary ** 2)
        return ComplexNumber(real, imaginary)

    def __rtruediv__(self, other):
        other_c = self._complexify(other)
        return other_c / self

    def exp(self):
        real = math.exp(self.real) * math.cos(self.imaginary)
        imaginary = math.exp(self.real) * math.sin(self.imaginary)
        return ComplexNumber(real, imaginary)
