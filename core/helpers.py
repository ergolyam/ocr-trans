import asyncio, itertools

import pydantic_ai.models.openai
import pydantic_ai.providers.openai
import pydantic_ai.models.gemini
import pydantic_ai.models.google
import pydantic_ai.providers.google
import pydantic_ai.models.openrouter
import pydantic_ai.providers.openrouter
import pydantic_ai.models.groq
import pydantic_ai.providers.groq
import pydantic_ai.models.cerebras
import pydantic_ai.providers.cerebras


class Common():
    model: pydantic_ai.models.Model
    agent: pydantic_ai.Agent
    openai_model = pydantic_ai.models.openai.OpenAIChatModel
    openai_provider = pydantic_ai.providers.openai.OpenAIProvider
    gemini_model = pydantic_ai.models.google.GoogleModel
    gemini_model_settings = pydantic_ai.models.gemini.GeminiModelSettings
    gemini_model_safety_settings = pydantic_ai.models.gemini.GeminiSafetySettings
    gemini_provider = pydantic_ai.providers.google.GoogleProvider
    openrouter_model = pydantic_ai.models.openrouter.OpenRouterModel
    openrouter_provider = pydantic_ai.providers.openrouter.OpenRouterProvider
    groq_model = pydantic_ai.models.groq.GroqModel
    groq_provider = pydantic_ai.providers.groq.GroqProvider
    cerebras_model = pydantic_ai.models.cerebras.CerebrasModel
    cerebras_provider = pydantic_ai.providers.cerebras.CerebrasProvider


class KeyRotator:
    def __init__(self, keys: list[str]):
        self._it = itertools.cycle(keys)
        self._lock = asyncio.Lock()

    async def next_key(self) -> str:
        async with self._lock:
            return next(self._it)
