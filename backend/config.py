import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# API Configuration
HUGGINGFACE_API_KEY = os.getenv('HUGGINGFACE_API_KEY')
ELEVENLABS_API_KEY = os.getenv('ELEVENLABS_API_KEY')
VEED_API_KEY = os.getenv('VEED_API_KEY')
N8N_WEBHOOK_URL = os.getenv('N8N_WEBHOOK_URL')

# API URLs
HUGGINGFACE_API_URL = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"
ELEVENLABS_API_URL = "https://api.elevenlabs.io/v1/text-to-speech"
VEED_API_URL = "https://api.veed.io/v1/videos"

# Check if APIs are configured
def check_api_configuration():
    """Check which APIs are properly configured"""
    configured_apis = []
    
    if HUGGINGFACE_API_KEY:
        configured_apis.append("Hugging Face")
    if ELEVENLABS_API_KEY:
        configured_apis.append("ElevenLabs")
    if VEED_API_KEY:
        configured_apis.append("Veed")
    if N8N_WEBHOOK_URL:
        configured_apis.append("n8n")
    
    return configured_apis

# Print configuration status
print("🔧 StudySpark Backend Configuration:")
print(f"✅ Hugging Face: {'Configured' if HUGGINGFACE_API_KEY else '❌ Not configured'}")
print(f"✅ ElevenLabs: {'Configured' if ELEVENLABS_API_KEY else '❌ Not configured'}")
print(f"✅ Veed: {'Configured' if VEED_API_KEY else '❌ Not configured'}")
print(f"✅ n8n: {'Configured' if N8N_WEBHOOK_URL else '❌ Not configured'}")
