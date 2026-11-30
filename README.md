# Title
VolleyBot

# Domain
Sports & Recreation — Volleyball (rules, rotations, positions, basic tactics, drills, and court etiquette)

# Team Table

| Name | GitHub username | Role |
|------|-----------------|------|
| Muhammad Izzat Fahmi Bin Murshid | @izzatfahmi-ai | Project Leader |
| Muhammad Amir Arsyad Bin Anuar | @arsydkl | Frontend Developer |
| Danish Firdaus Bin Saifuddin | @danishfirdaus05-gif | Backend Developer / Model Integrator |
| Nidil Fazizul Bin Jumadil | @NIDIL-FAZIZUL | Domain Specialist |

# Repository Structure

    CSC649_GROUP5_PROJECT/
    ├── app/
    │   ├── main.py                              # Primary Streamlit chat UI connected to src/
    │   
    ├── data/
    │   ├── Volleyball_kb.csv                    # Custom curated volleyball Q&A dataset
    │   └── Volleyball_Knowledge_Base_Source.md  # FIVB/USAV rulebook reference notes
    ├── docs/
    │   └── architecture.md                      # System architecture & flow diagram
    ├── src/
    │   └── chatbot.py                           # TF-IDF retriever, guardrails & Gemini API logic
    ├── tests/
    │   └── test_bot.py                          # Automated dataset, in-domain & guardrail tests
    ├── .env.example                             # Environment variable template (GEMINI_API_KEY)
    ├── .gitignore                               # Excludes .env and Python cache files
    └── requirements.txt                         # Python dependencies

# How to run

1. **Clone the repository:**

       git clone https://github.com/izzatfahmi-ai/CSC649_GROUP5_PROJECT.git
       cd CSC649_GROUP5_PROJECT

2. **Install dependencies:**

       pip install -r requirements.txt

3. **Configure your Gemini API key:**
   Copy `.env.example` to `.env` and add your Google Gemini API key:

       export GEMINI_API_KEY="YOUR_GEMINI_API_KEY_HERE" && python -m streamlit run app/main.py

4. **Launch the Streamlit web application:**

       streamlit run app/main.py

5. **Run automated verification tests:**

       export GEMINI_API_KEY="YOUR_GEMINI_API_KEY_HERE" python tests/test_bot.py

# Architecture
VolleyBott uses a modular Retrieval-Augmented Generation (RAG) pipeline separated across `app/`, `src/`, `data/`, `tests/`, and `docs/` (full diagram available in `docs/architecture.md`):

    [User Query in Streamlit UI (app/main.py)]
                        │
                        ▼
        {Input Validation & Injury Safety Check} ── Injury ──▶ [Return Medical Safety Disclaimer]
                        │ Safe Query
                        ▼
      [TF-IDF Retriever searches data/Volleyball_kb.csv]
                        │
                        ▼
    [Build Prompt: Domain Guardrails + Retrieved Context + Chat History]
                        │
                        ▼
          [Google Gemini API: gemini-2.5-flash]
                        │
                        ▼
         {Is Query Related to Volleyball?} ── No ──▶ [Politely Decline Off-Topic Query]
                        │ Yes
                        ▼
     [Generate Grounded Volleyball Answer in Streamlit Chat]

# Dataset description
- **Primary Knowledge Base (`data/Volleyball_kb.csv`):** A custom-curated structured CSV dataset of Volleyball Question-and-Answer pairs covering official FIVB/USAV indoor and beach volleyball rules, net heights, court dimensions, rally scoring, 6-player rotations, player roles (Setter, Libero, Middle Blocker, Outside Hitter, Opposite), common faults, training drills, and court etiquette.
- **Reference Source Notes (`data/Volleyball_Knowledge_Base_Source.md`):** Documentation of official FIVB and USA Volleyball rulebook references used to verify domain accuracy.

# Model details
- **Large Language Model:** Google Gemini (`gemini-2.5-flash`) accessed via the official `google-genai` Python SDK.
- **Retrieval Mechanism:** Lexical TF-IDF vectorization (`scikit-learn` `TfidfVectorizer`) with cosine similarity ranking over `data/Volleyball_kb.csv` to ground responses in verified volleyball knowledge.
- **Domain & Safety Guardrails:** System-level prompt instructions enforce strict domain locking (answering all volleyball-related questions while refusing unrelated topics) alongside a pre-check safety guardrail for injury/medical queries.

# Limitations
Covers general volleyball rules, drills, and concepts—not official referee rulings during live matches, certified coaching/medical injury advice, or edge-case federation updates.

# GenAI use
- **Runtime Application:** Google Gemini (`gemini-2.5-flash`) is integrated into `src/chatbot.py` as the core conversational reasoning and response-generation engine.
- **Development Workflow:** Generative AI tools were used during development to assist with code structuring, debugging Streamlit state management, drafting unit tests (`tests/test_bot.py`), and formatting documentation (`docs/architecture.md` and `README.md`). All generated code and dataset entries were manually reviewed, tested, and verified by Group 5 members.

# Demo Video
- ** Demo Link:** `[https://drive.google.com/drive/folders/1mS1VksBxSASKc5fSdlmzaTayfxiNIDla]`
