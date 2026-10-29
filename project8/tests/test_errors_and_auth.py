import httpx, respx, pytest
from tests.client.prompt_client import PromptClient
from tests.conftest import BASE_URL

@respx.mock
def test_public_get_404_raises(client_public: PromptClient):
    """
    Verify GET /public/prompt/{guid} raises HTTPStatusError for 404.
    """
    route = respx.get(f"{BASE_URL}/public/prompt/missing").mock(
        return_value=httpx.Response(404, json={"detail":"Not Found"})
    )
    with pytest.raises(httpx.HTTPStatusError):
        client_public.public_get_prompt("missing")
    assert route.called


@respx.mock
def test_public_add_prompt_401_without_auth():
    """
    Verify POST /public/prompt/ returns 401 when no Authorization header is present.
    """
    client = PromptClient(base_url=BASE_URL)
    route = respx.post(f"{BASE_URL}/public/prompt/").mock(
        return_value=httpx.Response(401, json={"detail":"Unauthorized"})
    )
    with pytest.raises(httpx.HTTPStatusError):
        client.public_add_prompt("c","name")
    assert route.called


@respx.mock
def test_private_list_403_forbidden(client_authed: PromptClient):
    """
    Verify GET /private/prompt/ returns 403 for a forbidden user.
    """
    route = respx.get(f"{BASE_URL}/private/prompt/").mock(
        return_value=httpx.Response(403, json={"detail":"Forbidden"})
    )
    with pytest.raises(httpx.HTTPStatusError):
        client_authed.private_list_prompts()
    assert route.called


@respx.mock
def test_public_add_prompt_422_validation_error(client_authed: PromptClient):
    """
    Verify POST /public/prompt/ returns 422 when required fields are missing.
    """
    route = respx.post(f"{BASE_URL}/public/prompt/").mock(
        return_value=httpx.Response(422, json={"detail":[{"loc":["body","display_name"],"msg":"field required","type":"value_error.missing"}]})
    )
    with pytest.raises(httpx.HTTPStatusError):
        client_authed.public_add_prompt(content="only content", display_name=None)  # type: ignore[arg-type]
    assert route.called

# ===========================
# STUDENT TODO SECTION
# ===========================
@respx.mock
def test_public_update_prompt_422_invalid_payload(client_authed: PromptClient):
    """Verify an invalid update payload propagates the API's 422 response."""
    route = respx.put(f"{BASE_URL}/public/prompt/g-invalid").mock(
        return_value=httpx.Response(
            422,
            json={"detail": [{"loc": ["body", "content"], "msg": "invalid value", "type": "value_error"}]},
        )
    )

    with pytest.raises(httpx.HTTPStatusError):
        client_authed.public_update_prompt("g-invalid", content=123)  # type: ignore[arg-type]

    assert route.called
    assert route.calls[0].request.url.path == "/public/prompt/g-invalid"
    assert route.calls[0].request.read() == b'{"content":123}'

@respx.mock
def test_public_remove_tag_404_for_unknown_guid(client_authed: PromptClient):
    """Verify deleting a tag for an unknown prompt propagates a 404."""
    route = respx.delete(f"{BASE_URL}/public/prompt/missing/tag/example").mock(
        return_value=httpx.Response(404, json={"detail": "Not Found"})
    )

    with pytest.raises(httpx.HTTPStatusError):
        client_authed.public_remove_tag("missing", "example")

    assert route.called
