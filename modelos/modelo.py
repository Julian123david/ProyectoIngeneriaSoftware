class Producto:

    def __init__(self, id, nombre, precio):
        self.id = id
        self.nombre = nombre
        self.precio = precio


productos = [
    Producto(1, "Filtro de aceite", 40000),
    Producto(2, "Llanta tractor", 350000),
    Producto(3, "Bomba hidráulica", 500000)
]


def obtener_productos():
    return productos


def obtener_producto(id):
    for p in productos:
        if p.id == id:
            return p