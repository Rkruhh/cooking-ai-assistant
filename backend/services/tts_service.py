import os
import base64
import tempfile
from typing import Optional
from openai import OpenAI


class TTSService:
    """Text-to-Speech service for generating audio from text"""
    
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = os.getenv("TTS_MODEL", "tts-1")
        self.voice = os.getenv("TTS_VOICE", "alloy")
    
    async def generate_speech(
        self,
        text: str,
        voice: str = "alloy",
        language: str = "en",
        speed: float = 1.0,
        pitch: float = 1.0
    ) -> dict:
        """
        Generate speech audio from text
        """
        # OpenAI TTS API parameters
        valid_voices = ["alloy", "echo", "fable", "onyx", "nova", "shimmer"]
        if voice not in valid_voices:
            voice = self.voice
        
        try:
            # Generate speech
            response = self.client.audio.speech.create(
                model=self.model,
                voice=voice,
                input=text,
                speed=speed
            )
            
            # Save to temporary file
            with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp_file:
                tmp_file.write(response.content)
                tmp_file_path = tmp_file.name
            
            # Read and encode as base64
            with open(tmp_file_path, "rb") as f:
                audio_data = f.read()
                audio_base64 = base64.b64encode(audio_data).decode("utf-8")
            
            # Calculate duration (rough estimate: ~150 words per minute)
            word_count = len(text.split())
            estimated_duration = (word_count / 150) * 60 / speed
            
            # Clean up
            import os
            if os.path.exists(tmp_file_path):
                os.unlink(tmp_file_path)
            
            return {
                "audio_base64": audio_base64,
                "duration": estimated_duration,
                "format": "mp3"
            }
            
        except Exception as e:
            raise Exception(f"Error generating speech: {str(e)}")

