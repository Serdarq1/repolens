from gitdig.api import get_commits, get_contributors, get_issues
import time

commits = get_commits("torvalds", "linux")
print(len(commits))
print(commits[0].keys())

start = time.time()
commits = get_commits("torvalds", "linux")
print(f"First call: {time.time() - start:.2f}s")

start = time.time()
commits = get_commits("torvalds", "linux")
print(f"Second call: {time.time() - start:.2f}s")

print(get_contributors("pallets", "flask")[0].keys())
print(get_issues("pallets", "flask")[0].keys())   