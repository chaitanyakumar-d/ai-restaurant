# AI Restaurant Agent

This project implements an AI-powered restaurant agent with three main pipelines:

1.  **Pipeline A: Data Ingestion (The Feeder)**
    *   Ingests data from PDF and Excel files located in the `data/` directory.
    *   Stores processed data into a ChromaDB vector database.

2.  **Pipeline B: The Planner (The Brain - LLM/RAG)**
    *   Uses an LLM (OpenAI GPT-4o) and RAG (Retrieval-Augmented Generation) to answer questions based on the ingested data.

3.  **Pipeline C: The Logistics Linker (The Muscle - Python/Pandas)**
    *   Analyzes inventory and logistics data using Pandas.

## Setup

1.  **Install Dependencies:**
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    ```

2.  **Environment Variables:**
    *   Copy `.env.example` to `.env`:
        ```bash
        cp .env.example .env
        ```
    *   Add your OpenAI API key to `.env`:
        ```
        OPENAI_API_KEY=your_api_key_here
        ```

3.  **Add Data:**
    *   Place your PDF (menus, invoices) and Excel (inventory) files in the `data/` directory.

## Usage

Run the main application:

```bash
python main.py
```

Follow the on-screen menu to ingest data, ask questions, or run logistics analysis.
