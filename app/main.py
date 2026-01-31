from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .routers import auth, products

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="su3_mart API",
    description="API for su3_mart application",
    version="1.0.0"
)

# CORS Middleware
origins = [
    "http://localhost",
    "http://localhost:3000",
    "http://localhost:8000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(auth.router)
app.include_router(products.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to su3_mart API"}
