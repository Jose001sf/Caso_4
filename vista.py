from modelo import Viaje

class Vista_Cooperativa:
    def obtener_viajes_iniciales(self):
        return [
            Viaje("1", "06:00", 9.50, 40),
            Viaje("2", "10:30", 9.50, 40),
            Viaje("3", "15:00", 10.00, 30),
        ]

    def mostrar_menu(self):
        print()
        print("COOPERATIVA CUENCA - GUAYAQUIL")
        print("1. Registrar viaje")
        print("2. Mostrar viajes")
        print("3. Vender boletos")
        print("4. Buscar por nombre")
        print("5. Anular boleto")
        print("6. Mostrar boletos")
        print("7. Reporte general")
        print("8. Salir")

    def pedir_opcion(self):
        return input("Opcion: ")

    def pedir_datos_viaje(self):
        codigo = input("Codigo: ")
        hora_salida = input("Hora: ")
        precio = input("Precio: ")
        asientos = input("Asientos: ")
        return codigo, hora_salida, precio, asientos

    def pedir_venta(self):
        codigo = input("Codigo viaje: ")
        cantidad = input("Cantidad: ")
        return codigo, cantidad

    def pedir_busqueda(self):
        return input("Buscar: ")

    def pedir_numero_boleto(self):
        return input("Numero de boleto: ")

    def mostrar_viajes(self, viajes):
        print()
        print("VIAJES")
        if not viajes:
            print("No hay viajes.")
            return
        print("Codigo     Hora       Precio        Asientos")
        for v in viajes:
            print(f"{v.codigo}{v.hora_salida}{v.precio}{v.asientos}")

    def mostrar_boletos(self, boletos):
        print()
        print("BOLETOS")
        if not boletos:
            print("No hay boletos")
            return
        for b in boletos:
            print(b)

    def mostrar_reporte(self, datos, viajes):
        asientos_libres = 0
        mayor = None
        for v in viajes:
            asientos_libres += v.asientos
            if mayor is None or v.asientos > mayor.asientos:
                mayor = v

        print()
        print("REPORTE GENERAL")
        print(f"Viajes: {datos['total_viajes']}")
        print(f"Asientos libres: {asientos_libres}")
        print(f"Boletos activos: {datos['boletos_activos']}")
        print(f"Boletos anulados: {datos['boletos_anulados']}")
        print(f"Total recaudado: ${datos['recaudacion_total']:.2f}")
        if mayor is not None:
            print(f"Viaje con mas asientos libres: {mayor.codigo} ({mayor.asientos})")
        else:
            print("No hay viajes con asientos libres")

    def mostrar_mensaje(self, texto):
        print(texto)

    def mostrar_error(self, texto):
        print(f"Error: {texto}")