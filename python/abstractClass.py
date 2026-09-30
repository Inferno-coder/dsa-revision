from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area():
        pass
    
class Square(Shape):
    def __init__(self,side):
        self.side=side
    def area(self):
        return self.side * self.side


sq=Square(9);
print(sq.area())
