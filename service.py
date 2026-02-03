from fastapi import HTTPException
from repository import VehiculoRepository


class VehiculoService:
    def __init__(self):
        self.repo = VehiculoRepository()

    def registrar_vehiculo(self, data):

        if len(data.placa) < 4 or data.placa[3] != '-':
            raise HTTPException(status_code=400, detail="La placa debe tener un guion en la 4ta posicion asi como se indica en el cuadro de texto")


        impuesto_base = data.valor_comercial * 0.025


        if data.fabricacion < 2010:
            impuesto_base += (impuesto_base * 0.10)

        vocales = ['A', 'E', 'I', 'O', 'U', 'a', 'e', 'i', 'o', 'u']
        if data.marca[0] in vocales:
            impuesto_base -= 30.00

        impuesto_final = max(0, impuesto_base)


        parte1 = data.placa[:3]
        parte2 = str(len(data.propietario))
        parte3 = str(data.fabricacion)[-1]
        codigo = f"{parte1}{parte2}{parte3}"

        nuevo_vehiculo = data.dict()
        nuevo_vehiculo.update({
            "impuesto": impuesto_final,
            "codigo_revision": codigo
        })

        return self.repo.guardar(nuevo_vehiculo)

    def listar_vehiculos(self):
        return self.repo.obtener_todos()