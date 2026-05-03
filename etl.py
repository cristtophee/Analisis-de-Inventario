from faker import Faker
import mysql.connector
import random
from datetime import datetime

fake = Faker()

conexion = mysql.connector.connect(
    host="localhost",
    user="python_user",
    password="1234",
    database="inventory_db"
)

cursor = conexion.cursor()

# Insertar productos base
productos = [
    ("Laptop HP", "Electrónica"),
    ("Mouse Logitech", "Electrónica"),
    ("Silla Oficina", "Hogar"),
    ("Mesa Madera", "Hogar"),
    ("Camisa Casual", "Ropa")
]

for nombre, categoria in productos:
    cursor.execute("INSERT INTO productos (nombre, categoria, precio) VALUES (%s, %s, %s)",
                   (nombre, categoria, random.randint(10, 1000)))

conexion.commit()

# Generar movimientos de inventario
for _ in range(100):
    cursor.execute("SELECT id_producto FROM productos ORDER BY RAND() LIMIT 1")
    producto = cursor.fetchone()[0]

    tipo = random.choice(["entrada", "salida"])
    cantidad = random.randint(1, 10)

    cursor.execute("""
        INSERT INTO inventario (id_producto, tipo_movimiento, cantidad, fecha)
        VALUES (%s, %s, %s, %s)
    """, (producto, tipo, cantidad, fake.date_between(start_date='-3m', end_date='today')))

conexion.commit()
conexion.close()