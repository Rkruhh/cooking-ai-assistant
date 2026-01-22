from fastapi import APIRouter, UploadFile, File, HTTPException
from fastapi.responses import JSONResponse
from services.stt_service import STTService
from models.stt_models import TranscriptionResponse, IngredientExtractionResponse
from utils.audio_utils import validate_audio_format, validate_audio_size, get_audio_format_from_content_type

router = APIRouter()
stt_service = STTService()


@router.post("/transcribe", response_model=TranscriptionResponse)
async def transcribe_audio(
    file: UploadFile = File(...)
):
    """
    Transcribe audio file to text
    """
    try:
        # Read audio data
        audio_data = await file.read()
        
        # Validate file size (max 25MB)
        if not validate_audio_size(audio_data):
            raise HTTPException(status_code=400, detail="Audio file too large (max 25MB)")
        
        # Get audio format
        audio_format = get_audio_format_from_content_type(file.content_type or "audio/webm")
        
        # Transcribe
        result = await stt_service.transcribe_audio(audio_data, audio_format)
        
        return TranscriptionResponse(**result)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/extract-ingredients", response_model=IngredientExtractionResponse)
async def extract_ingredients_from_audio(
    file: UploadFile = File(...)
):
    """
    Transcribe audio and extract ingredients in one step
    """
    try:
        # Read audio data
        audio_data = await file.read()
        
        # Validate file size
        if not validate_audio_size(audio_data):
            raise HTTPException(status_code=400, detail="Audio file too large (max 25MB)")
        
        # Get audio format
        audio_format = get_audio_format_from_content_type(file.content_type or "audio/webm")
        
        # Transcribe and extract ingredients
        result = await stt_service.transcribe_and_extract_ingredients(audio_data, audio_format)
        
        return IngredientExtractionResponse(
            ingredients=result["ingredients"],
            confidence=result.get("confidence", 0.9)
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/extract-ingredients-from-text", response_model=IngredientExtractionResponse)
async def extract_ingredients_from_text(
    text: str
):
    """
    Extract ingredients from text
    """
    try:
        ingredients = await stt_service.extract_ingredients_from_text(text)
        
        return IngredientExtractionResponse(
            ingredients=ingredients,
            confidence=0.9
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

