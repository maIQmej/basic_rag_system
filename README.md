# Mini RAG - Sistema de Retrieval-Augmented Generation

Un sistema RAG compacto y modular que puede ejecutarse localmente y exponerse a través de una API REST. Soporta múltiples proveedores de LLM (offline, OpenAI, Anthropic).

## 🚀 Características

- **Modo Offline**: Funciona completamente local sin APIs externas
- **Integración Cloud**: Soporte para OpenAI GPT y Anthropic Claude
- **API REST**: Endpoints para ingestión y consulta de documentos
- **Vector Store**: FAISS para búsqueda semántica eficiente
- **Embeddings**: sentence-transformers para representaciones vectoriales
- **Dockerización**: Listo para deployment en contenedores

## 📁 Estructura del Proyecto

```
mini-rag/
├─ app/
│  ├─ main.py                # API FastAPI
│  ├─ rag.py                 # Pipeline RAG con soporte multi-LLM
│  ├─ models.py              # Esquemas Pydantic
│  ├─ settings.py            # Configuración centralizada
│  ├─ utils.py               # Utilidades de procesamiento
│  └─ data/
│     └─ samples/            # Documentos de ejemplo
├─ vectorstore/              # Índice FAISS persistido
├─ requirements.txt          # Dependencias Python
├─ Dockerfile               # Configuración Docker
├─ ENV_SETUP.md            # Guía de configuración
└─ README.md               # Este archivo
```

## 🛠️ Instalación y Configuración

### 1. Clonar y Configurar Entorno

```bash
# Crear entorno virtual
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt
```

### 2. Configurar Variables de Entorno

Crea un archivo `.env` basado en `ENV_SETUP.md`:

```bash
# Modo offline (por defecto)
LLM_PROVIDER=offline

# Para usar OpenAI
LLM_PROVIDER=openai
OPENAI_API_KEY=tu_api_key_aqui
OPENAI_MODEL=gpt-3.5-turbo

# Para usar Anthropic
LLM_PROVIDER=anthropic
ANTHROPIC_API_KEY=tu_api_key_aqui
ANTHROPIC_MODEL=claude-3-haiku-20240307
```

## 🚀 Uso

### Ejecutar Localmente

```bash
# Iniciar el servidor
uvicorn app.main:app --reload --port 8000

# La API estará disponible en http://localhost:8000
# Documentación interactiva en http://localhost:8000/docs
```

### Ingestar Documentos

```bash
curl -X POST http://localhost:8000/ingest \
  -H "Content-Type: application/json" \
  -d '{
    "paths": [
      "app/data/samples/sample_document.txt",
      "app/data/samples/technical_notes.txt"
    ]
  }'
```

### Hacer Consultas

```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{
    "question": "¿Cómo diagnosticar fallas de sobrecarga de torque?",
    "k": 3
  }'
```

### Ejecutar con Docker

```bash
# Construir imagen
docker build -t mini-rag:latest .

# Ejecutar contenedor
docker run --rm -p 8000:8000 \
  -v $(pwd)/app/data:/app/app/data \
  -v $(pwd)/vectorstore:/app/vectorstore \
  --env-file .env \
  mini-rag:latest
```

## 🔧 API Endpoints

### `GET /health`
Verifica el estado del servicio.

### `POST /ingest`
Ingiere documentos al vector store.

**Request:**
```json
{
  "paths": ["ruta/al/documento1.pdf", "ruta/al/documento2.txt"]
}
```

**Response:**
```json
{
  "ingested_chunks": 25
}
```

### `POST /query`
Realiza consultas RAG al sistema.

**Request:**
```json
{
  "question": "Tu pregunta aquí",
  "k": 5
}
```

**Response:**
```json
{
  "answer": "Respuesta generada por el LLM",
  "context": ["contexto1", "contexto2", "contexto3"]
}
```

## 🔄 Modos de Operación

### Modo Offline
- **Ventajas**: Sin dependencias externas, completamente local
- **Uso**: Desarrollo, pruebas, entornos sin internet
- **Respuestas**: Simples, basadas en concatenación de contexto

### Modo OpenAI
- **Ventajas**: Respuestas de alta calidad, modelos avanzados
- **Modelos**: GPT-3.5-turbo, GPT-4
- **Requisitos**: API key de OpenAI

### Modo Anthropic
- **Ventajas**: Respuestas contextuales, modelos Claude
- **Modelos**: Claude-3-Haiku, Claude-3-Sonnet
- **Requisitos**: API key de Anthropic

## 🏗️ Arquitectura Técnica

### Pipeline RAG
1. **Ingestión**: Carga y chunking de documentos
2. **Embeddings**: Generación de representaciones vectoriales
3. **Indexación**: Almacenamiento en FAISS
4. **Retrieval**: Búsqueda semántica de contexto relevante
5. **Generation**: Generación de respuesta con LLM

### Componentes Clave
- **FastAPI**: Framework web moderno y rápido
- **FAISS**: Vector store para búsqueda semántica
- **sentence-transformers**: Modelos de embeddings
- **LangChain**: Abstracción para LLMs
- **Pydantic**: Validación de datos

## 🔧 Configuración Avanzada

### Parámetros de Chunking
```bash
CHUNK_SIZE=800          # Tamaño de chunk en caracteres
CHUNK_OVERLAP=120       # Solapamiento entre chunks
MAX_CONTEXT_DOCS=5      # Número máximo de chunks en contexto
```

### Modelos de Embeddings
```bash
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
```

## 📈 Escalabilidad y Producción

### Consideraciones para Producción
- **Horizontal Scaling**: Múltiples réplicas detrás de load balancer
- **Vector Store**: Migrar a Weaviate, Pinecone, o Milvus para escalar
- **Monitoring**: Implementar OpenTelemetry para observabilidad
- **Security**: Autenticación, autorización, y validación de entrada
- **Caching**: Cache de respuestas frecuentes

### Optimizaciones
- **Async Processing**: Endpoints asíncronos para mejor rendimiento
- **Batch Processing**: Procesamiento por lotes para ingestión masiva
- **Connection Pooling**: Pool de conexiones para bases de datos
- **Compression**: Compresión de respuestas para reducir latencia

## 🤝 Contribución

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -am 'Agregar nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 🆘 Soporte

Para soporte y preguntas:
- Abre un issue en GitHub
- Revisa la documentación en `/docs`
- Consulta los ejemplos en `app/data/samples/`
