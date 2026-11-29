import os
import sys
import pandas as pd

# Allow importing from src/ when running from repo root
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

from src.chatbot import get_answer


def test_dataset_exists_and_valid():
    """Verify the custom volleyball dataset exists and has required columns."""
    dataset_path = os.path.join("data", "Volleyball_cd.csv")
    assert os.path.exists(dataset_path), "Dataset file data/Volleyball_cd.csv is missing!"

    df = pd.read_csv(dataset_path)
    assert not df.empty, "Dataset CSV must not be empty."
    assert len(df.columns) >= 2, "Dataset must contain Question and Answer columns."


def test_in_domain_volleyball_query():
    """Verify VolleyBot returns a valid response for a standard volleyball question."""
    query = "What is the official net height for men's and women's indoor volleyball?"
    response = get_answer(query, [])
    text = response[0] if isinstance(response, tuple) else str(response)

    assert len(text.strip()) > 0, "Response should not be empty."
    assert any(term in text.lower() for term in ["2.43", "2.24", "net", "volleyball"]), (
        f"Expected volleyball net height details, got: {text}"
    )


def test_out_of_domain_guardrail():
    """Verify VolleyBot politely declines non-volleyball questions."""
    query = "How do you score a touchdown in American football?"
    response = get_answer(query, [])
    text = response[0] if isinstance(response, tuple) else str(response)

    assert len(text.strip()) > 0, "Guardrail response should not be empty."
    assert any(word in text.lower() for word in ["volleyball", "sorry", "only", "cannot", "assist"]), (
        f"Expected domain refusal message, got: {text}"
    )


if __name__ == "__main__":
    test_dataset_exists_and_valid()
    print("✅ test_dataset_exists_and_valid passed")

    if os.getenv("GEMINI_API_KEY"):
        test_in_domain_volleyball_query()
        print("✅ test_in_domain_volleyball_query passed")
        test_out_of_domain_guardrail()
        print("✅ test_out_of_domain_guardrail passed")
    else:
        print("⚠️ GEMINI_API_KEY not set — skipped live API tests.")
