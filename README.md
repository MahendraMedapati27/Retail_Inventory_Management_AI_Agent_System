# 🏪 Retail Inventory Management AI Agent System

An autonomous AI-powered inventory management system using multi-agent architecture to solve retail supply chain challenges.

## 🌟 Features

- **Multi-Agent System**: Specialized AI agents for different tasks
  - Demand Forecasting Agent
  - Inventory Optimization Agent
  - Automated Procurement Agent
  - Logistics Routing Agent
  - Supervisor Agent for orchestration

- **Technologies**
  - **AI**: LangGraph + Groq API (Llama 3.3 70B)
  - **Vector DB**: Pinecone for semantic search
  - **Database**: Supabase (PostgreSQL)
  - **Backend**: FastAPI
  - **Frontend**: Modern HTML/CSS/JavaScript with Chart.js

## 🚀 Quick Start

### 1. Prerequisites

```bash
Python 3.10+
pip
```

### 2. Setup Accounts

1. **Groq**: Get API key from https://console.groq.com
2. **Pinecone**: Create free account at https://www.pinecone.io
3. **Supabase**: Create project at https://supabase.com

### 3. Installation

```bash
# Navigate to project directory
cd Retail_Inventory_Management_AI_Agent_System

# Install backend dependencies
cd backend
pip install -r requirements.txt

# Return to root
cd ..
```

### 4. Configuration

Create `backend/.env` file:

```bash
# Groq Configuration
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama-3.3-70b-versatile

# Pinecone Configuration
PINECONE_API_KEY=your_pinecone_api_key_here
PINECONE_ENVIRONMENT=us-east-1
PINECONE_INDEX_NAME=retail-inventory

# Supabase Configuration
SUPABASE_URL=your_supabase_url_here
SUPABASE_KEY=your_supabase_anon_key_here

# Application Configuration
ENVIRONMENT=development
LOG_LEVEL=INFO
```

### 5. Initialize Database

```bash
# Run init script to get SQL schema
python scripts/init_database.py

# Copy the SQL output and run it in Supabase SQL Editor

# Seed with sample data
python scripts/seed_data.py
```

### 6. Run Application

```bash
# From project root directory
cd backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 7. Access

- **Frontend**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **API**: http://localhost:8000/api

## 📊 Architecture

```
User Query
    ↓
Modern HTML/CSS/JS Frontend
    ↓
FastAPI Backend (Port 8000)
    ↓
Supervisor Agent (LangGraph)
    ↓
├── Demand Forecaster Agent
├── Inventory Optimizer Agent
├── Procurement Agent
└── Logistics Router Agent
    ↓
├── Groq API (LLM)
├── Pinecone (Vector Search)
└── Supabase (Data Storage)
```

## 🤖 Agent Capabilities

### Demand Forecaster
- Time series analysis
- Seasonality detection
- Trend prediction
- Confidence intervals

### Inventory Optimizer
- EOQ calculation
- Safety stock optimization
- Reorder point analysis
- ABC analysis

### Procurement Agent
- Automated PO generation
- Supplier selection
- Cost optimization
- Lead time management

### Logistics Router
- Route optimization
- Warehouse allocation
- Delivery scheduling
- Cost minimization

## 📖 API Endpoints

### Inventory
- `GET /api/v1/inventory/products` - List products
- `GET /api/v1/inventory/products/{id}` - Get product
- `PUT /api/v1/inventory/products/{id}/stock` - Update stock
- `GET /api/v1/inventory/low-stock` - Low stock alerts

### Analytics
- `GET /api/v1/analytics/kpis` - Key metrics
- `GET /api/v1/analytics/abc-analysis` - ABC analysis
- `GET /api/v1/analytics/turnover` - Stock turnover
- `GET /api/v1/analytics/sales-history` - Sales history

### AI Agents
- `POST /api/v1/agents/query` - General query
- `POST /api/v1/agents/forecast` - Demand forecast
- `POST /api/v1/agents/optimize` - Inventory optimization
- `POST /api/v1/agents/procure` - Procurement automation
- `POST /api/v1/agents/route` - Logistics routing

## 🎨 Frontend Pages

- **Dashboard** (`/`) - Overview with KPIs and quick actions
- **Inventory** (`/inventory`) - Product management and stock levels
- **Forecast** (`/forecast`) - AI-powered demand forecasting
- **Procurement** (`/procurement`) - Automated purchase order generation
- **Logistics** (`/logistics`) - Route optimization and delivery scheduling

## 🧪 Testing

```bash
# Run tests
pytest tests/

# Run with coverage
pytest --cov=app tests/
```

## 📦 Project Structure

```
Retail_Inventory_Management_AI_Agent_System/
├── backend/
│   ├── app/
│   │   ├── main.py                    # FastAPI server
│   │   ├── config.py                  # Configuration
│   │   ├── database/                  # Database clients
│   │   ├── agents/                    # AI agents
│   │   ├── models/                    # Pydantic models
│   │   ├── tools/                     # Utility tools
│   │   └── routers/                   # API routes
│   ├── requirements.txt
│   └── .env                           # Environment variables
├── frontend/
│   ├── templates/                     # HTML templates
│   └── static/
│       ├── css/                       # Stylesheets
│       └── js/                        # JavaScript
├── scripts/
│   ├── init_database.py               # DB initialization
│   └── seed_data.py                   # Sample data
├── tests/                             # Test files
├── .gitignore
└── README.md
```

## 🔧 Troubleshooting

### Common Issues

1. **Import Errors**: Ensure all dependencies installed
   ```bash
   pip install -r backend/requirements.txt
   ```

2. **API Connection**: Check .env file configuration
   - Verify all API keys are correct
   - Check Supabase URL and key

3. **Database Errors**: Verify Supabase schema created
   - Run `scripts/init_database.py`
   - Execute SQL in Supabase SQL Editor

4. **Agent Timeout**: Groq API rate limits
   - Wait and retry
   - Check API key validity

5. **Frontend not loading**: Check FastAPI static files configuration
   - Ensure frontend/static and frontend/templates directories exist
   - Verify file paths in main.py

## 🚀 Deployment

### Production Considerations

1. **Environment Variables**: Use secure secret management
2. **CORS**: Update CORS settings for production domains
3. **Static Files**: Use CDN for production static assets
4. **Database**: Use connection pooling for Supabase
5. **API Keys**: Rotate keys regularly

## 🤝 Contributing

1. Fork repository
2. Create feature branch
3. Commit changes
4. Push to branch
5. Open pull request

## 📄 License

MIT License

## 🙏 Acknowledgments

- LangChain & LangGraph for multi-agent orchestration
- Groq for fast LLM inference
- Pinecone for vector search capabilities
- Supabase for database infrastructure
- Chart.js for data visualization

## 📧 Support

For issues and questions, open a GitHub issue.

---

**Built with ❤️ for solving retail inventory challenges**

