from load.load_menu import Menu
from PyQt5 import QtWidgets 
import sys 


def main ( ) :
    app = QtWidgets.QApplication ( sys.argv )
    menu = Menu()
    sys.exit(app.exec_())
    


if __name__ == "__main__" : 
    main()