from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import sqlite3

app = FastAPI()


class Facturas(BaseModel):
    id: int | None=None
    numero_factura:int
    fecha: str
    cliente: str
    total:int

class FacturasCreate(BaseModel):
    numero_factura:int
    fecha: str
    cliente: str
    total:int

class FacturasUpdate(BaseModel):
    cliente: str
    
    total:int
##===========================================================================
#resuelto, codigo correcto
@app.get("/facturas")
async def obtenerFacturas():

    #inicia la conexion con la base de datos
    conexion = sqlite3.connect("master.db")

    
    conexion.row_factory = sqlite3.Row


    cursor = conexion.cursor()


    respuesta = cursor.execute(f"SELECT * FROM facturas ORDER BY fecha DESC")


    data=respuesta.fetchall()


    conexion.close()

    return [dict(factura) for factura in data]
##===========================================================================

@app.get("/factura/{id}")
async def obtenerFactura(id: int):


    conexion = sqlite3.connect("master.db")


    conexion.row_factory = sqlite3.Row


    cursor = conexion.cursor()


    respuesta = cursor.execute("SELECT * FROM facturas WHERE id = ?", (id,))


    resultado = respuesta.fetchone()


    conexion.close()


    return resultado

@app.post("/facturas")
async def crear_factura(factura: FacturasCreate):

    conexion = sqlite3.connect("master.db")

    conexion.row_factory = sqlite3.Row

    cursor = conexion.cursor()

    cursor.execute("INSERT INTO facturas (numero_factura, fecha, cliente, total) VALUES (?, ?, ?, ?)",(factura.numero_factura, factura.fecha, factura.cliente, factura.total))

    conexion.commit()

    conexion.close()

    return "factura agregada correctamente"