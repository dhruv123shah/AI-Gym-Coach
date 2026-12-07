import os
import logging

from groq import NotFoundError

from services.config.workout_config import PROMPT

logger = logging.getLogger(__name__)

# Groq shut down llama-3.3-70b-versatile in August 2026. Override with GROQ_MODEL.
DEFAULT_MODELS = [os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"), "openai/gpt-oss-20b"]


class LLMCoach:
    def __init__(self, groq_client):
        self.client = groq_client
        self.history = []
        self.system_prompt = PROMPT
        self.models = list(dict.fromkeys(DEFAULT_MODELS))

    def _complete(self, messages):
        last_exc = None
        for model in self.models:
            kwargs = dict(model=model, messages=messages, temperature=0.4, max_tokens=1024)
            if model.startswith("openai/gpt-oss"):
                kwargs["reasoning_effort"] = "low"
            try:
                response = self.client.chat.completions.create(**kwargs)
            except NotFoundError as exc:
                logger.warning("Groq model %s unavailable: %s", model, exc)
                last_exc = exc
                continue
            self.models = [model]  # remember the model that works
            return (response.choices[0].message.content or "").strip()
        raise last_exc or RuntimeError("No Groq model available")

    def give_feedback(self, event, issue, details=None):
        prompt = f"Event: {event}"

        if issue:
            prompt += f" Form Issue: {issue}"

        if details:
            prompt += f" Progress: {details}"

        messages = [
            {"role": "system", "content": self.system_prompt},
            *self.history[-10:],
            {"role": "user", "content": prompt}
        ]

        text = self._complete(messages)
        self.history.append({"role": "assistant", "content": text})

        return text
