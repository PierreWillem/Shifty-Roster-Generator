from fastapi import FastAPI
from app.api.routers import roster
from app.api.routes import solver as solver_router
from app.api.routes import exceptions as exceptions_router
from app.api.routes import revisions as revisions_router

app = FastAPI(title="OmniRoster Engine v2", version="0.1.0")

app.include_router(roster.router, prefix="/roster", tags=["roster"])
app.include_router(solver_router.router, prefix="/solver", tags=["solver"])
app.include_router(exceptions_router.router, prefix="/exceptions", tags=["exceptions"])
app.include_router(revisions_router.router, prefix="/revisions", tags=["revisions"])


@app.get("/health")
async def health():
    return {"status": "ok"}
