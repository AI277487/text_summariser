# Text Summarizer CLI

A command-line tool that summarizes text files using the Anthropic Claude API. It handles long documents by splitting them into chunks, summarizing each piece, then summarizing those summaries into one final result (a "map-reduce" approach). It also reports the API cost of each run.

## What it does

* Takes a `.txt` file from the command line and prints/saves a summary
* Handles documents too long for a single API call by chunking them automatically
* Writes the final summary to `summary.txt`
* Tracks input/output tokens and prints the estimated cost per run

## Why use it

Most summarizers choke on long documents — you hit the model's token limit, or the summary gets thin because too much was crammed into one request. This tool solves that by breaking a document into chunks, summarizing each, then condensing those into one clean summary. It runs from the command line, saves the result to a file, and tells you exactly what each run cost.

## How it works

The tool runs in two stages:

1. **Map** — the input is split into \~8,000-character chunks, and each chunk is summarized on its own.
2. **Reduce** — the chunk summaries are joined and summarized one final time into a single coherent summary.

This lets it handle documents far larger than would fit in a single request.

## Setup

**1. Clone the repo and install dependencies:**

```
pip install anthropic python-dotenv
```

**2. Create a `.env` file** in the project folder with your Anthropic API key:

```
anthropic\\\_key=your\\\_key\\\_here
```

Get a key from [console.anthropic.com](https://console.anthropic.com). The `.env` file is listed in `.gitignore` and is never committed.

## Usage

```
py textsummary.py yourfile.txt
```

The summary prints to the console, saves to `summary.txt`, and the run cost is printed at the end:

```
summarised part 1
summarised part 2
price=$0.0042
```

## Notes and limitations

* **Test cap.** There's a `text\\\_limit` in the code (default 50,000 characters) to keep costs low while testing. Raise it or set it to `len(file)` to summarize entire large files.
* **Model.** Uses Claude Haiku for low cost. Prices in the script are placeholders — check current rates at [Anthropic's pricing page](https://www.anthropic.com/pricing).

## Built with

Python 3 · Anthropic Claude API · python-dotenv

