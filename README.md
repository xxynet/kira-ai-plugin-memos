# kira-ai-plugin-memos

A [KiraAI](https://github.com/xxynet/KiraAI) plugin that posts memos to a self-hosted [Memos](https://github.com/usememos/memos) server.

## Features

- Post memos to your Memos server via the AI as an LLM tool
- Supports optional location tagging
- Configurable memo visibility (PUBLIC / PRIVATE)

## Installation

Place this folder under `data/plugins/` in your KiraAI installation, then enable it in the plugin settings.

## Configuration

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `url` | string | `""` | URL of your Memos server (e.g. `https://memos.example.com`) |
| `token` | string | `""` | Access token from your Memos server |
| `visibility` | enum | `PUBLIC` | Default visibility for posted memos (`PUBLIC` or `PRIVATE`) |

## Usage

Once enabled, the plugin registers a `memos` LLM tool. The AI can call it with the following parameters:

| Parameter | Required | Description |
|-----------|----------|-------------|
| `memo` | yes | Memo content |
| `location` | no | Optional location tag |

## Requirements

- Python 3.10+
- [`httpx`](https://www.python-httpx.org/)
- A running [Memos](https://github.com/usememos/memos) server
