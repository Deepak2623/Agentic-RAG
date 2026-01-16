# Agentic RAG

This project implements an Agentic RAG (Retrieval-Augmented Generation) system using LangGraph, FAISS, and Tavily.

## Overview

The system is designed to perform advanced research and retrieval tasks by orchestrating multiple agents (nodes) in a graph structure.

## Structure

- `src/agentic_rag/main.py`: Entry point for the application.
- `src/agentic_rag/graph.py`: Defines the LangGraph state and flow.
- `src/agentic_rag/nodes.py`: Contains LLM logic for various nodes (e.g., Grader, Generator).
- `src/agentic_rag/tools.py`: Setup for FAISS vector store and Tavily search tool.

## Setup

1. Install dependencies:
   ```bash
   uv sync
   ```
2. Set up `.env` with API keys (`OPENAI_API_KEY`, `TAVILY_API_KEY`).
3. Run the application:
   ```bash
   uv run src/agentic_rag/main.py
   ```
# Agentic-RAG
