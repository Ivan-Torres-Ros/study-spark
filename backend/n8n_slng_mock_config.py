#!/usr/bin/env python3
"""
Configuración de n8n con SLNG.ai en modo mock
"""
import json
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def create_n8n_mock_workflow():
    """Crea workflow de n8n con SLNG.ai en modo mock"""
    
    print("CONFIGURACIÓN DE n8n CON SLNG.ai MOCK")
    print("=" * 50)
    
    # Verificar configuración
    webhook_url = os.getenv("N8N_WEBHOOK_URL")
    slng_api_key = os.getenv("SLNG_API_KEY")
    
    print(f"Webhook URL: {webhook_url}")
    print(f"SLNG API Key: {'Configurado' if slng_api_key else 'No configurado'}")
    
    if not webhook_url:
        print("ERROR: N8N_WEBHOOK_URL no configurado")
        return
    
    # Configuración del workflow con mock
    workflow_config = {
        "name": "StudySpark SLNG Mock Workflow",
        "nodes": [
            {
                "name": "Webhook",
                "type": "n8n-nodes-base.webhook",
                "parameters": {
                    "httpMethod": "POST",
                    "path": "studyspark",
                    "responseMode": "responseNode",
                    "options": {}
                },
                "position": [240, 300],
                "typeVersion": 1
            },
            {
                "name": "SLNG TTS Mock",
                "type": "n8n-nodes-base.function",
                "parameters": {
                    "functionCode": "// Mock SLNG TTS\nconst content = $input.first().json.content;\nconst mockAudioUrl = `https://mock-audio-url.com/audio_${Date.now()}.mp3`;\nconst mockDuration = content.length * 0.1; // Duración basada en longitud del texto\n\nreturn {\n  audio_url: mockAudioUrl,\n  duration: mockDuration,\n  text: content,\n  voice: 'orpheus',\n  language: 'es'\n};"
                },
                "position": [460, 300],
                "typeVersion": 1
            },
            {
                "name": "SLNG DTI Mock",
                "type": "n8n-nodes-base.function",
                "parameters": {
                    "functionCode": "// Mock SLNG DTI (Text Intelligence)\nconst content = $input.first().json.content;\nconst words = content.split(' ');\nconst keyPoints = [\n  `Punto clave 1: ${words[0]} ${words[1] || ''}`,\n  `Punto clave 2: ${words[2] || ''} ${words[3] || ''}`,\n  `Punto clave 3: ${words[4] || ''} ${words[5] || ''}`\n];\n\nconst sentiment = Math.random() > 0.5 ? 'positive' : 'neutral';\nconst analysis = `Análisis del texto: ${content.substring(0, 50)}...`;\n\nreturn {\n  analysis: analysis,\n  key_points: keyPoints,\n  sentiment: sentiment,\n  topics: ['educación', 'tecnología', 'aprendizaje'],\n  confidence: 0.85\n};"
                },
                "position": [680, 300],
                "typeVersion": 1
            },
            {
                "name": "Respond to Webhook",
                "type": "n8n-nodes-base.respondToWebhook",
                "parameters": {
                    "respondWith": "json",
                    "responseBody": {
                        "job_id": "{{ $('Webhook').json.job_id }}",
                        "status": "completed",
                        "summary": {
                            "text": "{{ $('Webhook').json.content }}",
                            "analysis": "{{ $('SLNG DTI Mock').json.analysis }}",
                            "key_points": "{{ $('SLNG DTI Mock').json.key_points }}",
                            "sentiment": "{{ $('SLNG DTI Mock').json.sentiment }}"
                        },
                        "audio": {
                            "url": "{{ $('SLNG TTS Mock').json.audio_url }}",
                            "duration": "{{ $('SLNG TTS Mock').json.duration }}"
                        }
                    }
                },
                "position": [900, 300],
                "typeVersion": 1
            }
        ],
        "connections": {
            "Webhook": {
                "main": [
                    [
                        {
                            "node": "SLNG TTS Mock",
                            "type": "main",
                            "index": 0
                        }
                    ]
                ]
            },
            "SLNG TTS Mock": {
                "main": [
                    [
                        {
                            "node": "SLNG DTI Mock",
                            "type": "main",
                            "index": 0
                        }
                    ]
                ]
            },
            "SLNG DTI Mock": {
                "main": [
                    [
                        {
                            "node": "Respond to Webhook",
                            "type": "main",
                            "index": 0
                        }
                    ]
                ]
            }
        },
        "settings": {
            "executionOrder": "v1"
        }
    }
    
    return workflow_config

