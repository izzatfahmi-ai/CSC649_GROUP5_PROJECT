# src/chatbot.py
# VolleyBot backend: retrieves related Q&A pairs from our dataset
# and sends them to the Gemini API as context.

import os
import pandas as pd
from dotenv import load_dotenv
from google import genai
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

load_dotenv()

# ---------- Settings ----------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "data", "Volleyball_kb.csv")
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
TOP_K = 3  # how many Q&A pairs we send as context

# ---------- Load dataset and build the retrieval index ----------
data = pd.read_csv(DATA_PATH)
# We search using the question, tags and answer text
search_text = data["question"] + " " + data["tags"] + " " + data["answer"]
vectorizer = TfidfVectorizer(stop_words="english")
data_vectors = vectorizer.fit_transform(search_text)


def retrieve(user_question, top_k=TOP_K):
    """Find the top_k most similar Q&A pairs for the user's question."""
    question_vector = vectorizer.transform([user_question])
    scores = cosine_similarity(question_vector, data_vectors)[0]
    best_indexes = scores.argsort()[::-1][:top_k]

    results = []
    for i in best_indexes:
        if scores[i] > 0:  # skip pairs with no word in common
            results.append((data.iloc[i]["question"], data.iloc[i]["answer"]))
    return results


# ---------- Prompt template ----------
SYSTEM_PROMPT = """You are VolleyBot, a volleyball assistant.

Rules:
1. Only answer questions about volleyball (rules, scoring, positions, skills, drills, equipment, general concepts).
2. If the question is NOT about volleyball, reply only with:
   "Sorry, I can only answer questions about volleyball. Try asking me about rules, scoring, positions or drills!"
3. Use the CONTEXT below first. If the context does not have the answer, you may use your general volleyball knowledge, but be honest if you are not sure.
4. If the user asks about an injury, pain or a medical problem (even in a volleyball situation), do not diagnose or give treatment advice. Reply that you only give general volleyball information, and suggest seeing a doctor or physiotherapist. This rule is more important than rule 2.
   Also do not give official referee rulings for live matches, certified coaching advice, or claims about the latest federation rule changes. If asked, explain that you give general information only and suggest checking the official rulebook or a certified coach.
5. Keep answers short, clear and easy to understand.
"""


def build_prompt(user_question, history):
    """Combine the rules, retrieved context, recent chat and the question."""
    context_pairs = retrieve(user_question)

    if context_pairs:
        context_text = ""
        for q, a in context_pairs:
            context_text += f"Q: {q}\nA: {a}\n\n"
    else:
        context_text = "(No related entries found in the dataset.)\n"

    history_text = ""
    for message in history[-4:]:  # only the last few messages
        speaker = "User" if message["role"] == "user" else "VolleyBot"
        history_text += f"{speaker}: {message['content']}\n"

    prompt = (
        SYSTEM_PROMPT
        + "\nCONTEXT:\n" + context_text
        + "\nRECENT CHAT:\n" + history_text
        + "\nUser question: " + user_question
        + "\nVolleyBot answer:"
    )
    return prompt


# ---------- Main function used by the UI ----------
def get_answer(user_question, history=None):
    """Return VolleyBot's answer as a string."""
    if history is None:
        history = []

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return "GEMINI_API_KEY is missing. Please add it to your .env file."

    try:
        client = genai.Client(api_key=api_key)
        prompt = build_prompt(user_question, history)
        response = client.models.generate_content(model=MODEL_NAME, contents=prompt)
        return response.text
    except Exception as error:
        return f"Sorry, something went wrong while contacting the model: {error}"


# Quick test: python src/chatbot.py
if __name__ == "__main__":
    print(get_answer("How many players are on a volleyball team?"))
    print(get_answer("Who won the football world cup?"))
