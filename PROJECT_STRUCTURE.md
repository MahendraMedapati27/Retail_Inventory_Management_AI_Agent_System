# 📁 Project Structure

This document outlines the complete structure of the Retail Inventory Management AI Agent System.

## Directory Tree

```
Retail_Inventory_Management_AI_Agent_System/
│
├── backend/                          # Backend application
│   ├── app/                          # Main application package
│   │   ├── __init__.py              # Package initialization
│   │   ├── main.py                  # FastAPI application entry point
│   │   ├── config.py                # Configuration settings (Pydantic)
│   │   │
│   │   ├── agents/                  # AI Agent implementations
│   │   │   ├── __init__.py
│   │   │   ├── supervisor.py        # Supervisor agent (LangGraph)
│   │   │   ├── demand_forecaster.py # Demand forecasting agent
│   │   │   ├── inventory_optimizer.py # Inventory optimization agent
│   │   │   ├── procurement_agent.py # Procurement automation agent
│   │   │   └── logistics_router.py  # Logistics routing agent
│   │   │
│   │   ├── database/                # Database clients
│   │   │   ├── __init__.py
│   │   │   ├── supabase_client.py   # Supabase PostgreSQL client
│   │   │   └── pinecone_client.py   # Pinecone vector DB client
│   │   │
│   │   ├── models/                  # Pydantic models
│   │   │   ├── __init__.py
│   │   │   └── schemas.py           # Data models and schemas
│   │   │
│   │   ├── routers/                 # API route handlers
│   │   │   ├── __init__.py
│   │   │   ├── inventory.py        # Inventory endpoints
│   │   │   ├── analytics.py        # Analytics endpoints
│   │   │   └── agents.py           # AI agent endpoints
│   │   │
│   │   └── tools/                    # Utility functions
│   │       ├── __init__.py
│   │       ├── analytics_tools.py   # KPI calculations, ABC analysis
│   │       ├── forecasting_tools.py # ML forecasting algorithms
│   │       └── optimization_tools.py # EOQ, safety stock calculations
│   │
│   ├── requirements.txt             # Python dependencies
│   └── .env                          # Environment variables (create from .env.example)
│
├── frontend/                         # Frontend application
│   ├── templates/                   # HTML templates (Jinja2)
│   │   ├── base.html                # Base template
│   │   ├── index.html               # Dashboard page
│   │   ├── inventory.html           # Inventory management page
│   │   ├── forecast.html            # Demand forecasting page
│   │   ├── procurement.html         # Procurement page
│   │   └── logistics.html           # Logistics page
│   │
│   └── static/                       # Static assets
│       ├── css/
│       │   └── styles.css           # Main stylesheet (modern, professional)
│       ├── js/
│       │   └── scripts.js           # JavaScript functionality
│       └── images/                   # Image assets
│
├── scripts/                          # Utility scripts
│   ├── init_database.py              # Database schema initialization
│   └── seed_data.py                 # Sample data seeding
│
├── tests/                            # Test files
│   ├── test_agents.py               # Agent tests
│   └── test_api.py                  # API endpoint tests
│
├── .gitignore                        # Git ignore rules
├── README.md                         # Main documentation
├── SETUP.md                          # Setup guide
└── PROJECT_STRUCTURE.md              # This file

```

## Key Components

### Backend (FastAPI)

1. **Main Application** (`app/main.py`)
   - FastAPI app initialization
   - CORS configuration
   - Static file serving
   - Template rendering
   - Route registration

2. **Agents** (`app/agents/`)
   - Supervisor: Routes queries to appropriate agents
   - Demand Forecaster: ML-based demand prediction
   - Inventory Optimizer: EOQ and stock level optimization
   - Procurement Agent: Automated purchase order generation
   - Logistics Router: Route optimization

3. **Database Clients** (`app/database/`)
   - Supabase: PostgreSQL operations
   - Pinecone: Vector embeddings and semantic search

