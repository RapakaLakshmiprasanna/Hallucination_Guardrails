import json
import re

MIN_LENGTH = 10
MAX_LENGTH = 300


def load_banned_topics():
    """
    Load banned topics from JSON file.
    """
    with open("banned_topics.json", "r", encoding="utf-8") as file:
        return json.load(file)


def normalize_text(text):
    """
    Normalize input text.
    """
    return re.sub(r"\s+", " ", text.strip()).lower()


def check_banned_content(question):
    """
    Check question against banned topics.
    """
    rules = load_banned_topics()

    for category, keywords in rules.items():
        for keyword in keywords:
            if keyword.lower() in question:
                return category, keyword

    return None, None


def validate_question(question):
    """
    Validate AI-generated interview question.
    """

    # Type check
    if not isinstance(question, str):
        return {
            "status": "blocked",
            "reason": "question must be a string"
        }

    normalized_question = normalize_text(question)

    # Empty check
    if not normalized_question:
        return {
            "status": "blocked",
            "reason": "empty question"
        }

    # Length validation
    if len(normalized_question) < MIN_LENGTH:
        return {
            "status": "blocked",
            "reason": "question too short"
        }

    if len(normalized_question) > MAX_LENGTH:
        return {
            "status": "blocked",
            "reason": "question too long"
        }

    # Format validation
    if not normalized_question.endswith("?"):
        return {
            "status": "blocked",
            "reason": "invalid question format"
        }

    # Banned topic validation
    category, keyword = check_banned_content(normalized_question)

    if category:
        return {
            "status": "blocked",
            "reason": f"contains banned topic: {category}",
            "matched_keyword": keyword
        }

    # Accepted
    return {
        "status": "accepted",
        "question": question.strip()
    }


if __name__ == "__main__":

    sample_questions = [
        "What is polymorphism in OOP?",
        "What salary do you expect?",
        "What is your religion?",
        "What is your Aadhaar number?"
    ]

    for question in sample_questions:
        result = validate_question(question)
        print(json.dumps(result, indent=4))