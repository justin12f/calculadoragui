from PyQt5 import QtWidgets , uic 
from clases.multiplicacion import Multiplicacion


class VentanaMultiplicacion ( QtWidgets.QDialog ) :
    def __init__ ( self ) : 
        super().__init__ ( )
        uic.loadUi( "gui/ventana_multiplicacion.ui"  , self )
        self.show() 

        self.boton_suma.clicked.connect( self.botonSumarClick )
    def botonSumarClick ( self ) :

        num1 = int( self.edit_num1.text () )
        num2 = int( self.edit_num1.text () )

        calculadora = Multiplicacion(num1 , num2 )

        self.labelResultado.setText(str(calculadora.resultado))
