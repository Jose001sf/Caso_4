class Controlador_Cooperativa:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista
        if not self.modelo.viajes:
            self.modelo.viajes = self.vista.obtener_viajes_iniciales()
            self.modelo.guardar()

    def ejecutar(self):
        while True:
            self.vista.mostrar_menu()
            opcion = self.vista.pedir_opcion().strip()

            if opcion == "1":
                try:
                    codigo, hora, precio, asientos = self.vista.pedir_datos_viaje()
                    codigo = codigo.strip()
                    hora = hora.strip()

                    if codigo == "" or "," in codigo:
                        raise ValueError("Codigo obligatorio y sin comas")

                    if len(hora) != 5 or hora[2] != ":":
                        raise ValueError("La hora debe tener formato HH:MM")

                    hh, mm = hora.split(":")
                    if not hh.isdigit() or not mm.isdigit():
                        raise ValueError("La hora debe tener formato HH:MM")

                    viaje = self.modelo.registrar(codigo, hora, precio, asientos)
                    self.vista.mostrar_mensaje(f"Viaje {viaje.codigo} registrado")
                except ValueError as e:
                    self.vista.mostrar_error(e)

            elif opcion == "2":
                self.vista.mostrar_viajes(self.modelo.viajes)

            elif opcion == "3":
                try:
                    codigo, cantidad = self.vista.pedir_venta()
                    cant = int(cantidad)
                    if cant > 5:
                        raise ValueError("Maximo 5 asientos por boleto")

                    boleto = self.modelo.vender(codigo.strip(), cant)
                    viaje = self.modelo.buscar_por_codigo(boleto.codigo_viaje)
                    sobran = viaje.asientos if viaje else 0
                    self.vista.mostrar_mensaje(
                        f"Boleto Numero {boleto.numero} registrado  Total: ${boleto.total:.2f}  Quedan {sobran} asientos"
                    )
                except ValueError as e:
                    self.vista.mostrar_error(e)

            elif opcion == "4":
                texto = self.vista.pedir_busqueda()
                resultados = self.modelo.buscar(texto)
                self.vista.mostrar_viajes(resultados)

            elif opcion == "5":
                try:
                    num = self.vista.pedir_numero_boleto()
                    boleto = self.modelo.anular(num)
                    viaje = self.modelo.buscar_por_codigo(boleto.codigo_viaje)
                    cod = viaje.codigo if viaje else boleto.codigo_viaje
                    self.vista.mostrar_mensaje(
                        f"Boleto numero {boleto.numero} anulado"
                    )
                except ValueError as e:
                    self.vista.mostrar_error(e)

            elif opcion == "6":
                self.vista.mostrar_boletos(self.modelo.boletos)

            elif opcion == "7":
                datos = self.modelo.reporte()
                self.vista.mostrar_reporte(datos, self.modelo.viajes)

            elif opcion == "8":
                self.modelo.guardar()
                self.vista.mostrar_mensaje("Salir")
                break

            else:
                self.vista.mostrar_error("Ingrese otra opcion")