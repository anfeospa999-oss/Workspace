from flask import Blueprint, request, jsonify, Response
from models import db, Usuario, Producto
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity

api_bp = Blueprint("api", __name__)

@api_bp.route("/usuarios", methods=["POST"])
def registrar_usuario() -> tuple[Response, int]:
    data = request.get_json()

    usuario = Usuario(
        username=data["username"],
        password_hash=generate_password_hash(data["password"]),
        rol=data.get("rol", "Operario")
    )

    db.session.add(usuario)
    db.session.commit()

    return jsonify({"mensaje": "Usuario creado"}), 201

@api_bp.route("/login", methods=["POST"])
def login() -> tuple[Response, int]:
    data = request.get_json()

    usuario = Usuario.query.filter_by(
        username=data.get("username")
    ).first()

    if usuario and check_password_hash(
        usuario.password_hash,
        data.get("password")
    ):
        identidad = {
            "username": usuario.username,
            "rol": usuario.rol
        }

        token = create_access_token(identity=identidad)

        return jsonify({
            "mensaje": "Login exitoso",
            "token": token
        }), 200

    return jsonify({"error": "Credenciales inválidas"}), 401

@api_bp.route("/productos", methods=["POST"])
@jwt_required()
def crear_producto() -> tuple[Response, int]:

    usuario_actual = get_jwt_identity()

    if usuario_actual.get("rol") != "Admin":
        return jsonify({
            "error": "Forbidden: Solo Admin puede crear productos"
        }), 403

    data = request.get_json()

    producto = Producto(
        nombre=data["nombre"],
        precio=data["precio"]
    )

    db.session.add(producto)
    db.session.commit()

    return jsonify({
        "mensaje": "Producto creado",
        "producto": producto.serializar()
    }), 201