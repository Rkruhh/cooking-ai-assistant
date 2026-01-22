import os
from typing import List


# Supported audio formats
SUPPORTED_AUDIO_FORMATS = ["webm", "wav", "mp3", "ogg", "m4a", "flac"]


def validate_audio_format(format: str) -> bool:
    """
    Validate if the audio format is supported
    """
    return format.lower() in SUPPORTED_AUDIO_FORMATS


def save_audio_file(audio_data: bytes, file_path: str) -> str:
    """
    Save audio data to a file
    """
    with open(file_path, "wb") as f:
        f.write(audio_data)
    return file_path


def get_audio_format_from_content_type(content_type: str) -> str:
    """
    Extract audio format from content type header
    """
    content_type_map = {
        "audio/webm": "webm",
        "audio/wav": "wav",
        "audio/wave": "wav",
        "audio/mpeg": "mp3",
        "audio/mp3": "mp3",
        "audio/ogg": "ogg",
        "audio/m4a": "m4a",
        "audio/flac": "flac"
    }
    return content_type_map.get(content_type.lower(), "webm")


def validate_audio_size(audio_data: bytes, max_size_mb: int = 25) -> bool:
    """
    Validate audio file size
    """
    size_mb = len(audio_data) / (1024 * 1024)
    return size_mb <= max_size_mb

