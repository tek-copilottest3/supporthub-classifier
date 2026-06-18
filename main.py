"""
SupportHub Ticket Classifier API
FastAPI application for classifying customer support tickets.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from classifier import classify_ticket
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="SupportHub Ticket Classifier",
    description="AI-powered support ticket classification API",
    version="1.0.0"
)


class TicketRequest(BaseModel):
    """Request model for ticket classification."""
    ticket_text: str
    customer_id: str | None = None


class ClassificationResponse(BaseModel):
    """Response model for ticket classification."""
    category: str
    confidence: float
    reasoning: str
    customer_id: str | None = None


@app.get("/")
async def root():
    """Root endpoint - API information."""
    return {
        "service": "SupportHub Ticket Classifier",
        "version": "1.0.0",
        "status": "operational"
    }


@app.post("/classify", response_model=ClassificationResponse)
async def classify_ticket_endpoint(request: TicketRequest):
    """
    Classify a support ticket into one of four categories:
    - billing: Payment, invoice, subscription issues
    - technical: Bug reports, feature requests, integration issues
    - account: Login, password, account settings
    - general: Everything else

    Args:
        request: TicketRequest with ticket_text and optional customer_id

    Returns:
        ClassificationResponse with category, confidence, and reasoning
    """
    if not request.ticket_text or len(request.ticket_text.strip()) == 0:
        raise HTTPException(status_code=400, detail="ticket_text cannot be empty")

    # TODO: Add input validation (max length, sanitization)
    # TODO: Add rate limiting
    # TODO: Add request logging

    try:
        result = classify_ticket(request.ticket_text)

        return ClassificationResponse(
            category=result["category"],
            confidence=result["confidence"],
            reasoning=result["reasoning"],
            customer_id=request.customer_id
        )
    except Exception as e:
        # TODO: Add structured error logging
        print(f"Classification error: {str(e)}")
        raise HTTPException(status_code=500, detail="Classification failed")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
