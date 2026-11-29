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

    [User Enters Query in Streamlit UI]
                    │
                    ▼
       {Is Input Valid / Non-Empty?} ── No ──▶ [Display Input Warning]
                    │ Yes
                    ▼
    {Medical / Injury Safety Check?} ── Yes ──▶ [Return Safe Medical Disclaimer]
                    │ No
                    ▼
    [TF-IDF Retriever searches data/Volleyball_kb.csv]
                    │
                    ▼
    [Select Top-K Q&A Matches via Cosine Similarity]
                    │
                    ▼
    [Build Prompt: Guardrails + Retrieved Context + History + Query]
                    │
                    ▼
    [Call Google Gemini API: gemini-2.5-flash]
                    │
                    ▼
      {Within Volleyball Domain?} ── No ──▶ [Generate Polite Domain Refusal]
                    │ Yes
                    ▼
    [Generate Grounded Volleyball Answer & Render in Streamlit UI]

## 4. Model & Retrieval Configuration
- **LLM Model:** `gemini-2.5-flash` (via `google-genai` SDK)
- **Retriever:** `TfidfVectorizer(stop_words="english")` + Cosine Similarity over `data/Volleyball_kb.csv`
- **Guardrail Policy:** Strictly restricted to volleyball rules, court dimensions, scoring, rotations, positions, fouls, and tactics; declines non-volleyball queries and provides a safety disclaimer for medical/injury questions.
