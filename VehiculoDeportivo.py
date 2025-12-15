from vehiculo import vehiculo

class vehiculo_deportivo(vehiculo):
    def __init__(self, matricula, marca, modelo, velocidad_max):
        super().__init__(matricula, marca, modelo)
        self._velocidad_max = velocidad_max
    
    def 