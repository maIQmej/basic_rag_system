# 📚 Guía de Uso - Sistema RAG

## 🎯 **Estado Actual del Sistema**

✅ **PDFs Integrados:**
- `atlas-copco-power-focus-4000-manual.pdf` (727 chunks)
- `POLIZA.pdf` (5 chunks)
- **Total:** 732 chunks procesados y indexados

✅ **Servidor API:** Funcionando en `http://localhost:8000`

✅ **Endpoints Disponibles:**
- `GET /health` - Estado del sistema
- `POST /query` - Consultas RAG
- `POST /ingest` - Cargar nuevos documentos

---

## 🚀 **Cómo Usar el Sistema**

### **1. Iniciar el Servidor**

```bash
# En la terminal, desde el directorio del proyecto:
uvicorn app.main:app --reload --port 8000
```

**Resultado esperado:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Application startup complete.
```

### **2. Verificar que el Servidor Está Funcionando**

```bash
# En PowerShell:
Invoke-WebRequest -Uri "http://localhost:8000/health" -Method GET

# En navegador:
http://localhost:8000/health
```

**Respuesta esperada:**
```json
{"status":"ok"}
```

### **3. Hacer Consultas**

#### **Usando Python (Recomendado):**
```python
import requests

# Consulta simple
response = requests.post(
    "http://localhost:8000/query",
    json={
        "question": "¿Qué información contiene el manual de Atlas Copco?",
        "k": 3
    }
)

result = response.json()
print(f"Respuesta: {result['answer']}")
print(f"Contexto: {len(result['context'])} chunks")
```

#### **Usando PowerShell:**
```powershell
$body = @{
    question = "¿Cuáles son las especificaciones técnicas?"
    k = 3
} | ConvertTo-Json

Invoke-WebRequest -Uri "http://localhost:8000/query" -Method POST -Body $body -ContentType "application/json"
```

#### **Usando cURL:**
```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{
    "question": "¿Qué procedimientos de mantenimiento se mencionan?",
    "k": 3
  }'
```

### **4. Cargar Nuevos Documentos**

```python
import requests

# Cargar nuevos PDFs
response = requests.post(
    "http://localhost:8000/ingest",
    json={
        "paths": [
            "app/data/samples/nuevo_documento.pdf",
            "app/data/samples/otro_archivo.txt"
        ]
    }
)

result = response.json()
print(f"Chunks procesados: {result['ingested_chunks']}")
```

---

## 🔍 **Ejemplos de Consultas**

### **Sobre el Manual de Atlas Copco:**
- "¿Qué información contiene el manual de Atlas Copco?"
- "¿Cuáles son las especificaciones técnicas del equipo?"
- "¿Qué procedimientos de mantenimiento se mencionan?"
- "¿Cómo se configura el sistema?"
- "¿Qué códigos de error están documentados?"

### **Sobre la Póliza:**
- "¿Qué información hay sobre la póliza?"
- "¿Cuáles son los términos y condiciones?"
- "¿Qué cobertura se incluye?"

### **Consultas Generales:**
- "¿Qué documentos están disponibles?"
- "Busca información sobre mantenimiento"
- "¿Hay procedimientos de seguridad?"

---

## ⚙️ **Configuración Avanzada**

### **Cambiar Modo de LLM**

#### **Modo Offline (Actual):**
```bash
# En archivo .env o variables de entorno:
LLM_PROVIDER=offline
```

#### **Modo OpenAI:**
```bash
LLM_PROVIDER=openai
OPENAI_API_KEY=tu_api_key_aqui
OPENAI_MODEL=gpt-3.5-turbo
```

#### **Modo Anthropic:**
```bash
LLM_PROVIDER=anthropic
ANTHROPIC_API_KEY=tu_api_key_aqui
ANTHROPIC_MODEL=claude-3-haiku-20240307
```

### **Ajustar Parámetros de Búsqueda:**
```bash
CHUNK_SIZE=800          # Tamaño de chunks
CHUNK_OVERLAP=120       # Solapamiento entre chunks
MAX_CONTEXT_DOCS=5      # Máximo chunks en respuesta
```

---

## 🐳 **Usar con Docker**

### **Construir Imagen:**
```bash
docker build -t mini-rag:latest .
```

### **Ejecutar Contenedor:**
```bash
docker run --rm -p 8000:8000 \
  -v $(pwd)/app/data:/app/app/data \
  -v $(pwd)/vectorstore:/app/vectorstore \
  mini-rag:latest
```

---

## 📊 **Monitoreo y Logs**

### **Ver Logs del Servidor:**
El servidor muestra logs en tiempo real cuando está ejecutándose:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     127.0.0.1:54321 - "GET /health HTTP/1.1" 200
INFO:     127.0.0.1:54321 - "POST /query HTTP/1.1" 200
```

### **Verificar Estado del Vector Store:**
```python
import os
from pathlib import Path

# Verificar si existe el índice
index_path = Path("vectorstore/faiss.index")
if index_path.exists():
    print("✅ Vector store existe")
    print(f"Tamaño: {index_path.stat().st_size} bytes")
else:
    print("❌ Vector store no encontrado")
```

---

## 🔧 **Solución de Problemas**

### **Error: "No context found"**
- **Causa:** No hay documentos cargados
- **Solución:** Ejecutar el script de integración primero

### **Error: "Connection refused"**
- **Causa:** Servidor no está ejecutándose
- **Solución:** Iniciar el servidor con `uvicorn app.main:app --reload --port 8000`

### **Error: "Module not found"**
- **Causa:** Dependencias no instaladas
- **Solución:** `pip install -r requirements.txt`

### **Error: "IndentationError"**
- **Causa:** OneDrive sincronizando archivos
- **Solución:** Esperar a que termine la sincronización

---

## 📈 **Próximos Pasos**

1. **Probar con OpenAI/Anthropic** para respuestas más inteligentes
2. **Agregar más documentos** al sistema
3. **Implementar interfaz web** para consultas más fáciles
4. **Agregar autenticación** para uso en producción
5. **Implementar cache** para respuestas frecuentes

---

## 🆘 **Soporte**

- **Documentación completa:** `README.md`
- **Configuración:** `ENV_SETUP.md`
- **Scripts de prueba:** `test_integration.py`, `test_api.py`
- **Logs del servidor:** Revisar terminal donde está ejecutándose
