import base64
import io
from typing import Optional
import edge_tts


VOICE_MAP = {
    "alloy": "en-US-AriaNeural",
    "echo": "en-US-GuyNeural",
    "fable": "en-GB-SoniaNeural",
    "onyx": "en-US-AndrewNeural",
    "nova": "en-US-JennyNeural",
    "shimmer": "en-US-MichelleNeural",
    "default": "en-US-AriaNeural",
}


class TTSService:
    """Text-to-Speech service using edge-tts (free, no API key required)"""

    def _resolve_voice(self, voice: str) -> str:
        if voice in VOICE_MAP:
            return VOICE_MAP[voice]
        if voice.endswith("Neural"):
            return voice
        return VOICE_MAP["default"]

    def _speed_to_rate(self, speed: float) -> str:
        """Convert speed float (0.5-2.0) to edge-tts rate string like '+25%'"""
        pct = int((speed - 1.0) * 100)
        return f"{pct:+d}%"

    def _pitch_to_hz(self, pitch: float) -> str:
        """Convert pitch float (0.5-2.0) to edge-tts pitch string like '+10Hz'"""
        hz = int((pitch - 1.0) * 50)
        return f"{hz:+d}Hz"

    async def generate_speech(
        self,
        text: str,
        voice: str = "alloy",
        language: str = "en",
        speed: float = 1.0,
        pitch: float = 1.0,
    ) -> dict:
        """Generate speech audio from text using edge-tts"""
        resolved_voice = self._resolve_voice(voice)
        rate = self._speed_to_rate(speed)
        pitch_str = self._pitch_to_hz(pitch)

        try:
            communicate = edge_tts.Communicate(
                text, voice=resolved_voice, rate=rate, pitch=pitch_str
            )

            audio_bytes = b""
            async for chunk in communicate.stream():
                if chunk["type"] == "audio":
                    audio_bytes += chunk["data"]

            audio_base64 = base64.b64encode(audio_bytes).decode("utf-8")

            word_count = len(text.split())
            estimated_duration = (word_count / 150) * 60 / speed

            return {
                "audio_base64": audio_base64,
                "duration": estimated_duration,
                "format": "mp3",
            }

        except Exception as e:
            raise Exception(f"Error generating speech: {str(e)}")
