from fastapi import APIRouter, HTTPException
from services.tts_service import TTSService
from models.tts_models import TTSRequest, TTSResponse

router = APIRouter()
tts_service = TTSService()


@router.post("/generate", response_model=TTSResponse)
async def generate_speech(request: TTSRequest):
    """
    Generate speech audio from text
    """
    try:
        result = await tts_service.generate_speech(
            text=request.text,
            voice=request.voice,
            language=request.language,
            speed=request.speed,
            pitch=request.pitch
        )
        return TTSResponse(**result)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

