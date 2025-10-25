from typing import List, Tuple
from pathlib import Path
import os

from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from app.settings import settings

# Lazy singletons
_vectordb = None
_embedder = None

def reset_vector_store():
    """Reset the vector store to force reload"""
    global _vectordb
    _vectordb = None


def get_embedder():
    global _embedder
    if _embedder is None:
        _embedder = HuggingFaceEmbeddings(model_name=settings.EMBEDDING_MODEL)
    return _embedder


def _index_exists(path: str) -> bool:
    """Check if FAISS index files exist"""
    base_path = Path(path)
    faiss_file = Path(f"{base_path}.faiss")
    pkl_file = Path(f"{base_path}.pkl")
    return faiss_file.exists() and pkl_file.exists()


def load_or_create_index() -> FAISS:
    global _vectordb
    if _vectordb is not None:
        return _vectordb

    embedder = get_embedder()
    if _index_exists(settings.INDEX_PATH):
        _vectordb = FAISS.load_local(
            folder_path=str(Path(settings.INDEX_PATH).parent),
            embeddings=embedder,
            index_name=Path(settings.INDEX_PATH).name,
            allow_dangerous_deserialization=True,
        )
    else:
        # No crear índice vacío - dejar que add_documents lo haga
        raise FileNotFoundError("Índice no existe. Ejecute add_documents() primero.")
    return _vectordb


def save_index(db: FAISS):
    folder = Path(settings.INDEX_PATH).parent
    folder.mkdir(parents=True, exist_ok=True)
    db.save_local(folder_path=str(folder), index_name=Path(settings.INDEX_PATH).name)


def add_documents(texts: List[str], metadatas: List[dict] | None = None):
    global _vectordb
    embedder = get_embedder()
    
    # Si no existe el índice o está vacío, crear uno nuevo
    if not _index_exists(settings.INDEX_PATH) or _vectordb is None:
        _vectordb = FAISS.from_texts(texts=texts, embedding=embedder, metadatas=metadatas)
    else:
        # Si existe, cargar y agregar documentos
        db = load_or_create_index()
        new_db = FAISS.from_texts(texts=texts, embedding=embedder, metadatas=metadatas)
        db.merge_from(new_db)
        _vectordb = db
    
    save_index(_vectordb)


def retrieve(query: str, k: int) -> List[Tuple[str, dict]]:
    try:
        db = load_or_create_index()
        docs = db.similarity_search(query, k=k)
        return [(d.page_content, d.metadata or {}) for d in docs]
    except FileNotFoundError:
        # Si no existe el índice, retornar lista vacía
        return []


def generate_answer(question: str, contexts: List[str]) -> str:
    """
    Generate answer using different LLM providers based on configuration.
    Supports offline mode, OpenAI, and Anthropic Claude.
    """
    joined = "\n---\n".join(contexts)
    
    if settings.LLM_PROVIDER == "offline":
        return _generate_offline_answer(question, contexts, joined)
    elif settings.LLM_PROVIDER == "openai":
        return _generate_openai_answer(question, joined)
    elif settings.LLM_PROVIDER == "anthropic":
        return _generate_anthropic_answer(question, joined)
    else:
        raise ValueError(f"Unsupported LLM provider: {settings.LLM_PROVIDER}")


def _generate_offline_answer(question: str, contexts: List[str], joined: str) -> str:
    """Offline mode: simple extractive answer for demonstration."""
    return (
        "This is a concise answer drafted using retrieved context.\n\n"
        f"Question: {question}\n\n"
        f"Context used (top {len(contexts)} chunks):\n{joined}\n"
    )


def _generate_openai_answer(question: str, context: str) -> str:
    """Generate answer using OpenAI GPT models."""
    try:
        from langchain_openai import ChatOpenAI
        from langchain.schema import HumanMessage, SystemMessage
        
        if not settings.OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY not configured")
        
        llm = ChatOpenAI(
            api_key=settings.OPENAI_API_KEY,
            model=settings.OPENAI_MODEL,
            temperature=0.1
        )
        
        system_prompt = """You are a helpful assistant that answers questions based on the provided context. 
        Use only the information from the context to answer the question. If the context doesn't contain 
        enough information to answer the question, say so clearly."""
        
        prompt = f"""Context:
{context}

Question: {question}

Please provide a clear and concise answer based on the context above."""
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=prompt)
        ]
        
        response = llm(messages)
        return response.content
        
    except ImportError:
        raise ImportError("langchain-openai not installed. Run: pip install langchain-openai")
    except Exception as e:
        return f"Error generating answer with OpenAI: {str(e)}"


def _generate_anthropic_answer(question: str, context: str) -> str:
    """Generate answer using Anthropic Claude models."""
    try:
        from langchain_anthropic import ChatAnthropic
        from langchain.schema import HumanMessage, SystemMessage
        
        if not settings.ANTHROPIC_API_KEY:
            raise ValueError("ANTHROPIC_API_KEY not configured")
        
        llm = ChatAnthropic(
            api_key=settings.ANTHROPIC_API_KEY,
            model=settings.ANTHROPIC_MODEL,
            temperature=0.1
        )
        
        system_prompt = """You are a helpful assistant that answers questions based on the provided context. 
        Use only the information from the context to answer the question. If the context doesn't contain 
        enough information to answer the question, say so clearly."""
        
        prompt = f"""Context:
{context}

Question: {question}

Please provide a clear and concise answer based on the context above."""
        
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=prompt)
        ]
        
        response = llm(messages)
        return response.content
        
    except ImportError:
        raise ImportError("langchain-anthropic not installed. Run: pip install langchain-anthropic")
    except Exception as e:
        return f"Error generating answer with Anthropic: {str(e)}"