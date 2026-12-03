"""
Gemini API Client for DaVinci Assistant.
Wraps the google-genai SDK (google.genai).
"""
import os
from typing import Optional, List

try:
    from google import genai
    from google.genai import types
    HAS_GEMINI = True
except ImportError:
    HAS_GEMINI = False


class GeminiClient:
    """
    Client for interacting with Google's Gemini API.
    """

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.environ.get("GEMINI_API_KEY")
        self._client = None
        self._is_configured = False
        self._available_models: List[str] = []
        self._current_model_name: str = ""

        if self.api_key:
            self.configure(self.api_key)

    def configure(self, api_key: str):
        """Configure the client with an API key"""

        if not HAS_GEMINI:

            self._is_configured = False
            return

        self.api_key = api_key
        try:
            self._client = genai.Client(api_key=self.api_key)

            # Dynamic Model Discovery. Bound the discovery request so it can
            # never block the caller (this runs on the UI thread) for long.
            try:
                discovery_client = genai.Client(
                    api_key=self.api_key,
                    http_options=types.HttpOptions(timeout=10000),
                )
            except Exception:
                discovery_client = self._client
            self._available_models = []
            try:
                for m in discovery_client.models.list():
                    actions = getattr(m, "supported_actions", None) or []
                    if 'generateContent' in actions:
                        self._available_models.append(m.name)

            except Exception as list_err:
                pass
            # Selection Strategy - Prioritize latest Gemini models
            preferred_order = [
                'models/gemini-3.0-flash-exp',
                'models/gemini-3.0-flash',
                'models/gemini-2.5-flash',
                'models/gemini-2.5-flash-exp',
                'models/gemini-2.5-pro',
                'models/gemini-2.5-pro-exp',
                'models/gemini-2.0-flash',
                'models/gemini-2.0-flash-exp',
                'models/gemini-1.5-pro',
                'models/gemini-1.5-flash',
                'models/gemini-pro'
            ]

            selected_model_name = None
            for pref in preferred_order:
                if pref in self._available_models:
                    selected_model_name = pref
                    break

            # Fallback if discovery failed or no match
            if not selected_model_name:
                if self._available_models:
                     selected_model_name = self._available_models[0]
                else:
                     selected_model_name = 'models/gemini-2.5-flash' # Updated fallback model


            self._current_model_name = selected_model_name
            self._is_configured = True

        except Exception as e:

            self._is_configured = False

    def get_available_models(self) -> List[str]:
        """Return list of available model names"""
        return self._available_models

    def get_current_model(self) -> str:
        """Return the current model name"""
        return self._current_model_name

    def set_model(self, model_name: str) -> bool:
        """Switch to a specific model. Returns True on success."""
        if not HAS_GEMINI or not self._is_configured:
            return False

        # Allow partial matching (e.g., 'gemini-1.5-pro' matches 'models/gemini-1.5-pro')
        target = None
        for m in self._available_models:
            if model_name in m or m.endswith(model_name):
                target = m
                break

        if target:
            try:
                self._current_model_name = target

                return True
            except Exception as e:

                return False
        return False

    def _client_with_timeout(self, timeout: Optional[int]):
        """Return a client bound to the given request timeout (seconds)."""
        if not timeout:
            return self._client
        try:
            return genai.Client(
                api_key=self.api_key,
                http_options=types.HttpOptions(timeout=int(timeout * 1000)),
            )
        except Exception:
            return self._client

    def generate_response(self, prompt: str, timeout: int = 30, **kwargs) -> str:
        """
        Generate a response from Gemini.
        Args:
            prompt: The input prompt
            timeout: Request timeout in seconds (default 30)
        """
        if not self._is_configured or not self._client:

            return "⚠️ Gemini API key not configured. Please set it in Settings."

        try:

            # Merge generation_config if provided in kwargs
            gen_config = dict(kwargs.pop('generation_config', {}) or {})
            if 'temperature' not in gen_config:
                gen_config['temperature'] = 0.0

            try:
                config = types.GenerateContentConfig(**gen_config, **kwargs)
            except TypeError:
                # Drop kwargs the installed SDK does not recognize.
                config = types.GenerateContentConfig(
                    temperature=gen_config.get('temperature', 0.0)
                )

            client = self._client_with_timeout(timeout)
            response = client.models.generate_content(
                model=self._current_model_name,
                contents=prompt,
                config=config,
            )

            text = getattr(response, "text", None)
            if not text:
                return "❌ Gemini API Error: empty response"
            return text
        except Exception as e:
            error_msg = str(e)

            if "timeout" in error_msg.lower() or "deadline" in error_msg.lower():
                return "⏱️ 请求超时，请稍后重试"
            if "location" in error_msg.lower() and "not supported" in error_msg.lower():
                return "🌍 地理位置限制：当前网络环境不支持 Gemini API，请检查代理设置。"
            return f"❌ Gemini API Error: {error_msg}"

    def is_ready(self) -> bool:
        return self._is_configured
