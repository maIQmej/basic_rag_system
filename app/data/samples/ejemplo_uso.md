# Guía de Uso - Carga de Archivos PDF

## 📂 Ubicación de Archivos
Coloca tus archivos PDF en: `app/data/samples/`

## 📋 Ejemplos de Uso

### 1. Cargar un solo PDF
```bash
curl -X POST http://localhost:8000/ingest \
  -H "Content-Type: application/json" \
  -d '{"paths": ["app/data/samples/manual_tecnico.pdf"]}'
```

### 2. Cargar múltiples archivos
```bash
curl -X POST http://localhost:8000/ingest \
  -H "Content-Type: application/json" \
  -d '{
    "paths": [
      "app/data/samples/manual_tecnico.pdf",
      "app/data/samples/procedimientos.pdf",
      "app/data/samples/guia_mantenimiento.pdf"
    ]
  }'
```

### 3. Cargar PDFs con archivos de texto
```bash
curl -X POST http://localhost:8000/ingest \
  -H "Content-Type: application/json" \
  -d '{
    "paths": [
      "app/data/samples/manual_tecnico.pdf",
      "app/data/samples/notas_tecnicas.txt"
    ]
  }'
```

## 🔍 Consultar Después de Cargar

```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -d '{
    "question": "¿Qué información contiene el manual técnico?",
    "k": 3
  }'
```

## ⚠️ Notas Importantes

1. **Rutas relativas**: Usa rutas relativas desde la raíz del proyecto
2. **Formato**: El sistema soporta PDF y archivos de texto (.txt)
3. **Tamaño**: Archivos PDF grandes se dividirán en chunks automáticamente
4. **Persistencia**: Los documentos se almacenan en el vector store local
