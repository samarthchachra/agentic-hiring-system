from fastapi import FastAPI

from app.api.health import router as health_router
from app.api.create_job_route import router as job_create_router
from app.api.candidate_apply_route import router as candidate_router
from app.api.application_routes import router as application_router
from app.api.discovery_agent_routes import router as candidate_discovery_router
from app.api.candidate_shortlisting_agent_routes import router as shortlisting_agent_router
from app.api.google_auth_route import (
    router as google_auth_router,
)
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="Autonomous Hiring OS"
)

app.include_router(health_router)
app.include_router(job_create_router)
app.include_router(candidate_router)
app.include_router(application_router)
app.include_router(candidate_discovery_router)
app.include_router(shortlisting_agent_router)
app.include_router(google_auth_router)