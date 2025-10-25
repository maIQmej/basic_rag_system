#!/usr/bin/env python3
"""
Script para probar la API del sistema RAG
"""

import requests
import json

def test_api():
    """Probar los endpoints de la API"""
    base_url = "http://localhost:8000"
    
    print("🚀 Probando API del sistema RAG...")
    
    # 1. Probar health endpoint
    print("\n1️⃣ Probando endpoint /health...")
    try:
        response = requests.get(f"{base_url}/health")
        if response.status_code == 200:
            print("✅ Health check exitoso:", response.json())
        else:
            print("❌ Error en health check:", response.status_code)
    except Exception as e:
        print("❌ Error conectando al servidor:", e)
        return
    
    # 2. Probar endpoint de consulta
    print("\n2️⃣ Probando endpoint /query...")
    
    test_questions = [
        "¿Qué información contiene el manual de Atlas Copco?",
        "¿Cuáles son las especificaciones técnicas del equipo?",
        "¿Qué procedimientos de mantenimiento se mencionan?",
        "¿Qué información hay sobre la póliza?"
    ]
    
    for question in test_questions:
        print(f"\n❓ Pregunta: {question}")
        try:
            payload = {
                "question": question,
                "k": 3
            }
            
            response = requests.post(
                f"{base_url}/query",
                json=payload,
                headers={"Content-Type": "application/json"}
            )
            
            if response.status_code == 200:
                result = response.json()
                print("✅ Respuesta recibida:")
                print(f"   📝 Respuesta: {result['answer'][:200]}...")
                print(f"   📚 Contexto encontrado: {len(result['context'])} chunks")
            else:
                print(f"❌ Error: {response.status_code} - {response.text}")
                
        except Exception as e:
            print(f"❌ Error en consulta: {e}")
    
    print("\n🎉 Pruebas de API completadas!")

if __name__ == "__main__":
    test_api()
