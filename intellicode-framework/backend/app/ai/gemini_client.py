"""
Gemini API client wrapper.
All AI generation calls go through this module.
"""
import google.generativeai as genai
from app.core.config import settings
from app.utils.logger import logger

genai.configure(api_key=settings.GEMINI_API_KEY)
_model = genai.GenerativeModel(settings.GEMINI_MODEL)


def generate(prompt: str, max_tokens: int = 4096) -> str:
    """Send a prompt to Gemini and return the text response."""
    try:
        response = _model.generate_content(
            prompt,
            generation_config=genai.types.GenerationConfig(
                max_output_tokens=max_tokens,
                temperature=0.3,
            ),
        )
        return response.text.strip()
    except Exception as e:
        logger.error(f"Gemini generation error: {e}")
        raise RuntimeError(f"AI generation failed: {e}")


def generate_structured(prompt: str, max_tokens: int = 4096) -> str:
    """Generate content expected to be a code block or structured text."""
    full_prompt = f"{prompt}\n\nRespond ONLY with the requested content. No preamble or explanation."
    return generate(full_prompt, max_tokens)
