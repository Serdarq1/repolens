# gitdig

A terminal UI for exploring GitHub repository stats — commits, contributors, and issues at a glance.

## Demo

![gitdig TUI](app.png)

## Installation

```bash
git clone https://github.com/yourname/gitdig
cd gitdig
pip install -e .
```

## Usage

```bash
gitdig owner/repo
```

```bash
# With a GitHub token (recommended — raises rate limit from 60 to 5000 req/hr)
gitdig owner/repo --token YOUR_TOKEN

# Skip cache and fetch fresh data
gitdig owner/repo --no-cache
```

## Features

- **Commits tab** — last 10 commits with date, author, and message
- **Contributors tab** — top 10 contributors by commit count
- **Issues tab** — open/closed counts and pull request breakdown
- **Local cache** — results cached for 1 hour, instant on re-run
- **Token auth** — pass a GitHub personal access token for higher rate limits

## Keybindings

| Key | Action |
|-----|--------|
| `q` | Quit |
| Tab | Switch panels |

## Getting a GitHub Token

1. Go to GitHub → Settings → Developer settings → Personal access tokens
2. Generate a token with read access to public repos
3. Pass it via `--token` or set it in your shell:

```bash
export GITHUB_TOKEN=your_token
gitdig pallets/flask --token $GITHUB_TOKEN
```

## Stack

| Package | Purpose |
|---------|---------|
| `typer` | CLI entrypoint |
| `httpx` | GitHub API calls |
| `rich` | Terminal tables |
| `textual` | Interactive TUI |
| `diskcache` | TTL caching |# repolens
