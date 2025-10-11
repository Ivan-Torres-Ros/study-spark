import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class Config:
    # OpenAI Configuration
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    
    # n8n Configuration
    N8N_BASE_URL = os.getenv("N8N_BASE_URL", "https://your-n8n-instance.com")
    N8N_WEBHOOK_URL = os.getenv("N8N_WEBHOOK_URL", "https://your-n8n-instance.com/webhook/studyspark")
    N8N_API_KEY = os.getenv("N8N_API_KEY")
    
    # SLNG.ai Configuration
    SLNG_API_KEY = os.getenv("SLNG_API_KEY")
    SLNG_BASE_URL = os.getenv("SLNG_BASE_URL", "https://api.slng.ai")
    
    # Veed.io Configuration
    VEED_API_KEY = os.getenv("VEED_API_KEY")
    VEED_BASE_URL = os.getenv("VEED_BASE_URL", "https://api.veed.io")
    
    # Database Configuration
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./studyspark.db")
    
    # CORS Configuration
    CORS_ORIGINS = os.getenv("CORS_ORIGINS", "http://localhost:3000,http://127.0.0.1:3000").split(",")
    
    # API Configuration
    API_V1_STR = "/api/v1"
    PROJECT_NAME = "StudyBuddy Video API"
    
    @classmethod
    def validate_config(cls):
        """Valida que las configuraciones necesarias estén presentes"""
        required_vars = [
            "OPENAI_API_KEY",
            "N8N_API_KEY", 
            "SLNG_API_KEY"
        ]
        
        missing_vars = []
        for var in required_vars:
            if not getattr(cls, var):
                missing_vars.append(var)
        
        if missing_vars:
            raise ValueError(f"Missing required environment variables: {', '.join(missing_vars)}")
        
        return True
