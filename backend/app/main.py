from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routers import roast

# Create tables automatically in RDS
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Resume Roaster API")

# Allow your EC2 frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(roast.router)
