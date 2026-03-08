from flask import Flask, render_template
from controlador.controlador import mostrar_productos, agregar_producto, ver_pedido, confirmar_pedido

app = Flask(__name__)

@app.route('/')
def inicio():
    return mostrar_productos()


@app.route('/agregar/<int:id>')
def agregar(id):
    return agregar_producto(id)


@app.route('/pedido')
def pedido():
    return ver_pedido()


@app.route('/confirmar', methods=['POST'])
def confirmar():
    return confirmar_pedido()

@app.route("/catalogo")
def catalogo():
    return render_template("catalogo.html")

if __name__ == "__main__":
    app.run(debug=True)