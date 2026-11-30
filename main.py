from modelo import Cooperativa
from vista import Vista_Cooperativa
from controlador import Controlador_Cooperativa


def main():
    modelo = Cooperativa()
    vista = Vista_Cooperativa()
    controlador = Controlador_Cooperativa(modelo, vista)
    controlador.ejecutar()

main()