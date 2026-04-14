import json
import time
import random
from datetime import datetime
from kafka import KafkaProducer

PRODUCTOS = ["Laptop", "Mouse", "Teclado", "Monitor", "Auriculares", "Webcam", "SSD", "RAM"]
CIUDADES = ["Madrid", "Lisboa", "Bogotá", "Ciudad de México", "Buenos Aires"]

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

print("Producer iniciado. Enviando transacciones...")

while True:
    transaccion = {
        "id": random.randint(1000, 9999),
        "producto": random.choice(PRODUCTOS),
        "cantidad": random.randint(1, 10),
        "precio_unitario": round(random.uniform(10.0, 1500.0), 2),
        "ciudad": random.choice(CIUDADES),
        "timestamp": datetime.utcnow().isoformat()
    }

    producer.send("transacciones", value=transaccion)
    print(f"Enviado: {transaccion}")
    time.sleep(2)