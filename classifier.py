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
    import json
    
    system_prompt = """You are a support ticket classifier. Classify tickets into exactly one of these categories:

- billing: Payment, invoice, subscription, refund, pricing, or billing-related issues
- technical: Bug reports, feature requests, integration issues, performance problems, API errors, or technical difficulties
- account: Login, password reset, account settings, profile changes, authentication, or account access issues
- general: Greetings, feedback, unclear requests, or anything that doesn't fit the above categories

Respond ONLY with valid JSON in this exact format:
{
    "category": "one of [billing, technical, account, general]",
    "confidence": 0.95,
    "reasoning": "Brief explanation of why this category was chosen"
}

The confidence should be a float between 0.0 and 1.0."""

    try:
        response = litellm.completion(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Classify this support ticket:\n\n{ticket_text}"}
            ],
            temperature=0.1,
            response_format={"type": "json_object"}
        )
        




        
        # Parse the JSON response
        result = json.loads(response.choices[0].message.content)
        
        # Validate the response structure
        category = result.get("category", "general")
        confidence = float(result.get("confidence", 0.0))
        reasoning = result.get("reasoning", "No reasoning provided")
        
        # Validate category is one of the expected values
        valid_categories = ["billing", "technical", "account", "general"]
        if category not in valid_categories:
            category = "general"
            confidence = 0.0
            reasoning = "Invalid category returned, defaulting to general"
        
        # Ensure confidence is in valid range
        confidence = max(0.0, min(1.0, confidence))
        
        return {
            "category": category,
            "confidence": confidence,
            "reasoning": reasoning
        }
        
    except Exception as e:
        # Handle API errors gracefully with fallback
        return {
            "category": "general",
            "confidence": 0.0,
            "reasoning": f"Error during classification: {str(e)}"
        }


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
