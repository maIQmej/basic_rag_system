#!/usr/bin/env python3
"""
Script para diagnosticar problemas de búsqueda
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

from app.rag import retrieve, load_or_create_index
from app.utils import load_text_from_path, chunk_text

def debug_search():
    """Diagnosticar problemas de búsqueda"""
    print("🔍 Diagnosticando problemas de búsqueda...")
    
    try:
        # Verificar el índice
        print("\n1️⃣ Verificando vector store...")
        try:
            db = load_or_create_index()
            print(f"✅ Vector store cargado: {db.index.ntotal} documentos")
        except FileNotFoundError:
            print("❌ Índice no existe o está corrupto")
            return
        
        if db.index.ntotal == 0:
            print("❌ PROBLEMA: El vector store está vacío!")
            print("💡 Solución: Ejecutar test_integration.py primero")
            return
        
        # Probar búsquedas con diferentes términos
        test_queries = [
            "Atlas Copco",
            "manual",
            "especificaciones",
            "mantenimiento",
            "equipo",
            "sistema"
        ]
        
        print("\n2️⃣ Probando búsquedas...")
        for query in test_queries:
            print(f"\n🔍 Buscando: '{query}'")
            hits = retrieve(query, k=3)
            print(f"   📊 Resultados: {len(hits)}")
            
            if hits:
                for i, (content, metadata) in enumerate(hits):
                    source = metadata.get("source", "N/A")
                    chunk = metadata.get("chunk", "N/A")
                    content_preview = content[:100].replace('\n', ' ')
                    print(f"   📄 {i+1}. {os.path.basename(source)} (chunk {chunk}): {content_preview}...")
            else:
                print("   ❌ Sin resultados")
        
        # Verificar si hay contenido en los archivos
        print("\n3️⃣ Verificando archivos fuente...")
        sample_files = [
            "app/data/samples/atlas-copco-power-focus-4000-manual.pdf",
            "app/data/samples/POLIZA.pdf"
        ]
        
        for file_path in sample_files:
            if os.path.exists(file_path):
                try:
                    text = load_text_from_path(file_path)
                    chunks = chunk_text(text)
                    print(f"✅ {os.path.basename(file_path)}: {len(text)} chars, {len(chunks)} chunks")
                    
                    # Mostrar muestra del primer chunk
                    if chunks and chunks[0].strip():
                        preview = chunks[0][:200].replace('\n', ' ')
                        print(f"   📝 Primer chunk: {preview}...")
                    else:
                        print("   ⚠️ Primer chunk vacío")
                        
                except Exception as e:
                    print(f"❌ Error leyendo {file_path}: {e}")
            else:
                print(f"❌ Archivo no encontrado: {file_path}")
        
    except Exception as e:
        print(f"❌ Error en diagnóstico: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    debug_search()
