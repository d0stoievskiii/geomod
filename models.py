class Point:
    def __init__(self):
        self.x = 0
        self.y = 0
    
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def set_x(self, x):
        self.x = x

    def set_y(self, y):
        self.y = y

    def get_x(self):
        return self.x
    
    def get_y(self):
        return self.y
    

class Model:
    def __init__(self):
        self.verts = []
        p1 = Point(100.0, 100.0)
        p2 = Point(200.0, 100.0)
        p3 = Point(150.0, 175.0)

        self.verts.append(p1)
        self.verts.append(p2)
        self.verts.append(p3)

    def get_verts(self):
        return self.verts
    
    def isEmpty(self):
        return len(self.verts) == 0
