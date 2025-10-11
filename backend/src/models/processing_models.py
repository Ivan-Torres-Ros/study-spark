from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from enum import Enum

class ProcessingStatus(str, Enum):
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"

class JobType(str, Enum):
    PDF_TO_VIDEO = "pdf_to_video"
    TEXT_TO_VIDEO = "text_to_video"
    AUDIO_TO_VIDEO = "audio_to_video"

class ProcessingJob(BaseModel):
    job_id: str
    status: ProcessingStatus
    job_type: JobType
    input_data: Dict[str, Any]
    output_data: Optional[Dict[str, Any]] = None
    error_message: Optional[str] = None
    created_at: str
    updated_at: str

class N8NWebhookRequest(BaseModel):
    content: str
    content_type: str  # "pdf", "text", "audio"
    user_id: Optional[str] = None
    job_id: str

class N8NWebhookResponse(BaseModel):
    success: bool
    job_id: str
    message: str
    next_steps: Optional[List[str]] = None

class SLNGRequest(BaseModel):
    text: str
    voice_type: str = "default"
    language: str = "es"
    speed: float = 1.0

class SLNGResponse(BaseModel):
    audio_url: str
    duration: float
    text_summary: str
    key_points: List[str]

class VeedRequest(BaseModel):
    title: str
    description: str
    script: str
    voice: str = "default"
    language: str = "es"
    duration: float = 30.0
    quality: str = "high"
    format: str = "mp4"

class VeedResponse(BaseModel):
    video_id: str
    video_url: str
    thumbnail_url: Optional[str] = None
    duration: float
    status: str

class ProcessCompleteRequest(BaseModel):
    content: str
    content_type: str  # "pdf", "text"
    user_id: Optional[str] = None

class CompleteProcessingResponse(BaseModel):
    job_id: str
    status: ProcessingStatus
    summary: Dict[str, Any]
    audio: Optional[Dict[str, Any]] = None
    video: Optional[Dict[str, Any]] = None
    error: Optional[str] = None
