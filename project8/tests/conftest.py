import pytest
from tests.client.prompt_client import PromptClient

BASE_URL = "http://aitools.cs.vt.edu:8000"

@pytest.fixture
def client_public() -> PromptClient:
    """Client without Basic auth (public reads)."""
    return PromptClient(base_url=BASE_URL)

@pytest.fixture
def client_authed() -> PromptClient:
    """Client with Basic auth (needed for create/update/delete/tag ops)."""
    return PromptClient(base_url=BASE_URL, username="admin", password="secret")
