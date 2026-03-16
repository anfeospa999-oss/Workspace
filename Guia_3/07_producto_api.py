import os
from flask import Flask, jsonify, request, Response
from flask_cors import CORS
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

CORS(app)

class Producto:

    def __init__(self, id_producto: int, nombre: str, precio: float):
        self.__id = id_producto
        self.__nombre = nombre
        self.__precio = precio

    def to_dict(self) -> dict:
        return {
            "id": self.__id,
            "nombre": self.__nombre,
            "precio": self.__precio
        }

productos_db: list[Producto] = []

@app.route("/api/productos", methods=["GET"])
def listar_productos() -> tuple[Response, int]:

    datos = [producto.to_dict() for producto in productos_db]

    return jsonify({
        "total": len(datos),
        "productos": datos
    }), 200

@app.route("/api/productos", methods=["POST"])
def crear_producto() -> tuple[Response, int]:

    payload = request.get_json()

    if not payload or "nombre" not in payload or "precio" not in payload:
        return jsonify({
            "error": "Datos incompletos"
        }), 400

    nuevo_producto = Producto(
        len(productos_db) + 1,
        payload["nombre"],
        payload["precio"]
    )

    productos_db.append(nuevo_producto)

    return jsonify({
        "mensaje": "Producto creado",
        "data": nuevo_producto.to_dict()
    }), 201

if __name__ == "__main__":

    port = int(os.getenv("PORT", 5000))
    debug_mode = os.getenv("FLASK_DEBUG", "False").lower() == "true"

    app.run(host="0.0.0.0", port=port, debug=debug_mode)