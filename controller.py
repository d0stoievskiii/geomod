from PyQt5.QtWidgets import QMainWindow, QHBoxLayout
from gui.myapp import Ui_myApp
from glcanvas import GLCanvas

class AppController(QMainWindow,Ui_myApp):
    def __init__(self):
        super().__init__()
        super().setupUi(self)

        #cria openGL canvas
        self.glcanvas = GLCanvas()
        self.glcanvas.setParent(self.canvas)
        horizontalLayout = QHBoxLayout(self.canvas)
        horizontalLayout.setParent(self.canvas)
        horizontalLayout.setContentsMargins(0,0,0,0)
        horizontalLayout.setSpacing(0)
        horizontalLayout.addWidget(self.glcanvas)
