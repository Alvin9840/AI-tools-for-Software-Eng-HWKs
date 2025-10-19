import httpx, respx, pytest
from tests.client.prompt_client import PromptClient
from tests.conftest import BASE_URL


@pytest.mark.parametrize("skip,limit", [(0,10), (5,2)])
@respx.mock
def test_public_list_prompts_params(client_public: PromptClient, skip, limit):
    """
    Verify query parameters `skip` and `limit` are correctly passed to /public/prompt/.
    """
    route = respx.get(f"{BASE_URL}/public/prompt/").mock(
        return_value=httpx.Response(200, json=[
            {"id": 1, "guid": "g1", "created_at": "2024-01-01T00:00:00Z", "updated_at": "2024-01-01T00:00:00Z"}
        ])
    )
    out = client_public.public_list_prompts(skip=skip, limit=limit)
    assert route.called
    req = route.calls[0].request
    assert req.url.params.get("skip") == str(skip)
    assert req.url.params.get("limit") == str(limit)
    assert isinstance(out, list)


@respx.mock
def test_public_get_by_guid_ok(client_public: PromptClient):
    """
    Verify GET /public/prompt/{guid} returns expected JSON and raises no errors.
    """
    route = respx.get(f"{BASE_URL}/public/prompt/g-123").mock(
        return_value=httpx.Response(200, json={
            "id": 1, "guid": "g-123", "content": "Hello", "display_name": "Hi",
            "created_at": "2024-01-01T00:00:00Z", "updated_at": "2024-01-02T00:00:00Z"
        })
    )
    out = client_public.public_get_prompt("g-123")
    assert route.called
    assert out["guid"] == "g-123"


@respx.mock
def test_public_get_by_name_ok(client_public: PromptClient):
    """
    Verify GET /public/prompt/name/{name} works for a known prompt.
    """
    route = respx.get(f"{BASE_URL}/public/prompt/name/Welcome").mock(
        return_value=httpx.Response(200, json={
            "id": 99, "guid": "g-999", "display_name": "Welcome",
            "created_at": "2024-01-01T00:00:00Z", "updated_at": "2024-01-02T00:00:00Z"
        })
    )
    out = client_public.public_get_prompt_by_name("Welcome")
    assert route.called
    assert out["display_name"] == "Welcome"


@respx.mock
def test_public_add_prompt_requires_auth(client_authed: PromptClient):
    """
    Verify POST /public/prompt/ includes Authorization header and returns JSON.
    """
    route = respx.post(f"{BASE_URL}/public/prompt/").mock(
        return_value=httpx.Response(201, json={"guid":"new-guid"})
    )
    out = client_authed.public_add_prompt(content="abc", display_name="Title", tags=["t1"])
    assert route.called
    req = route.calls[0].request
    assert "Authorization" in req.headers
    assert out.get("guid") == "new-guid"


@respx.mock
def test_public_update_and_delete_return_204(client_authed: PromptClient):
    """
    Verify PUT and DELETE endpoints both return 204 and do not raise errors.
    """
    up = respx.put(f"{BASE_URL}/public/prompt/g-123").mock(return_value=httpx.Response(204))
    de = respx.delete(f"{BASE_URL}/public/prompt/g-123").mock(return_value=httpx.Response(204))
    client_authed.public_update_prompt("g-123", content="new")
    client_authed.public_delete_prompt("g-123")
    assert up.called and de.called


@respx.mock
def test_public_tags_endpoints(client_authed: PromptClient):
    """
    Verify /public/prompt/tags/, add_tag, and remove_tag work correctly.
    """
    lst = respx.get(f"{BASE_URL}/public/prompt/tags/").mock(
        return_value=httpx.Response(200, json=[
            {"id": 1, "guid": "g1", "tags": ["x"], "created_at":"2024-01-01T00:00:00Z", "updated_at":"2024-01-01T00:00:00Z"}
        ])
    )
    add = respx.post(f"{BASE_URL}/public/prompt/g1/tag/new").mock(return_value=httpx.Response(204))
    rem = respx.delete(f"{BASE_URL}/public/prompt/g1/tag/new").mock(return_value=httpx.Response(204))

    out = client_authed.public_list_by_tags("x")
    client_authed.public_add_tag("g1","new")
    client_authed.public_remove_tag("g1","new")

    assert lst.called and add.called and rem.called
    assert isinstance(out, list)

# ===========================
# STUDENT TODO SECTION
# ===========================

# TODO 1: Add a parametrized test for multiple tag CSV values (e.g., "", "a,b", "ml,prod,exp").
#         Goal: Verify client sends the exact string in the `tags` query param.
#         Hint: copy test_public_tags_endpoints and parametrize over tag strings.

# TODO 2: Add a negative test for POST /public/prompt/ **without** auth header (401 expected).
#         Goal: Reinforce difference between authenticated and unauthenticated clients.
#         Hint: instantiate PromptClient without username/password and expect HTTPStatusError.
