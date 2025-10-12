#!/usr/bin/env python3
"""
Test rápido para n8n
"""

import requests
import json
import uuid
from datetime import datetime

def test_n8n_quick():
    """
    Test rápido de n8n
    """
    url = "https://cheesetorres.app.n8n.cloud/webhook/studyspark"
    
    data = {
        "text": "La inteligencia artificial está revolucionando la educación de maneras nunca antes vistas.",
        "user_id": "test_user",
        "job_id": str(uuid.uuid4()),
        "timestamp": datetime.now().isoformat()
    }
    
    print(f"🔄 Enviando datos a: {url}")
    print(f"📝 Datos: {json.dumps(data, indent=2)}")
    
    try:
        response = requests.post(url, json=data, timeout=60)
        print(f"📥 Status: {response.status_code}")
        print(f"📥 Response: {response.text}")
        
        if response.status_code == 200:
            print("✅ ¡Éxito! n8n procesó los datos")
        else:
            print(f"⚠️  Status {response.status_code}: {response.text}")
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_n8n_quick()
