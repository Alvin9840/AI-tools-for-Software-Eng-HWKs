import json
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
# Additional public endpoint behavior
# ===========================
@pytest.mark.parametrize("tags_csv", ["", "a,b", "ml,prod,exp"])
@respx.mock
def test_public_list_by_tags_csv_values(client_public: PromptClient, tags_csv: str):
    """Verify public tag lookup preserves each supplied CSV query value."""
    route = respx.get(f"{BASE_URL}/public/prompt/tags/").mock(
        return_value=httpx.Response(200, json=[])
    )

    out = client_public.public_list_by_tags(tags_csv)

    assert route.called
    assert route.calls[0].request.url.params.get("tags") == tags_csv
    assert out == []

@respx.mock
def test_public_add_prompt_401_without_auth():
    """Verify unauthenticated public prompt creation propagates a 401."""
    client = PromptClient(base_url=BASE_URL)
    route = respx.post(f"{BASE_URL}/public/prompt/").mock(
        return_value=httpx.Response(401, json={"detail": "Unauthorized"})
    )

    with pytest.raises(httpx.HTTPStatusError):
        client.public_add_prompt(content="content", display_name="title")

    assert route.called
    assert "Authorization" not in route.calls[0].request.headers


@respx.mock
def test_public_add_prompt_sends_optional_fields(client_authed: PromptClient):
    """Verify supplied optional author and tags fields are included in the JSON body."""
    route = respx.post(f"{BASE_URL}/public/prompt/").mock(
        return_value=httpx.Response(201, json={"guid": "g-optionals"})
    )

    out = client_authed.public_add_prompt(
        content="Summarize this text.",
        display_name="Summary",
        author="student",
        tags=["class", "summary"],
    )

    assert route.called
    assert json.loads(route.calls[0].request.content) == {
        "content": "Summarize this text.",
        "display_name": "Summary",
        "author": "student",
        "tags": ["class", "summary"],
    }
    assert out == {"guid": "g-optionals"}


@respx.mock
def test_public_add_prompt_empty_201_response_returns_empty_dict(client_authed: PromptClient):
    """Verify a successful 201 response with no body returns an empty dictionary."""
    route = respx.post(f"{BASE_URL}/public/prompt/").mock(
        return_value=httpx.Response(201)
    )

    out = client_authed.public_add_prompt(content="content", display_name="title")

    assert route.called
    assert out == {}


@respx.mock
def test_public_update_prompt_omits_unsupplied_fields(client_authed: PromptClient):
    """Verify a partial update sends only fields supplied by the caller."""
    route = respx.put(f"{BASE_URL}/public/prompt/g-partial").mock(
        return_value=httpx.Response(204)
    )

    client_authed.public_update_prompt("g-partial", display_name="Renamed")

    assert route.called
    assert json.loads(route.calls[0].request.content) == {"display_name": "Renamed"}
