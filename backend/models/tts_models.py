from pydantic import BaseModel, Field
from typing import Optional


class TTSRequest(BaseModel):
    text: str = Field(..., description="Text to convert to speech")
    voice: Optional[str] = Field(default="default", description="Voice ID or name")
    language: Optional[str] = Field(default="en", description="Language code")
    speed: Optional[float] = Field(default=1.0, description="Speech speed (0.5-2.0)")
    pitch: Optional[float] = Field(default=1.0, description="Speech pitch (0.5-2.0)")


class TTSResponse(BaseModel):
    audio_url: Optional[str] = Field(None, description="URL to generated audio file")
    audio_base64: Optional[str] = Field(None, description="Base64 encoded audio data")
    duration: Optional[float] = Field(None, description="Audio duration in seconds")
    format: Optional[str] = Field(default="mp3", description="Audio format")

