"""
Ticket classification logic using LiteLLM with OpenAI GPT-4o.
"""

import os
import litellm
from dotenv import load_dotenv

load_dotenv()

# Ensure OpenAI API key is set
if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OPENAI_API_KEY environment variable must be set")


def classify_ticket(ticket_text: str) -> dict:
    """
    Classify a support ticket into one of four categories using LiteLLM with OpenAI GPT-4o.

    Categories:
    - billing: Payment, invoice, subscription, refund issues
    - technical: Bug reports, feature requests, integration issues, performance problems
    - account: Login, password reset, account settings, profile changes
    - general: Everything else (greetings, feedback, unclear requests)

    Args:
        ticket_text: The customer's support ticket text

    Returns:
        dict with keys:
            - category (str): One of [billing, technical, account, general]
            - confidence (float): 0.0 to 1.0 confidence score
            - reasoning (str): Brief explanation of the classification

    Example:
        >>> result = classify_ticket("I can't log into my account")
        >>> result["category"]
        'account'
    """
    # TODO: Implement this function using LiteLLM
    # Hints:
    # - Use litellm.completion() with model="gpt-4o"
    # - Craft a system prompt that explains the 4 categories
    # - Parse the LLM response to extract category, confidence, reasoning
    # - Handle API errors gracefully (return fallback category="general" with confidence=0.0)
    # - Set temperature=0.1 for more deterministic classification

    pass


# Example usage (for local testing)
if __name__ == "__main__":
    test_tickets = [
        "My credit card was charged twice for the same invoice",
        "The API keeps returning 500 errors when I call /users endpoint",
        "I forgot my password and the reset email isn't arriving",
        "Hello, just wanted to say I love your product!"
    ]

    for ticket in test_tickets:
        print(f"\nTicket: {ticket}")
        result = classify_ticket(ticket)
        print(f"Category: {result['category']} (confidence: {result['confidence']:.2f})")
        print(f"Reasoning: {result['reasoning']}")
