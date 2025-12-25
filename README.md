## Volunteer-First Shadow Source of Truth

This project is an implementation of a “Shadow Source of Truth” for the CMT Association’s Volunteer-First Operating System.

The goal is to take noisy, human-generated member data, enrich it using AI, and transform it into a clean, structured, queryable database that can support volunteer discovery, matching, and decision-making — without replacing existing systems.

The emphasis of this project is engineering judgment, not just correctness.

## Problem Context:

Member data at volunteer-driven organizations is often:

1. Unstructured (free-text bios, comments).

2. Inconsistent (mixed date formats, missing fields).

3. Continuously evolving.

This system treats raw member data as input, not truth.

It builds a derived “shadow” database that:

Normalizes inconsistent fields,

1. Enriches unstructured text using AI,

2. Explicitly represents uncertainty,

3. Supports flexible querying and ranking.

## Architecture Overview

The system is organized into clear layers:

Raw CSV
->
ETL & Normalization
->
AI Enrichment
->
SQLite Truth Layer
->
Query Interface (Streamlit UI)

Each layer is independent, testable, and designed to evolve.

## Ingest & Normalize (ETL Layer)

What this layer does

1. Loads the raw CSV file

2. Validates required fields

3. Normalizes member names

4. Standardizes dates into ISO format

5. Flags and safely handles invalid records

6. Logs errors instead of failing the pipeline

**Why this matters**

Real-world data is messy.
The pipeline is designed to continue processing even when some rows are bad, mirroring real production ETL behavior.

## AI Enrichment (Brain Layer)

What the AI is used for

The bio_or_comment field is analyzed using a free LLM (Google Gemini) to extract:

1. Member Skills
   Stored as structured, queryable data

2. Persona Classification

   Mentor

   Needs_Guidance

   Passive

   Confidence Score
     Numeric value (0–1)

Represents the system’s certainty in the classification

Important clarification about confidence

Confidence does not evaluate the person.
It represents how reliable the classification is, given the clarity of signals in the text.

This allows the system to:

1. Rank results responsibly.

2. Filter low-certainty classifications.

3. Avoid treating AI output as absolute truth.

Fallback logic is used when AI output is unavailable or unreliable.

### Prompting Strategy

Prompts are narrowly scoped and task-focused. The model is instructed to extract skills, assign a persona classification, and return a confidence score in a structured format. Prompts are stored in configuration files rather than embedded in code, allowing them to be adjusted independently of pipeline logic.


## Persistence & Data Modeling (Truth Layer)

All enriched data is stored in a normalized SQLite database:

volunteer_data.db

Core tables include:

members

skills

member_skills

persona_versions

## Design choices

Many-to-many relationships are normalized

Persona classifications are versioned to allow re-enrichment

Metadata such as ingestion timestamps and processing status are preserved

The database is designed to scale logically, even though SQLite is used for simplicity.

## Query & Ranking Interface

The system provides:

The Streamlit UI is the primary interface used to demonstrate querying and ranking.

The CLI is provided as an optional utility for scripted access.

Supported queries

Users can perform compound queries based on:

Persona classification
Required skills (case-insensitive)

Minimum confidence threshold

Ranking logic
Results are ranked using three criteria:

Skill relevance
Enforced as a filter (irrelevant members are excluded)

Confidence score
Higher confidence classifications are ranked first

Recency
More recently active members are prioritized.

**How to Run**

1. Create a virtual environment
   python -m venv venv
   source venv/bin/activate

2. Install dependencies
   pip install -r requirements.txt

3. Run the pipeline
   python main.py

This will:

process the raw CSV

enrich data using AI

generate data/volunteer_data.db

4. Run the UI
   streamlit run app.py

**Examples on how to query using CLI:**(optional)
   Input:(in terminal) after running the pipeline
    
    python query.py --persona Mentor --skill Python --min-confidence 0.7

   Output:

    1. Rohit Sharma | Mentor | Confidence: 0.8 | Last Active: 2024-06-12

**Examples on how to query in streamlit:**
1. Goal: Find reliable mentors
   Persona → Mentor
   Skill → (leave empty)
   Min Confidence → 0.75
   Result: Only strong mentors, ranked by activity

2. Goal: Find mentors with Python experience
   Persona → Mentor
   Skill → Python
   Min Confidence → 0.6
   Result: Shows AI + skill-based filtering


This ordering reflects realistic volunteer-selection workflows.

This implementation focuses on persona- and skill-based discovery based on available data, while remaining extensible to additional dimensions later.

## Testing & Validation

The pipeline was tested for idempotency, duplicate prevention, AI fallback behavior, and ranking correctness. Re-running ingestion does not duplicate entities, and AI uncertainty is explicitly handled.
The ingestion pipeline was timed on the provided dataset and completed in approximately 22 seconds end-to-end. The runtime is primarily I/O and enrichment-bound rather than CPU-bound, which is expected for an AI-assisted ETL pipeline.

## Design for Change

The system is intentionally built to support evolving requirements:

1. Idempotent enrichment

2. Re-running the pipeline does not create duplicates

3. Versioned AI outputs

4. Persona classifications can be updated over time

5. Config-driven prompts

6. AI prompts are stored in configuration files, not hard-coded

7. Low-confidence handling

8. Classifications below a confidence threshold can be flagged or excluded

These choices reflect the probabilistic nature of AI systems in production.

## Assumptions & Limitations

The dataset does not include location data; therefore, location-based queries are not implemented.

Skill relevance is treated as a binary filter rather than a similarity score.

Confidence scores represent classification certainty, not member quality.

SQLite is used for portability and simplicity.

All design decisions are documented and intentional.

## Why This Design

This project prioritizes:

1. Clarity over complexity

2. Explainability over opaque scoring,

3. Resilience over perfection.

The result is a system that can support real volunteer workflows, adapt to new data.

Author

Shubhankar Deshmukh
