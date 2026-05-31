from rich.table import Table
def contributors_table(contributors: list[dict]) -> Table:
    table = Table(title="Top Contributions")

    table.add_column("Rank", justify="left", no_wrap=True, style="cyan")
    table.add_column("Username", style="magenta")
    table.add_column("Contributions", justify="right", style="green")

    for i, contributor in enumerate(contributors[:10]):
        table.add_row(str(i + 1), contributor['login'], str(contributor['contributions']))

    return table

def commits_table(commits: list[dict]) -> Table:
    table = Table(title="Top Commits")

    table.add_column("Date", justify="left", no_wrap=True, style="cyan")
    table.add_column("Author", style="magenta")
    table.add_column("Message", justify="right", style="green")

    for i, commit in enumerate(commits[:10]):
        table.add_row(commit['commit']['author']['date'].split("T")[0], commit['commit']['author']['name'], commit['commit']['message'].split("\n")[0])

    return table

def issues_table(issues: list[dict]) -> Table:
    table = Table(title="Top Issues")

    table.add_column("Metric", justify="left", no_wrap=True, style="cyan")
    table.add_column("Value", style="magenta")

    table.add_row("Total", str(len(issues)))
    table.add_row("Open", str(len([i for i in issues if i['state'] == 'open'])))
    table.add_row("Closed", str(len([i for i in issues if i['state'] == 'closed'])))
    table.add_row("Pull Requests", str(len([i for i in issues if 'pull_request' in i])))
    
    return table
