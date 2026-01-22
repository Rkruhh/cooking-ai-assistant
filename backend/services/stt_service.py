import os
import tempfile
from typing import List
from services.llm_service import LLMService
from utils.audio_utils import validate_audio_format


class STTService:
    """Speech-to-Text service for transcribing audio and extracting ingredients"""
    
    def __init__(self):
        self.llm_service = LLMService()
    
    async def transcribe_audio(self, audio_data: bytes, audio_format: str = "webm") -> dict:
        """
        Transcribe audio to text
        """
        # Validate audio format
        if not validate_audio_format(audio_format):
            raise ValueError(f"Unsupported audio format: {audio_format}")
        
        # Save audio to temporary file
        with tempfile.NamedTemporaryFile(delete=False, suffix=f".{audio_format}") as tmp_file:
            tmp_file.write(audio_data)
            tmp_file_path = tmp_file.name
        
        try:
            # Transcribe using LLM service (Whisper)
            text = await self.llm_service.transcribe_audio(tmp_file_path)
            
            return {
                "text": text,
                "confidence": 0.95,  # Placeholder - Whisper doesn't return confidence
                "language": "en",
                "duration": None  # Could be calculated from audio file
            }
        finally:
            # Clean up temporary file
            import os
            if os.path.exists(tmp_file_path):
                os.unlink(tmp_file_path)
    
    async def extract_ingredients_from_text(self, text: str) -> List[str]:
        """
        Extract ingredients from transcribed text
        """
        ingredients = await self.llm_service.extract_ingredients(text)
        return ingredients
    
    async def transcribe_and_extract_ingredients(self, audio_data: bytes, audio_format: str = "webm") -> dict:
        """
        Transcribe audio and extract ingredients in one step
        """
        # First transcribe
        transcription_result = await self.transcribe_audio(audio_data, audio_format)
        
        # Then extract ingredients
        ingredients = await self.extract_ingredients_from_text(transcription_result["text"])
        
        return {
            "text": transcription_result["text"],
            "ingredients": ingredients,
            "confidence": transcription_result.get("confidence", 0.9)
        }

