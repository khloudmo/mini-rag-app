import logging
import requests

from ..LLMInterface import LLMInterface


class OllamaProvider(LLMInterface):

    def __init__(
        self,
        host: str = "http://localhost:11434",
        default_input_max_characters: int = 1000,
        default_generation_max_output_tokens: int = 1000,
        default_generation_temperature: float = 0.1,
    ):

        self.host = host.rstrip("/")

        self.default_input_max_characters = default_input_max_characters
        self.default_generation_max_output_tokens = (
            default_generation_max_output_tokens
        )
        self.default_generation_temperature = (
            default_generation_temperature
        )

        self.generation_model_id = None
        self.embedding_model_id = None
        self.embedding_size = None

        self.logger = logging.getLogger(__name__)

    def set_generation_model(self, model_id: str):
        self.generation_model_id = model_id

    def set_embedding_model(self, model_id: str, embedding_size: int):
        self.embedding_model_id = model_id
        self.embedding_size = embedding_size

    def process_text(self, text: str):
        return text[: self.default_input_max_characters].strip()

    def generate_text(
        self,
        prompt: str,
        chat_history=None,
        max_output_tokens: int = None,
        temperature: float = None,
    ):

        if chat_history is None:
            chat_history = []

        if self.generation_model_id is None:
            self.logger.error("Generation model is not set.")
            return None

        if max_output_tokens is None:
            max_output_tokens = (
                self.default_generation_max_output_tokens
            )

        if temperature is None:
            temperature = self.default_generation_temperature

        messages = list(chat_history)

        messages.append(
            self.construct_prompt(
                prompt=prompt,
                role="user",
            )
        )

        try:

            response = requests.post(
                f"{self.host}/api/chat",
                json={
                    "model": self.generation_model_id,
                    "messages": messages,
                    "stream": False,
                    "options": {
                        "temperature": temperature,
                        "num_predict": max_output_tokens,
                    },
                },
                timeout=120,
            )

            response.raise_for_status()

            data = response.json()

            return data["message"]["content"]

        except Exception as e:
            self.logger.error(f"Ollama generation error: {e}")
            return None

    def embed_text(
        self,
        text: str,
        document_type: str = None,
    ):

        if self.embedding_model_id is None:
            self.logger.error("Embedding model is not set.")
            return None

        try:

            response = requests.post(
                f"{self.host}/api/embeddings",
                json={
                    "model": self.embedding_model_id,
                    "prompt": self.process_text(text),
                },
                timeout=120,
            )

            response.raise_for_status()

            data = response.json()
            print("Embedding generated")
            return data["embedding"]

        except Exception as e:
            self.logger.error(f"Ollama embedding error: {e}")
            return None

    def construct_prompt(
        self,
        prompt: str,
        role: str,
    ):

        return {
            "role": role,
            "content": self.process_text(prompt),
        }