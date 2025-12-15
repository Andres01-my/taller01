from vehiculo import vehiculo

class vehiculo_turismo(vehiculo):
    def __init__(self, matricula, marca, modelo, num_asientos: int):
        super().__init__(matricula, marca, modelo)
        self._num_asientos = num_asientos
        
    def mostrar_datos(self):
        return f"matriculas: {self._matricula}\nMarca: {self._marca}\nModelo: {self._modelo}\n"
    