def create_n8n_instructions():
    """Crea instrucciones paso a paso para n8n"""
    
    print(f"\n--- INSTRUCCIONES PARA CONFIGURAR n8n ---")
    print("=" * 60)
    
    instructions = [
        "1. Ve a tu n8n: https://cheesetorres.app.n8n.cloud",
        "2. Crea un nuevo workflow o edita el existente",
        "3. Añade los siguientes nodos:",
        "   - Webhook (n8n-nodes-base.webhook)",
        "   - SLNG TTS Mock (n8n-nodes-base.function)",
        "   - SLNG DTI Mock (n8n-nodes-base.function)",
        "   - Respond to Webhook (n8n-nodes-base.respondToWebhook)",
        "4. Conecta los nodos en este orden:",
        "   Webhook → SLNG TTS Mock → SLNG DTI Mock → Respond to Webhook",
        "5. Configura cada nodo según las especificaciones",
        "6. Guarda el workflow",
        "7. Ejecuta el workflow (Execute Workflow)",
        "8. Prueba el webhook"
    ]
    
    for instruction in instructions:
        print(instruction)
    
    return instructions

def create_slng_mock_functions():
    """Crea las funciones mock para SLNG.ai"""
    
    print(f"\n--- FUNCIONES MOCK PARA SLNG.ai ---")
    print("=" * 50)
    
    # Función mock para TTS
    tts_function = """
// Mock SLNG TTS
const content = $input.first().json.content;
const mockAudioUrl = `https://mock-audio-url.com/audio_${Date.now()}.mp3`;
const mockDuration = content.length * 0.1; // Duración basada en longitud del texto

return {
  audio_url: mockAudioUrl,
  duration: mockDuration,
  text: content,
  voice: 'orpheus',
  language: 'es'
};
"""
    
    # Función mock para DTI
    dti_function = """
// Mock SLNG DTI (Text Intelligence)
const content = $input.first().json.content;
const words = content.split(' ');
const keyPoints = [
  `Punto clave 1: ${words[0]} ${words[1] || ''}`,
  `Punto clave 2: ${words[2] || ''} ${words[3] || ''}`,
  `Punto clave 3: ${words[4] || ''} ${words[5] || ''}`
];

const sentiment = Math.random() > 0.5 ? 'positive' : 'neutral';
const analysis = `Análisis del texto: ${content.substring(0, 50)}...`;

return {
  analysis: analysis,
  key_points: keyPoints,
  sentiment: sentiment,
  topics: ['educación', 'tecnología', 'aprendizaje'],
  confidence: 0.85
};
"""
    
    print("FUNCIÓN MOCK PARA TTS:")
    print(tts_function)
    
    print("\nFUNCIÓN MOCK PARA DTI:")
    print(dti_function)
    
    return tts_function, dti_function

def main():
    """Función principal"""
    print("CONFIGURACIÓN DE n8n CON SLNG.ai MOCK")
    print("=" * 60)
    
    # Crear configuración del workflow
    workflow_config = create_n8n_mock_workflow()
    
    # Crear instrucciones
    instructions = create_n8n_instructions()
    
    # Crear funciones mock
    tts_function, dti_function = create_slng_mock_functions()
    
    # Guardar configuración
    with open("n8n_slng_mock_workflow.json", "w", encoding="utf-8") as f:
        json.dump(workflow_config, f, indent=2, ensure_ascii=False)
    
    print(f"\n--- ARCHIVOS GENERADOS ---")
    print("OK n8n_slng_mock_workflow.json - Configuración completa del workflow")
    
    print(f"\n--- PRÓXIMOS PASOS ---")
    print("1. Configura los nodos en n8n según las instrucciones")
    print("2. Usa las funciones mock para TTS y DTI")
    print("3. Ejecuta el workflow")
    print("4. Prueba la integración completa")
    print("5. Cuando SLNG.ai esté disponible, reemplaza las funciones mock")

if __name__ == "__main__":
    main()

