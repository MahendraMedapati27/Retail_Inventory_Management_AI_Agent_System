from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.templating import Jinja2Templates
from .routers import inventory, analytics, agents
from .config import settings
import logging
import os

# Configure logging
logging.basicConfig(
    level=settings.LOG_LEVEL,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="Retail Inventory AI Agent API",
    description="AI-powered inventory management system with autonomous agents",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
static_dir = os.path.join(os.path.dirname(__file__), "..", "..", "frontend", "static")
if os.path.exists(static_dir):
    app.mount("/static", StaticFiles(directory=static_dir), name="static")

# Templates
templates_dir = os.path.join(os.path.dirname(__file__), "..", "..", "frontend", "templates")
templates = None
if os.path.exists(templates_dir):
    templates = Jinja2Templates(directory=templates_dir)

# Include routers
app.include_router(inventory.router, prefix=f"{settings.API_V1_PREFIX}/inventory", tags=["Inventory"])
app.include_router(analytics.router, prefix=f"{settings.API_V1_PREFIX}/analytics", tags=["Analytics"])
app.include_router(agents.router, prefix=f"{settings.API_V1_PREFIX}/agents", tags=["AI Agents"])

# Frontend routes
@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    """Serve main dashboard page"""
    if templates:
        return templates.TemplateResponse("index.html", {"request": request})
    return HTMLResponse("<h1>Retail Inventory AI Agent System</h1><p>Templates directory not found. Please check configuration.</p>")

@app.get("/inventory", response_class=HTMLResponse)
async def inventory_page(request: Request):
    """Serve inventory management page"""
    if templates:
        return templates.TemplateResponse("inventory.html", {"request": request})
    return HTMLResponse("<h1>Inventory Management</h1>")

@app.get("/forecast", response_class=HTMLResponse)
async def forecast_page(request: Request):
    """Serve demand forecasting page"""
    if templates:
        return templates.TemplateResponse("forecast.html", {"request": request})
    return HTMLResponse("<h1>Demand Forecasting</h1>")

@app.get("/procurement", response_class=HTMLResponse)
async def procurement_page(request: Request):
    """Serve procurement page"""
    if templates:
        return templates.TemplateResponse("procurement.html", {"request": request})
    return HTMLResponse("<h1>Procurement</h1>")

@app.get("/logistics", response_class=HTMLResponse)
async def logistics_page(request: Request):
    """Serve logistics page"""
    if templates:
        return templates.TemplateResponse("logistics.html", {"request": request})
    return HTMLResponse("<h1>Logistics</h1>")

@app.get("/api")
async def api_root():
    return {
        "message": "Retail Inventory AI Agent System",
        "version": "1.0.0",
        "status": "operational",
        "endpoints": {
            "inventory": f"{settings.API_V1_PREFIX}/inventory",
            "analytics": f"{settings.API_V1_PREFIX}/analytics",
            "agents": f"{settings.API_V1_PREFIX}/agents"
        }
    }

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

