from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from schemas import VehiculoRequest, VehiculoResponse
from schemas import VehiculoRequest, VehiculoResponse
from service import VehiculoService
from typing import List

app = FastAPI()

app.add_middleware(


    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],


)


servicio = VehiculoService()

@app.post("/api/vehiculos", response_model=VehiculoResponse, status_code=201)
def crear_vehiculo(vehiculo: VehiculoRequest):
    return servicio.registrar_vehiculo(vehiculo)

@app.get("/api/vehiculos", response_model=List[VehiculoResponse])
def obtener_vehiculos():
    return servicio.listar_vehiculos()

# Ejecutar con: uvicorn main:app --reload