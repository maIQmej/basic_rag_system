#!/usr/bin/env python3
"""
Prueba directa del vector store
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

from app.rag import load_or_create_index, retrieve

def test_vector_store():
    """Probar el vector store directamente"""
    print("🔍 Probando vector store directamente...")
    
    try:
        # Cargar el índice
        print("1️⃣ Cargando índice...")
        db = load_or_create_index()
        print(f"✅ Índice cargado: {db.index.ntotal} documentos")
        
        if db.index.ntotal > 0:
            print("\n2️⃣ Probando búsqueda...")
            hits = retrieve("Atlas Copco", k=3)
            print(f"📊 Resultados: {len(hits)}")
            
            for i, (content, metadata) in enumerate(hits):
                source = metadata.get("source", "N/A")
                chunk = metadata.get("chunk", "N/A")
                content_preview = content[:100].replace('\n', ' ')
                print(f"   📄 {i+1}. {os.path.basename(source)} (chunk {chunk}): {content_preview}...")
        else:
            print("❌ El índice está vacío")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_vector_store()
