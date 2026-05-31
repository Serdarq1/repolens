import httpx
from gitdig import cache

BASE_URL = "https://api.github.com/repos"

def get_commits(owner: str, repo: str, token: str | None = None, no_cache: bool = False):
    key = f"commits:{owner}/{repo}"
    cached = None

    if not no_cache:
        cached = cache.get(key=key)
    
    if cached is None:
        if token:
            headers = {"Authorization": f"Bearer {token}"}
            resp = httpx.get(f"{BASE_URL}/{owner}/{repo}/commits", headers=headers)
        else:
            resp = httpx.get(f"{BASE_URL}/{owner}/{repo}/commits")

        try: 
            resp.raise_for_status()
            data = resp.json()
            
            cache.set(key=key, value=data)
            return data
        except httpx.HTTPStatusError as exc:
            print(f"Error Response: {exc.response.status_code} while requesting.")
            raise RuntimeError(f"{exc.response.status_code}: {exc.response.text}")
        except httpx.RequestError as exc:
            raise RuntimeError(f"{exc.request.url}")
    else:
        return cached
    
def get_contributors(owner: str, repo: str, token: str | None = None, no_cache: bool = False) -> list[dict]:
    key = f"contributors:{owner}/{repo}"
    cached = None
    if not no_cache:
        cached = cache.get(key=key)

    if cached is None:
        if token:
            headers = {"Authorization": f"Bearer {token}"}
            resp = httpx.get(f"{BASE_URL}/{owner}/{repo}/contributors", headers=headers)
        else:
            resp = httpx.get(f"{BASE_URL}/{owner}/{repo}/contributors")
        
        try:
            resp.raise_for_status()
            data = resp.json()

            cache.set(key=key, value=data)
            return data
        except httpx.HTTPStatusError as exc:
            print(f"Error Response: {exc.response.status_code} while requesting.")
            raise RuntimeError(f"{exc.response.status_code}: {exc.response.text}")
        except httpx.RequestError as exc:
            raise RuntimeError(f"{exc.request.url}")
    else:
        return cached


def get_issues(owner: str, repo: str, token: str | None = None, no_cache: bool = False) -> list[dict]:
    key = f"issues:{owner}/{repo}"
    cached = None

    if not no_cache:
        cached = cache.get(key=key)

    if cached is None:
        if token:
            headers = {"Authorization": f"Bearer {token}"}
            resp = httpx.get(f"{BASE_URL}/{owner}/{repo}/issues", params={"state": "all"} ,headers=headers)
        else:
            resp = httpx.get(f"{BASE_URL}/{owner}/{repo}/issues", params={"state": "all"})

        try: 
            resp.raise_for_status()
            data = resp.json()
            
            cache.set(key=key, value=data)
            return data
        except httpx.HTTPStatusError as exc:
            print(f"Error Response: {exc.response.status_code} while requesting.")
            raise RuntimeError(f"{exc.response.status_code}: {exc.response.text}")
        except httpx.RequestError as exc:
            raise RuntimeError(f"{exc.request.url}")
    else:
        return cached