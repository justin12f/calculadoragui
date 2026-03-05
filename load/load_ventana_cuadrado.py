


from PyQt5 import QtWidgets , uic 
from clases.cuadrado import Cuadrado
class VentanaCuadrado ( QtWidgets.QDialog ) :
    
    def __init__ ( self ) : 
        super().__init__ ( )
        uic.loadUi( "gui/ventana_cuadrado.ui"  , self )
        self.show() 

        self.boton_suma.clicked.connect( self.botonSumarClick )
    def botonSumarClick ( self ) :

        num1 = int( self.edit_num1.text () )
  

        calculadora = Cuadrado(num1  )

        self.labelResultado.setText(str(calculadora.resultado))
