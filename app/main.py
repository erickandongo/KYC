from fastapi import FastAPI
from app.routes import (
    client_router,
    client_user_router,
    kyc_submission_router,
    user_claim_router,
    verification_review_router,
    kyc_document_router
)

# Note: Database tables are now managed through Alembic migrations
# Run: alembic upgrade head

app = FastAPI(
    title="KYC Management API",
    description="API for managing KYC (Know Your Customer) submissions and verifications",
    version="1.0.0"
)

# Include all routers
app.include_router(client_router)
app.include_router(client_user_router)
app.include_router(kyc_submission_router)
app.include_router(user_claim_router)
app.include_router(verification_review_router)
app.include_router(kyc_document_router)


@app.get("/")
async def home():
    return {
        "message": "KYC Management API is running",
        "docs": "/docs",
        "version": "1.0.0"
    }