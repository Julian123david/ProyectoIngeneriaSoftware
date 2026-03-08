from flask import render_template, request
from modelos.modelo import obtener_productos, obtener_producto

carrito = []

def mostrar_productos():
    productos = obtener_productos()
    return render_template("index.html", productos=productos)


def agregar_producto(id):
    producto = obtener_producto(id)
    carrito.append(producto)
    return render_template("pedido.html", carrito=carrito)


def ver_pedido():
    return render_template("pedido.html", carrito=carrito)


def confirmar_pedido():
    nombre = request.form["nombre"]
    direccion = request.form["direccion"]
    return render_template("confirmacion.html", nombre=nombre)

