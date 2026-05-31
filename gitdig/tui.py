from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, TabbedContent, TabPane
from textual.widgets import DataTable
from gitdig.api import get_commits, get_contributors, get_issues

class GitDigApp(App):
    BINDINGS = [
        ("q", "quit", "Quit"),
    ]

    def __init__(self, owner: str, repo: str, token: str | None = None, no_cache: bool = False):
        super().__init__()
        self.owner = owner
        self.repo = repo
        self.token = token
        self.no_cache = no_cache

    def compose(self) -> ComposeResult:
        yield Header()
        with TabbedContent():
            with TabPane("Commits", id="commits"):
                yield DataTable(id="commits-table")
            with TabPane("Contributors", id="contributors"):
               yield DataTable(id="contributors-table")
            with TabPane("Issues", id="issues"):
                yield DataTable(id="issues-table")
        yield Footer()

    def on_mount(self) -> None:
        commits = get_commits(self.owner, self.repo, self.token, self.no_cache)
        table = self.query_one("#commits-table", DataTable)
        table.add_columns("Date", "Author", "Message")

        for commit in commits[:10]:
            table.add_row(
                commit['commit']['author']['date'].split("T")[0],
                commit['commit']['author']['name'],
                commit['commit']['message'].split("\n")[0]
            )

        issues = get_issues(self.owner, self.repo, self.token, self.no_cache)
        table = self.query_one("#issues-table", DataTable)
        table.add_columns("Metric", "Value")

        table.add_row("Total", str(len(issues)))
        table.add_row("Open", str(len([i for i in issues if i["state"] == "open"])))
        table.add_row("Closed", str(len([i for i in issues if i["state"] == "closed"])))        
        table.add_row("Pull Requests", str(len([i for i in issues if 'pull_request' in i])))

        contributors = get_contributors(self.owner, self.repo, self.token, self.no_cache)
        table = self.query_one("#contributors-table", DataTable)
        table.add_columns("Rank", "Username", "Contributions")
        for i, contributor in enumerate(contributors[:10]):
            table.add_row(
                str(i + 1),
                contributor["login"],
                str(contributor["contributions"])
            )
