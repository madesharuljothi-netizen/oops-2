class square:

    def __init__(self,side):
        self.side = side

    def area(self):
        print(self.side*self.side)

area1 = square(10)
area1.area()