# Configuración de Variables de Entorno

## Variables de Entorno Requeridas

Crea un archivo `.env` en la raíz del proyecto con las siguientes variables:

```bash
# Mini RAG Configuration

# Embedding Model
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2

# Vector Store
INDEX_PATH=./vectorstore/faiss.index

# Text Processing
CHUNK_SIZE=800
CHUNK_OVERLAP=120
MAX_CONTEXT_DOCS=5

# LLM Provider Configuration
# Options: offline, openai, anthropic
LLM_PROVIDER=offline

# OpenAI Configuration (when LLM_PROVIDER=openai)
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-3.5-turbo

# Anthropic Configuration (when LLM_PROVIDER=anthropic)
ANTHROPIC_API_KEY=your_anthropic_api_key_here
ANTHROPIC_MODEL=claude-3-haiku-20240307
```

## Modos de Operación

### 1. Modo Offline (Por defecto)
```bash
LLM_PROVIDER=offline
```
- No requiere API keys
- Genera respuestas simples basadas en el contexto
- Ideal para desarrollo y pruebas

### 2. Modo OpenAI
```bash
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-your-key-here
OPENAI_MODEL=gpt-3.5-turbo  # o gpt-4
```

### 3. Modo Anthropic
```bash
LLM_PROVIDER=anthropic
ANTHROPIC_API_KEY=your-anthropic-key-here
ANTHROPIC_MODEL=claude-3-haiku-20240307  # o claude-3-sonnet-20240229
```

## Instalación de Dependencias

Para usar los proveedores cloud, instala las dependencias adicionales:

```bash
pip install langchain-openai langchain-anthropic
```
