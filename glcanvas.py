from PySide6 import QtOpenGLWidgets
from PySide6.QtWidgets import *
from OpenGL.GL import *

class GLCanvas(QtOpenGLWidgets.QOpenGLWidget):

    def __init__(self):
        super(GLCanvas, self).__init__()
        self.width = 0
        self.height = 0

        self.model = None

    def initializeGL(self):
        #glClearColor(1.0, 1.0, 1.0, 1.0)
        glClear(GL_COLOR_BUFFER_BIT)

    def resizeGL(self, _width, _height):
        #store sizes
        self.width = _width
        self.height = _height

        #viewport setting
        glViewport(0, 0, self.width, self.height)
        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()

        glOrtho(0.0, self.width, 0.0, self.height, -1.0, 1.0)

        glMatrixMode(GL_MODELVIEW)
        glLoadIdentity()

    def paintGL(self):
        #clear buffer
        glClear(GL_COLOR_BUFFER_BIT)

        if (self.model == None or self.model.isEmpty()):
            return
        
        verts = self.model.get_verts
        glShadeModel(GL_SMOOTH)
        glColor3f(0.0, 1.0, 0.0)
        
        glBegin(GL_TRIANGLES)

        for vtx in verts:
            glVertex2f(vtx.get_x(), vtx.get_y())
        
        glEnd()

    def set_model(self, model):
        self.model = model