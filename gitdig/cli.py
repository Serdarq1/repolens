import typer
from gitdig.tui import GitDigApp

app = typer.Typer()

@app.command()
def main(repo: str, token: str = typer.Option(None, "--token", "-t"), no_cache: bool = typer.Option(False, "--no-cache")):
    if "/" not in repo:
        typer.echo("Error: Repo must be in format owner/repo.")
        raise typer.Exit(1)

    owner, name = repo.split("/")
    GitDigApp(owner=owner, repo=name, token=token, no_cache=no_cache).run()

