from pydantic import BaseModel, Field
from typing import Optional


class StepAudioRequest(BaseModel):
    recipe_id: str = Field(..., description="Recipe ID")
    step_index: int = Field(..., description="Step index (0-based)")
    voice: Optional[str] = Field(default="default", description="Voice ID or name")
    language: Optional[str] = Field(default="en", description="Language code")


class StepAudioResponse(BaseModel):
    audio_url: Optional[str] = Field(None, description="URL to generated audio file")
    audio_base64: Optional[str] = Field(None, description="Base64 encoded audio data")
    step_number: int = Field(..., description="Step number (1-based)")
    instruction: str = Field(..., description="Step instruction text")
    duration: Optional[float] = Field(None, description="Audio duration in seconds")

