import httpx, respx, pytest
from tests.client.prompt_client import PromptClient
from tests.conftest import BASE_URL

@respx.mock
def test_private_list_prompts_ok(client_authed: PromptClient):
    """
    Verify GET /private/prompt/ returns JSON list for an authenticated user.
    """
    route = respx.get(f"{BASE_URL}/private/prompt/").mock(
        return_value=httpx.Response(200, json=[
            {"id": 1, "guid":"pg1", "created_at":"2024-01-01T00:00:00Z", "updated_at":"2024-01-02T00:00:00Z"}
        ])
    )
    out = client_authed.private_list_prompts()
    assert route.called
    assert isinstance(out, list)


@respx.mock
def test_private_crud_cycle(client_authed: PromptClient):
    """
    Verify add, get, update, and delete all behave correctly and return expected codes.
    """
    a = respx.post(f"{BASE_URL}/private/prompt/").mock(return_value=httpx.Response(201, json={"guid":"pgx"}))
    g = respx.get(f"{BASE_URL}/private/prompt/pgx").mock(return_value=httpx.Response(200, json={"guid":"pgx"}))
    u = respx.put(f"{BASE_URL}/private/prompt/pgx").mock(return_value=httpx.Response(204))
    d = respx.delete(f"{BASE_URL}/private/prompt/pgx").mock(return_value=httpx.Response(204))

    out = client_authed.private_add_prompt("c","name", tags=["t"])
    got = client_authed.private_get_prompt("pgx")
    client_authed.private_update_prompt("pgx", display_name="new")
    client_authed.private_delete_prompt("pgx")

    assert a.called and g.called and u.called and d.called
    assert out.get("guid") == got["guid"] == "pgx"


@respx.mock
def test_private_lookup_by_name_and_tags(client_authed: PromptClient):
    """
    Verify /private/prompt/name/{name} and /private/prompt/tags/ both work.
    """
    byname = respx.get(f"{BASE_URL}/private/prompt/name/Secret").mock(
        return_value=httpx.Response(200, json={"guid":"sec"})
    )
    tags = respx.get(f"{BASE_URL}/private/prompt/tags/").mock(
        return_value=httpx.Response(200, json=[{"guid":"sec", "tags":["x"]}])
    )
    got = client_authed.private_get_prompt_by_name("Secret")
    lst = client_authed.private_list_by_tags("x")
    assert byname.called and got["guid"] == "sec"
    assert tags.called and isinstance(lst, list)

# ===========================
# Additional private endpoint behavior
# ===========================
@pytest.mark.parametrize("skip,limit", [(0, 10), (7, 3), (20, 1)])
@respx.mock
def test_private_list_prompts_pagination(client_authed: PromptClient, skip: int, limit: int):
    """Verify private prompt pagination values are sent as query parameters."""
    route = respx.get(f"{BASE_URL}/private/prompt/").mock(
        return_value=httpx.Response(200, json=[])
    )

    out = client_authed.private_list_prompts(skip=skip, limit=limit)

    assert route.called
    assert route.calls[0].request.url.params.get("skip") == str(skip)
    assert route.calls[0].request.url.params.get("limit") == str(limit)
    assert out == []

@respx.mock
def test_private_add_prompt_401_without_auth():
    """Verify an unauthenticated private prompt creation propagates a 401."""
    client = PromptClient(base_url=BASE_URL)
    route = respx.post(f"{BASE_URL}/private/prompt/").mock(
        return_value=httpx.Response(401, json={"detail": "Unauthorized"})
    )

    with pytest.raises(httpx.HTTPStatusError):
        client.private_add_prompt("content", "title")

    assert route.called
    assert "Authorization" not in route.calls[0].request.headers
