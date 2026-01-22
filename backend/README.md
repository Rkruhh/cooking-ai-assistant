# AI Cooking Assistant Backend

FastAPI backend for the AI Cooking Assistant application.

## Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure environment variables:**
   ```bash
   cp .env.example .env
   ```
   Then edit `.env` and add your OpenAI API key.

3. **Run the server:**
   ```bash
   python main.py
   ```
   Or using uvicorn directly:
   ```bash
   uvicorn main:app --reload
   ```

The API will be available at `http://localhost:8000`

## API Documentation

Once the server is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## API Endpoints

### Speech-to-Text (STT)
- `POST /api/stt/transcribe` - Transcribe audio to text
- `POST /api/stt/extract-ingredients` - Transcribe audio and extract ingredients
- `POST /api/stt/extract-ingredients-from-text` - Extract ingredients from text

### Recipe
- `POST /api/recipe/generate` - Generate a recipe from ingredients
- `GET /api/recipe/{recipe_id}` - Get a recipe by ID
- `POST /api/recipe/search` - Search recipes

### Text-to-Speech (TTS)
- `POST /api/tts/generate` - Generate speech audio from text

### Steps
- `POST /api/steps/audio` - Get audio for a specific recipe step

## Project Structure

```
backend/
  main.py                 # FastAPI application entry point
  routers/                # API route handlers
    stt.py               # Speech-to-text routes
    recipe.py            # Recipe routes
    tts.py               # Text-to-speech routes
    steps.py             # Step-related routes
  services/              # Business logic services
    stt_service.py       # Speech-to-text service
    recipe_service.py    # Recipe generation service
    tts_service.py       # Text-to-speech service
    step_service.py      # Step management service
    llm_service.py       # LLM integration service
  models/                # Pydantic models
    recipe_models.py     # Recipe data models
    stt_models.py        # STT data models
    tts_models.py        # TTS data models
    step_models.py       # Step data models
  utils/                 # Utility functions
    audio_utils.py       # Audio processing utilities
  .env                   # Environment variables (create from .env.example)
  requirements.txt       # Python dependencies
```

## Environment Variables

- `OPENAI_API_KEY` - Your OpenAI API key (required)
- `LLM_MODEL` - LLM model to use (default: gpt-4o-mini)
- `TTS_MODEL` - TTS model to use (default: tts-1)
- `HOST` - Server host (default: 0.0.0.0)
- `PORT` - Server port (default: 8000)
- `CORS_ORIGINS` - Allowed CORS origins (comma-separated)

