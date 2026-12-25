default:
    @just --list

setup:
    uv sync

prepare-data:
    uv run python scripts/prepare_data.py
