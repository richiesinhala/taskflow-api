from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import users, tasks
from app.database import Base, engine

# ✅ Create all database tables
Base.metadata.create_all(bind=engine)

# ✅ Initialize FastAPI app
app = FastAPI(title="TaskFlow API", version="1.0.0")

# ✅ CORS configuration
# Add all frontends that will call this API
origins = [
    "http://127.0.0.1:5500",                # local static server
    "http://localhost:5500",                # local static server (alt)
    "https://taskflow-api-xnk5.onrender.com",  # (optional) self-origin
    "taskflow-api-richard.netlify.app",  
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://taskflow-api-richard.netlify.app",
        "http://localhost:5500",
        "http://127.0.0.1:5500"
    ],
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
