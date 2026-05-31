from rich.console import Console
from gitdig.api import get_commits, get_contributors, get_issues
from gitdig.charts import contributors_table, commits_table, issues_table

c = Console()
c.print(contributors_table(get_contributors("pallets", "flask")))
c.print(commits_table(get_commits("pallets", "flask")))
c.print(issues_table(get_issues("pallets", "flask")))