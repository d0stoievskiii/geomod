import sys
from window import*

if __name__ == "__main__":
    print("a")
    app = QApplication(sys.argv)
    print("b")
    gui = Window()
    print("c")
    gui.show()
    print("d")
    sys.exit(app.exec_())