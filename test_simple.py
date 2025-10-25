#!/usr/bin/env python3
"""
Prueba simple para ver el error exacto
"""

import requests
import json

def test_simple():
    """Prueba simple con manejo de errores"""
    try:
        print("🔍 Probando consulta simple...")
        
        payload = {
            "question": "¿Qué información contiene el manual de Atlas Copco?",
            "k": 3
        }
        
        response = requests.post(
            "http://localhost:8000/query",
            json=payload,
            headers={"Content-Type": "application/json"}
        )
        
        print(f"📊 Status Code: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print("✅ Éxito!")
            print(f"Respuesta: {result['answer'][:200]}...")
            print(f"Contexto: {len(result['context'])} chunks")
        else:
            print(f"❌ Error {response.status_code}")
            print(f"Respuesta: {response.text}")
            
    except Exception as e:
        print(f"❌ Excepción: {e}")

if __name__ == "__main__":
    test_simple()
