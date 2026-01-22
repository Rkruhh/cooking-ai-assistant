from fastapi import APIRouter, HTTPException
from services.step_service import StepService
from models.step_models import StepAudioRequest, StepAudioResponse

router = APIRouter()
step_service = StepService()


@router.post("/audio", response_model=StepAudioResponse)
async def get_step_audio(request: StepAudioRequest):
    """
    Get audio for a specific recipe step
    """
    try:
        result = await step_service.get_step_audio(
            recipe_id=request.recipe_id,
            step_index=request.step_index,
            voice=request.voice,
            language=request.language
        )
        return result
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

