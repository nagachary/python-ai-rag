# Python AI RAG Application

A Retrieval-Augmented Generation (RAG) application built using Python, Google Gemini, FastAPI, and PostgreSQL with pgvector.

## Overview

This project implements an end-to-end RAG pipeline that enables users to ingest documents, process and split their content into meaningful chunks, generate vector embeddings using Google Gemini, and store them in PostgreSQL using pgvector.

When a user submits a query, the application generates a query embedding, performs semantic similarity search against the stored document chunks, and retrieves the most relevant contextual information to support accurate, context-aware AI responses.

## Tech Stack

- **Language:** Python
- **API Framework:** FastAPI
- **LLM & Embeddings:** Google Gemini
- **AI Agent Framework:** Google ADK
- **Vector Database:** PostgreSQL with pgvector
- **Database Connectivity:** Psycopg 3
- **Document Processing:** LangChain Text Splitters, PyPDF

## Key Features

- Document ingestion and text extraction.
- Intelligent document chunking and metadata management.
- Vector embedding generation using Google Gemini.
- Semantic similarity search using pgvector.
- Persistent document and embedding storage in PostgreSQL.
- Foundation for agent-based RAG workflows using Google ADK.
- Ingestion Pipeline Testing: Validate document loading, parsing, chunking, Gemini embedding generation, PostgreSQL storage, and vector similarity search using `python tests/test_ingestion.py`.

## Project Goal

Build a modular, extensible, and production-oriented AI application that demonstrates practical implementation of RAG architectures and agentic AI workflows using modern Python technologies.