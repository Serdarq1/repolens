from gitdig.cache import get, set

set("test", {"hello": "world"})
print(get("test"))
print(get("nope"))