# VolleyBot System Architecture & Flow

## 1. Overview
**VolleyBot** is a domain-specific Retrieval-Augmented Generation (RAG) chatbot built exclusively for **Indoor and Beach Volleyball**. It combines lexical TF-IDF retrieval over a curated volleyball Q&A dataset with Google Gemini (`gemini-2.5-flash`) to deliver accurate answers while enforcing strict domain boundaries and injury/safety guardrails.

## 2. Modular Repository Structure
- `data/`: Custom curated volleyball Q&A dataset (`Volleyball_kb.csv`) and FIVB/USAV rulebook source notes (`Volleyball_Knowledge_Base_Source.md`).
- `src/`: Core backend logic (`chatbot.py`) handling TF-IDF vectorization, cosine similarity ranking, safety/domain guardrails, and Gemini API calls.
- `app/`: Streamlit frontend chat interfaces (`main.py` connected to backend; `app_ui.py` sidebar & context-expander layout).
- `tests/`: Automated verification scripts (`test_bot.py`) validating dataset integrity, in-domain accuracy, and out-of-domain guardrails.
- `docs/`: Architecture documentation and UI/GitHub evidence screenshots.

## 3. System Flow Diagram

```mermaid
flowchart TD
    A[User Enters Query in Streamlit UI] --> B{Is Input Valid / Non-Empty?}
    B -- No --> C[Display Input Warning]
    B -- Yes --> D[Check Medical / Injury Safety Guardrail]
    D -- Injury Query --> E[Return Safe Medical Disclaimer]
    D -- Safe Query --> F[TF-IDF Retriever searches data/Volleyball_kb.csv]
    F --> G[Select Top-K Q&A Matches via Cosine Similarity]
    G --> H[Build Prompt: System Guardrails + Retrieved Context + Chat History + Query]
    H --> I[Call Google Gemini API: gemini-2.5-flash]
    I --> J{Is Query Within Volleyball Domain?}
    J -- Yes --> K[Generate Grounded Volleyball Answer]
    J -- No --> L[Generate Polite Domain Refusal]
    K --> M[Render Response in Streamlit Chat UI]
    L --> M
    E --> M
