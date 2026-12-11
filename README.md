# Personal Watchlist Manager (CLI)

A modular command-line personal watchlist manager written in Python 3. It lets you add, view, and search movies, series, and other media entries while persisting all data locally in `watchlist.json` using only the Python standard library.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [How It Works & Module Breakdown](#how-it-works--module-breakdown)
- [Data Structure (`watchlist.json`)](#data-structure-watchlistjson)
- [Input Validation & Edge Cases](#input-validation--edge-cases)
- [Installation & Running](#installation--running)
- [CLI Menu & Usage Walkthrough](#cli-menu--usage-walkthrough)
- [Planned Enhancements](#planned-enhancements)

## Overview

`main.py` is a terminal-based application built around an in-memory dictionary (`data`) keyed by item title. Whenever a new item is added, `main.py` writes the updated dictionary back to `watchlist.json` with UTF-8 encoding and 4-space indentation so your watchlist stays saved across sessions.

## Features

- **Persistent JSON Storage:** Loads existing watchlist entries from `watchlist.json` on startup (or initializes an empty `{}` dictionary if the file does not yet exist) and writes updates back to disk in readable JSON format.
- **Add Watchlist Items (`add_item`):** Collects `title`, `category`, `rating`, `genre`, `review`, and `release_year`, trims leading/trailing whitespace, prevents blank titles, blocks duplicate titles case-insensitively, and validates numeric ranges/types.
- **View Full Watchlist (`view_watchlist`):** Prints every stored entry and its fields cleanly, using `.get(..., "N/A")` fallbacks so missing optional keys do not break display output.
- **Case-Insensitive Partial Search (`search_item`):** Searches saved titles using a lowercase substring match so partial queries return all matching items, and reports clearly when nothing matches.
- **Continuous CLI Menu Loop (`main`):** Runs a `while True` menu loop (`1. View Watchlist`, `2. Add Item`, `3. Search Item`, `4. Exit`) with input trimming and invalid-choice handling.

## Project Structure

```text
.
├── main.py           # Entry point and modular watchlist CLI functions
├── .gitignore        # Ignores generated data and Python cache files
├── watchlist.json    # Auto-generated JSON storage file (ignored by Git)
└── README.md         # Project documentation