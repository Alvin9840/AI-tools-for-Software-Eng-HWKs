import httpx, respx
from tests.client.prompt_client import PromptClient
from tests.conftest import BASE_URL

@respx.mock
def test_public_lookup_by_name_minimal(client_public: PromptClient):
    """
    Verify GET /public/prompt/name/{name} correctly fetches a prompt by name.
    """
    route = respx.get(f"{BASE_URL}/public/prompt/name/Greeting").mock(
        return_value=httpx.Response(200, json={
            "guid": "gg-10", "display_name": "Greeting"
        })
    )
    out = client_public.public_get_prompt_by_name("Greeting")
    assert route.called
    assert out["display_name"] == "Greeting"


@respx.mock
def test_private_tags_multi_csv(client_authed: PromptClient):
    """
    Verify private_list_by_tags sends the correct tags CSV string.
    """
    route = respx.get(f"{BASE_URL}/private/prompt/tags/").mock(
        return_value=httpx.Response(200, json=[{"guid":"a","tags":["ml","prod"]}])
    )
    out = client_authed.private_list_by_tags("ml,prod")
    assert route.called
    req = route.calls[0].request
    assert req.url.params.get("tags") == "ml,prod"
    assert isinstance(out, list)

# ===========================
# Additional tag lookup behavior
# ===========================
@respx.mock
def test_private_list_by_empty_tags_csv(client_authed: PromptClient):
    """Verify an empty tag filter is sent and a valid list response is returned."""
    route = respx.get(f"{BASE_URL}/private/prompt/tags/").mock(
        return_value=httpx.Response(200, json=[])
    )

    out = client_authed.private_list_by_tags("")

    assert route.called
    assert route.calls[0].request.url.params.get("tags") == ""
    assert out == []

@respx.mock
def test_private_add_and_remove_tag_return_204(client_authed: PromptClient):
    """Verify private tag operations use their expected URLs and accept 204."""
    add = respx.post(f"{BASE_URL}/private/prompt/g-private/tag/reviewed").mock(
        return_value=httpx.Response(204)
    )
    remove = respx.delete(f"{BASE_URL}/private/prompt/g-private/tag/reviewed").mock(
        return_value=httpx.Response(204)
    )

    client_authed.private_add_tag("g-private", "reviewed")
    client_authed.private_remove_tag("g-private", "reviewed")

    assert add.called
    assert remove.called
