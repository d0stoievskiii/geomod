from PySide6.QtWidgets import *
from glcanvas import *
import models

class Window(QMainWindow):

    def __init__(self):
        super(Window, self).__init__()
        print("init")
        self.setGeometry(100, 100, 600, 400)
        self.setWindowTitle("MyGLDrawer")
        self.canvas = GLCanvas()
        self.setCentralWidget(self.canvas)

        self.model = models.Model()
        self.canvas.set_model(self.model)
