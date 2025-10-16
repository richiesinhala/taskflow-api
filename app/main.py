from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import users, tasks
from app.database import Base, engine

# ✅ Create all database tables
Base.metadata.create_all(bind=engine)

# ✅ Initialize FastAPI app
app = FastAPI(title="TaskFlow API", version="1.0.0")

# ✅ Enable CORS for frontend access (HTML, React, etc.)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or specify ["http://127.0.0.1:5500"] if using Live Server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Register routers
app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(tasks.router, prefix="/tasks", tags=["Tasks"])

# ✅ Root endpoint
@app.get("/")
def root():
    return {"message": "Welcome to TaskFlow API - CORS Enabled 🚀"}
