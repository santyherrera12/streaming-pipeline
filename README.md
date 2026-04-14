# Streaming Pipeline con Docker, Kafka y MongoDB

Pipeline de datos en tiempo real que simula transacciones de venta, las transmite a través de Apache Kafka y las persiste en MongoDB. Todo el stack corre en contenedores Docker.

## Arquitectura
[Producer] → [Apache Kafka] → [Consumer] → [MongoDB]
## Tecnologías

- **Apache Kafka** — sistema de mensajería para streaming en tiempo real
- **MongoDB** — base de datos NoSQL para persistencia de documentos
- **Docker Compose** — orquestación de contenedores
- **Python** — producer y consumer del pipeline
- **kafka-python** — cliente Kafka para Python
- **pymongo** — cliente MongoDB para Python

## Estructura del proyecto
streaming-pipeline/
├── docker-compose.yml       # Infraestructura: Kafka, Zookeeper, MongoDB
├── producer/
│   ├── producer.py          # Genera transacciones y las envía a Kafka
│   └── requirements.txt
├── consumer/
│   ├── consumer.py          # Consume mensajes de Kafka y los guarda en MongoDB
│   └── requirements.txt
└── README.md

## Requisitos

- Docker Desktop instalado y corriendo
- Python 3.x
- Librerías: `kafka-python`, `pymongo`

## Cómo ejecutar

**1. Levantar la infraestructura:**
```bash
docker compose up -d
```

**2. Instalar dependencias:**
```bash
pip install kafka-python pymongo
```

**3. Iniciar el Consumer (terminal 1):**
```bash
python consumer/consumer.py
```

**4. Iniciar el Producer (terminal 2):**
```bash
python producer/producer.py
```

## Resultado

Las transacciones generadas en tiempo real quedan persistidas en MongoDB en la base de datos `streaming_db`, colección `transacciones`.

Para verificar los datos:
```bash
docker exec -it mongodb mongosh
use streaming_db
db.transacciones.countDocuments()
db.transacciones.findOne()
```

## Autor

**Santiago Herrera Tafur**  
Ingeniero de Sistemas | Máster en Big Data — Universidad Europea de Madrid  
[LinkedIn](https://www.linkedin.com/in/santiago-herrera-tafur-463887161) · [GitHub](https://github.com/santyherrera12)
