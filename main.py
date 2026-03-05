from load.load_ventana_calculadora import VentanaCalculadora
from load.load_ventana_cuadrado import VentanaCuadrado
from load.load_ventana_multiplicacion import VentanaMultiplicacion
from load.load_ventana_resta import VentanaResta
from PyQt5 import QtWidgets 
import sys 


def main ( ) :
    app = QtWidgets.QApplication ( sys.argv )
    ventana_caculadora =  VentanaCalculadora()
    ventana_cuadrado = VentanaCuadrado()
    ventana_multiplicacion =  VentanaMultiplicacion()
    ventana_resta = VentanaResta()

    sys.exit(app.exec_())


if __name__ == "__main__" : 
    main()