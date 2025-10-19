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
# STUDENT TODO SECTION
# ===========================

# TODO 1: Add a test where tags_csv = "" (empty string).
#         Goal: Verify the request still succeeds and returns an empty or valid list.

# TODO 2: Add tests to confirm add_tag and remove_tag call the correct URLs and return 204.
#         Example endpoints:
#             POST /private/prompt/{guid}/tag/{tag}
#             DELETE /private/prompt/{guid}/tag/{tag}
