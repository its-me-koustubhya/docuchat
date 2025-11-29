from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .database import engine, Base
from .auth.routes import router as auth_router
from .documents.routes import router as documents_router

# Create tables automatically on startup
async def lifespan(app: FastAPI):
    # Startup logic
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables initialized")

    yield  
    
app = FastAPI(
    title="DocuChat API",
    description="Document Q&A with RAG",
    version="1.0.0",
    lifespan=lifespan,
)

# CORS - Allow frontend to call API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],  # React/Vite ports
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Auth routers
app.include_router(auth_router)

# Doc router
app.include_router(documents_router)

@app.get("/")
def root():
    return {
        "message": "DocuChat API is running!",
        "docs": "/docs",
        "health": "/health"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy", "database": "connected"}