from fastapi import FastAPI
from app.database import engine, base
from app.models import Client, ClientUser, KYCSubmission, KYCDocument, UserClaim, VerificationReview
from .config import DATABASE_URL

app = FastAPI()

base.metadata.create_all(bind=engine)

@app.get("/")
async def home():
    return {"message": DATABASE_URL}