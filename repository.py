db_vehiculos = []

class VehiculoRepository:
    def guardar(self,vehichulo: diet):
        db_vehiculos.append(vehichulo)
        return vehichulo

    def obtener_todos(self):
        return db_vehiculos





