# tests/client/prompt_client.py
from __future__ import annotations
import base64
from typing import Any, Dict, List, Optional
import httpx


def _basic_auth_header(username: str, password: str) -> Dict[str, str]:
    token = base64.b64encode(f"{username}:{password}".encode("utf-8")).decode("ascii")
    return {"Authorization": f"Basic {token}"}


class PromptClient:
    """
    Thin wrapper around httpx for the Prompt DB API at http://aitools.cs.vt.edu:8000
    DO NOT EDIT. Students: write tests against this client using RESPX.
    """

    def __init__(
        self,
        base_url: str = "http://aitools.cs.vt.edu:8000",
        username: Optional[str] = None,
        password: Optional[str] = None,
        timeout: float = 10.0,
    ):
        headers: Dict[str, str] = {}
        if username and password:
            headers.update(_basic_auth_header(username, password))
        self._client = httpx.Client(base_url=base_url, headers=headers, timeout=timeout)

    # ---------- Public Endpoints ----------

    def public_list_prompts(self, skip: int = 0, limit: int = 10) -> List[Dict[str, Any]]:
        r = self._client.get("/public/prompt/", params={"skip": skip, "limit": limit})
        r.raise_for_status()
        return r.json()

    def public_add_prompt(
        self,
        content: str,
        display_name: str,
        author: Optional[str] = None,
        tags: Optional[List[str]] = None,
    ) -> Dict[str, Any]:
        payload: Dict[str, Any] = {"content": content, "display_name": display_name}
        if author is not None:
            payload["author"] = author
        if tags is not None:
            payload["tags"] = tags
        r = self._client.post("/public/prompt/", json=payload)
        if r.status_code == 201 and r.content:
            return r.json()
        r.raise_for_status()
        return {}

    def public_get_prompt(self, guid: str) -> Dict[str, Any]:
        r = self._client.get(f"/public/prompt/{guid}")
        r.raise_for_status()
        return r.json()

    def public_get_prompt_by_name(self, name: str) -> Dict[str, Any]:
        r = self._client.get(f"/public/prompt/name/{name}")
        r.raise_for_status()
        return r.json()

    def public_update_prompt(
        self,
        guid: str,
        content: Optional[str] = None,
        display_name: Optional[str] = None,
        tags: Optional[List[str]] = None,
    ) -> None:
        payload: Dict[str, Any] = {}
        if content is not None:
            payload["content"] = content
        if display_name is not None:
            payload["display_name"] = display_name
        if tags is not None:
            payload["tags"] = tags
        r = self._client.put(f"/public/prompt/{guid}", json=payload)
        if r.status_code != 204:
            r.raise_for_status()

    def public_delete_prompt(self, guid: str) -> None:
        r = self._client.delete(f"/public/prompt/{guid}")
        if r.status_code != 204:
            r.raise_for_status()

    def public_list_by_tags(self, tags_csv: str = "") -> List[Dict[str, Any]]:
        r = self._client.get("/public/prompt/tags/", params={"tags": tags_csv})
        r.raise_for_status()
        return r.json()

    def public_add_tag(self, guid: str, tag: str) -> None:
        r = self._client.post(f"/public/prompt/{guid}/tag/{tag}")
        if r.status_code != 204:
            r.raise_for_status()

    def public_remove_tag(self, guid: str, tag: str) -> None:
        r = self._client.delete(f"/public/prompt/{guid}/tag/{tag}")
        if r.status_code != 204:
            r.raise_for_status()

    # ---------- Private (per-user) Endpoints ----------

    def private_list_prompts(self, skip: int = 0, limit: int = 10) -> List[Dict[str, Any]]:
        r = self._client.get("/private/prompt/", params={"skip": skip, "limit": limit})
        r.raise_for_status()
        return r.json()

    def private_add_prompt(
        self,
        content: str,
        display_name: str,
        author: Optional[str] = None,
        tags: Optional[List[str]] = None,
    ) -> Dict[str, Any]:
        payload: Dict[str, Any] = {"content": content, "display_name": display_name}
        if author is not None:
            payload["author"] = author
        if tags is not None:
            payload["tags"] = tags
        r = self._client.post("/private/prompt/", json=payload)
        if r.status_code == 201 and r.content:
            return r.json()
        r.raise_for_status()
        return {}

    def private_get_prompt(self, guid: str) -> Dict[str, Any]:
        r = self._client.get(f"/private/prompt/{guid}")
        r.raise_for_status()
        return r.json()

    def private_get_prompt_by_name(self, name: str) -> Dict[str, Any]:
        r = self._client.get(f"/private/prompt/name/{name}")
        r.raise_for_status()
        return r.json()

    def private_update_prompt(
        self,
        guid: str,
        content: Optional[str] = None,
        display_name: Optional[str] = None,
        tags: Optional[List[str]] = None,
    ) -> None:
        payload: Dict[str, Any] = {}
        if content is not None:
            payload["content"] = content
        if display_name is not None:
            payload["display_name"] = display_name
        if tags is not None:
            payload["tags"] = tags
        r = self._client.put(f"/private/prompt/{guid}", json=payload)
        if r.status_code != 204:
            r.raise_for_status()

    def private_delete_prompt(self, guid: str) -> None:
        r = self._client.delete(f"/private/prompt/{guid}")
        if r.status_code != 204:
            r.raise_for_status()

    def private_list_by_tags(self, tags_csv: str = "") -> List[Dict[str, Any]]:
        r = self._client.get("/private/prompt/tags/", params={"tags": tags_csv})
        r.raise_for_status()
        return r.json()

    def private_add_tag(self, guid: str, tag: str) -> None:
        r = self._client.post(f"/private/prompt/{guid}/tag/{tag}")
        if r.status_code != 204:
            r.raise_for_status()

    def private_remove_tag(self, guid: str, tag: str) -> None:
        r = self._client.delete(f"/private/prompt/{guid}/tag/{tag}")
        if r.status_code != 204:
            r.raise_for_status()
