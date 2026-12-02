"""Connection settings for a model provider."""

from pydantic import HttpUrl, SecretStr
from pydantic_settings import BaseSettings


class SynapseOpenAICompatibleProviderSettings(BaseSettings):
    """Where a provider lives and how to authenticate to it.

    Both values are required: there are no defaults to fall back on, so an unset environment
    variable fails at startup rather than sending requests to the wrong endpoint.
    """

    base_url: HttpUrl
    """The provider's OpenAI-compatible API root."""

    api_key: SecretStr
    """API key for the model's provider, kept out of logs and `repr`."""
