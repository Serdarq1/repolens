import diskcache
import pathlib

cache = diskcache.Cache(pathlib.Path.home() / ".gitdig" / "cache")

def get(key: str) -> dict | list | None:
    if not key:
        return None
    
    return cache.get(key=key)
    

def set(key: str, value: dict | list, ttl: int = 3600) -> None:
    if not key:
        return None
    
    return cache.set(key=key, value=value, expire=ttl)