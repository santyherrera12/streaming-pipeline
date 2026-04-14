import json
from kafka import KafkaConsumer
from pymongo import MongoClient

consumer = KafkaConsumer(
    "transacciones",
    bootstrap_servers="localhost:9092",
    value_deserializer=lambda v: json.loads(v.decode("utf-8")),
    auto_offset_reset="earliest",
    group_id="grupo-ventas"
)

client = MongoClient("mongodb://localhost:27017/")
db = client["streaming_db"]
coleccion = db["transacciones"]

print("Consumer iniciado. Esperando mensajes...")

for mensaje in consumer:
    transaccion = mensaje.value
    coleccion.insert_one(transaccion)
    print(f"Guardado en MongoDB: {transaccion}")