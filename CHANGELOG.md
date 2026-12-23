# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed

- Prompt, fallback answer and chat interface in Portuguese, as required by the assignment
- Chat hides library logs unless `--verbose` is set, and exits with code 1 when it cannot start
- `docker-compose.yml` publishes the database on `DB_PORT` and no longer fixes the container name

### Added

- Tests for ingestion, search and chat

### Fixed

- Installation on Python 3.13+ (numpy pin without prebuilt wheels)

## [1.0.0] - 2025-03-23

### Added

- PDF ingestion pipeline (load, split, embed, store in pgvector)
- Interactive chat CLI with grounded QA
- Similarity search with k=10 retrieval
- Configuration validation on startup
- Custom exception hierarchy (ConfigError, IngestionError, SearchError, DatabaseError)
- Logging throughout ingestion and chat
- Complete type hints across all modules
- Unit tests for config, prompts, utils, exceptions
- pyproject.toml with pytest, ruff, and mypy configuration
- Makefile for common development tasks
- ARCHITECTURE.md documenting the system design
- GitHub Actions CI (tests, ruff, mypy, coverage)
- LICENSE (MIT)
- Pre-commit hooks (ruff, pytest)
- `--version` and `--verbose` flags for ingest and chat
- `--progress` flag for ingestion (tqdm progress bar)
- `--no-stream` flag for chat (disable streaming)
- Streaming LLM responses in chat
- Health check script (`make health`)
- Pinned dependencies via pip-compile (requirements.in → requirements.txt)

### Technical Details

- Chunk size: 1000 characters, overlap: 150
- Embedding model: text-embedding-3-small
- Chat model: gpt-4o-mini
- Fallback answer: "I don't have the necessary information to answer your question."
