from pydantic import BaseModel, Field
from typing import Optional, List


class TranscriptionRequest(BaseModel):
    audio_format: Optional[str] = Field(default="webm", description="Audio format (webm, wav, mp3, etc.)")
    language: Optional[str] = Field(default="en", description="Language code for transcription")


class TranscriptionResponse(BaseModel):
    text: str = Field(..., description="Transcribed text")
    confidence: Optional[float] = Field(None, description="Confidence score (0-1)")
    language: Optional[str] = Field(None, description="Detected language")
    duration: Optional[float] = Field(None, description="Audio duration in seconds")


class IngredientExtractionRequest(BaseModel):
    text: str = Field(..., description="Text to extract ingredients from")


class IngredientExtractionResponse(BaseModel):
    ingredients: List[str] = Field(..., description="List of extracted ingredients")
    confidence: Optional[float] = Field(None, description="Extraction confidence score")

