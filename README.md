# AI Data Analyst Agent

An AI-powered data analytics assistant that converts natural language questions into executable Pandas queries and generates insights from structured datasets.

## Overview

This project combines deterministic analytics logic with Large Language Models (LLMs) to create a reliable AI Data Analyst.

Instead of relying entirely on an LLM, the system first uses rule-based intent detection and entity extraction to answer common analytical queries. For more complex questions, it falls back to an LLM-powered query generation module.

## Features

### Rule-Based Analytics Engine

* Intent Detection

  * Count
  * Distinct Count
  * Sum
* Entity Detection

  * Dataset value extraction
  * Automatic mapping of values to columns
* Query Builder

  * Generates executable Pandas queries
  * Supports filtered aggregations

### LLM-Powered Query Generation

* Local LLM integration using Ollama
* Natural language to Pandas code generation
* Automatic metadata injection
* Entity-aware query generation

### Hybrid Architecture

Question → Intent Detection → Entity Detection → Rule Engine → LLM Fallback → Pandas Execution

## Project Structure

```text
AI-Data_Analyst/
│
├── data/
│   └── superstore.csv
│
├── query_to_code.py
├── intent_detector.py
├── entity_detector.py
├── query_builder.py
├── llm_query_builder.py
│
└── README.md
```

## Technologies Used

* Python
* Pandas
* Ollama
* Qwen 2.5 3B
* Natural Language Processing

## Example Queries

```text
How many states are present?

Different number of states present?

Total sales in California

Total profit in Texas

Average discount in California

Top 5 states by sales

Total sales by category
```

## Sample Workflow

User Query:

```text
What are the total sales done in California?
```

Generated Query:

```python
df[df['State']=='California']['Sales'].sum()
```

Output:

```text
457687.63
```

## Current Progress

Completed:

* Dataset loading
* Intent detection
* Entity detection
* Dynamic metadata generation
* Rule-based query builder
* LLM fallback query generation
* Query execution pipeline

Planned:

* Group By analytics
* Top-N analysis
* Visualization generation
* Streamlit dashboard
* Multi-agent workflow
* Automated report generation
* Executive summary generation

## Future Enhancements

* LangGraph-based agent orchestration
* Chart recommendation engine
* Root cause analysis
* Auto-generated business insights
* PDF and PowerPoint report generation

## Author

Sanskriti Jain
Data Scientist | AI Engineer