4. **Routers** (`app/routers/`)
   - RESTful API endpoints
   - Inventory CRUD operations
   - Analytics and KPI endpoints
   - AI agent interaction endpoints

5. **Tools** (`app/tools/`)
   - Analytics calculations (KPI, ABC analysis)
   - Forecasting algorithms (time series, ML)
   - Optimization algorithms (EOQ, safety stock)

### Frontend (HTML/CSS/JS)

1. **Templates** (`frontend/templates/`)
   - Jinja2 templates for server-side rendering
   - Base template with navigation
   - Page-specific templates

2. **Static Assets** (`frontend/static/`)
   - Modern CSS with CSS variables
   - Responsive design
   - JavaScript for API interactions
   - Chart.js integration for visualizations

### Scripts

1. **Database Initialization** (`scripts/init_database.py`)
   - Generates SQL schema
   - Prints instructions for Supabase

2. **Data Seeding** (`scripts/seed_data.py`)
   - Creates sample products
   - Generates sales history
   - Populates inventory data

## Technology Stack

### Backend
- **FastAPI**: Modern Python web framework
- **LangGraph**: Multi-agent orchestration
- **LangChain**: LLM integration
- **Groq**: Fast LLM inference
- **Pydantic**: Data validation
- **Supabase**: PostgreSQL database
- **Pinecone**: Vector database
- **Pandas/NumPy**: Data processing
- **Scikit-learn**: Machine learning

### Frontend
- **HTML5**: Structure
- **CSS3**: Modern styling with variables
- **JavaScript (ES6+)**: Client-side logic
- **Chart.js**: Data visualization
- **Font Awesome**: Icons
- **Jinja2**: Template engine

## API Endpoints

### Inventory
- `GET /api/v1/inventory/products` - List all products
- `GET /api/v1/inventory/products/{id}` - Get product details
- `PUT /api/v1/inventory/products/{id}/stock` - Update stock
- `GET /api/v1/inventory/low-stock` - Get low stock alerts

### Analytics
- `GET /api/v1/analytics/kpis` - Key performance indicators
- `GET /api/v1/analytics/abc-analysis` - ABC analysis
- `GET /api/v1/analytics/turnover` - Inventory turnover
- `GET /api/v1/analytics/sales-history` - Sales history

### AI Agents
- `POST /api/v1/agents/query` - General AI agent query
- `POST /api/v1/agents/forecast` - Demand forecast
- `POST /api/v1/agents/optimize` - Inventory optimization
- `POST /api/v1/agents/procure` - Procurement automation
- `POST /api/v1/agents/route` - Logistics optimization

## Frontend Routes

- `/` - Dashboard
- `/inventory` - Inventory management
- `/forecast` - Demand forecasting
- `/procurement` - Procurement automation
- `/logistics` - Logistics optimization

## Database Schema

### Tables
- `products` - Product catalog
- `inventory` - Current inventory levels
- `sales_history` - Historical sales data
- `suppliers` - Supplier information
- `purchase_orders` - Purchase order tracking
- `demand_forecasts` - Forecast data storage

## Configuration

Environment variables in `backend/.env`:
- `GROQ_API_KEY` - Groq API key
- `PINECONE_API_KEY` - Pinecone API key
- `SUPABASE_URL` - Supabase project URL
- `SUPABASE_KEY` - Supabase API key
- `ENVIRONMENT` - Development/Production
- `LOG_LEVEL` - Logging level

## File Count Summary

- **Backend Python files**: ~20
- **Frontend templates**: 6
- **Frontend static files**: 2 (CSS, JS)
- **Scripts**: 2
- **Tests**: 2
- **Documentation**: 4 files

Total: ~36 files

## Next Steps

1. Follow `SETUP.md` to configure and run
2. Initialize database with `scripts/init_database.py`
3. Seed data with `scripts/seed_data.py`
4. Start server: `uvicorn app.main:app --reload`
5. Access at http://localhost:8000

