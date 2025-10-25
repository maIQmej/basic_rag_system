#!/usr/bin/env python3
"""
Script de prueba para verificar la integración de PDFs
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'app'))

from app.rag import add_documents, retrieve, generate_answer
from app.utils import load_text_from_path, chunk_text

def test_pdf_integration():
    """Prueba la integración de PDFs"""
    print("🚀 Iniciando prueba de integración de PDFs...")
    
    # Archivos a procesar
    pdf_files = [
        "app/data/samples/atlas-copco-power-focus-4000-manual.pdf",
        "app/data/samples/POLIZA.pdf"
    ]
    
    all_texts = []
    all_metas = []
    
    for pdf_file in pdf_files:
        if os.path.exists(pdf_file):
            print(f"📄 Procesando: {pdf_file}")
            try:
                # Cargar texto del PDF
                text = load_text_from_path(pdf_file)
                print(f"   ✅ Texto extraído: {len(text)} caracteres")
                
                # Dividir en chunks
                chunks = chunk_text(text)
                print(f"   ✅ Chunks creados: {len(chunks)}")
                
                # Agregar metadatos
                for i, chunk in enumerate(chunks):
                    all_texts.append(chunk)
                    all_metas.append({
                        "source": pdf_file,
                        "chunk": i,
                        "file_type": "pdf"
                    })
                    
            except Exception as e:
                print(f"   ❌ Error procesando {pdf_file}: {e}")
        else:
            print(f"❌ Archivo no encontrado: {pdf_file}")
    
    if all_texts:
        print(f"\n📊 Total de chunks a procesar: {len(all_texts)}")
        
        # Agregar documentos al vector store
        print("🔄 Agregando documentos al vector store...")
        add_documents(all_texts, all_metas)
        print("✅ Documentos agregados exitosamente!")
        
        # Probar consulta
        print("\n🔍 Probando consulta...")
        test_questions = [
            "¿Qué información contiene el manual de Atlas Copco?",
            "¿Cuáles son las especificaciones técnicas?",
            "¿Qué procedimientos de mantenimiento se mencionan?"
        ]
        
        for question in test_questions:
            print(f"\n❓ Pregunta: {question}")
            try:
                # Recuperar contexto relevante
                hits = retrieve(question, k=3)
                contexts = [content for content, _ in hits]
                
                if contexts:
                    # Generar respuesta
                    answer = generate_answer(question, contexts)
                    print(f"💡 Respuesta: {answer[:200]}...")
                else:
                    print("❌ No se encontró contexto relevante")
                    
            except Exception as e:
                print(f"❌ Error en consulta: {e}")
        
        print("\n🎉 ¡Prueba de integración completada!")
    else:
        print("❌ No se encontraron documentos para procesar")

if __name__ == "__main__":
    test_pdf_integration()
