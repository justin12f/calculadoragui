from PyQt5 import QtWidgets , uic 
from load.load_ventana_calculadora import VentanaCalculadora
from load.load_ventana_cuadrado import VentanaCuadrado
from load.load_ventana_multiplicacion import VentanaMultiplicacion
from load.load_ventana_resta import VentanaResta
from PyQt5 import QtWidgets 



class Menu ( QtWidgets.QMainWindow ) :
    def __init__ ( self ) : 
        super().__init__ ( )
        uic.loadUi( "gui/Menu.ui"  , self )
        self.showMaximized()
     

        self.actionSuma.triggered.connect ( self.ingresar_suma )
        self.actionCuadrado.triggered.connect( self.ingresar_cuadrado )
        self.actionMultiplicacion.triggered.connect( self.ingresar_multiplicacion )
        self.actionResta.triggered.connect( self.ingresar_resta )
        self.actionSalir_2.triggered.connect( self.salir )
        

    def ingresar_suma ( self ) :
        ventana_caculadora =  VentanaCalculadora()
        ventana_caculadora.exec()

    def ingresar_multiplicacion ( self ) :
        ventana_multiplicacion =  VentanaMultiplicacion()
        ventana_multiplicacion.exec()

    def ingresar_cuadrado ( self ) :
        ventana_cuadrado =  VentanaCuadrado()
        ventana_cuadrado.exec()

    def ingresar_resta ( self ) :
        ventana_resta =  VentanaResta()
        ventana_resta.exec()

    def salir ( self ) : 
        self.close()