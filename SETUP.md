# 🚀 Quick Setup Guide

This guide will help you set up and run the Retail Inventory Management AI Agent System.

## Step 1: Prerequisites

Ensure you have:
- Python 3.10 or higher
- pip (Python package manager)
- Git (optional, for cloning)

## Step 2: Install Python Dependencies

```bash
# Navigate to backend directory
cd backend

# Install all required packages
pip install -r requirements.txt

# Return to root
cd ..
```

## Step 3: Setup API Accounts

### Groq API (for AI agents)
1. Go to https://console.groq.com
2. Sign up or log in
3. Create an API key
4. Copy the API key

### Pinecone (for vector database)
1. Go to https://www.pinecone.io
2. Sign up for a free account
3. Create a new index (name: `retail-inventory`, dimension: `384`, metric: `cosine`)
4. Copy your API key

### Supabase (for PostgreSQL database)
1. Go to https://supabase.com
2. Sign up for a free account
3. Create a new project
4. Go to Settings > API
5. Copy your Project URL and anon/public key

## Step 4: Configure Environment Variables

Create a file `backend/.env` with the following content:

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

Replace all `your_*_here` placeholders with your actual API keys and credentials.

## Step 5: Initialize Database

### 5.1 Generate SQL Schema

```bash
python scripts/init_database.py
```

This will print the SQL schema. Copy the SQL output.

### 5.2 Execute SQL in Supabase

1. Open your Supabase project dashboard
2. Navigate to SQL Editor
3. Click "New Query"
4. Paste the SQL schema from step 5.1
5. Click "Run" to execute

### 5.3 Seed Sample Data

```bash
python scripts/seed_data.py
```

This will populate your database with sample products, suppliers, sales history, and inventory records.

## Step 6: Run the Application

```bash
# From the project root directory
cd backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The application will start on http://localhost:8000

## Step 7: Access the Application

Open your browser and navigate to:
- **Main Dashboard**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health
- **API Root**: http://localhost:8000/api

## Troubleshooting

### Issue: ModuleNotFoundError
**Solution**: Ensure you've installed all dependencies:
```bash
pip install -r backend/requirements.txt
```

### Issue: Database Connection Error
**Solution**: 
- Verify your Supabase credentials in `backend/.env`
- Ensure the database schema has been initialized
- Check that Supabase project is active

### Issue: Pinecone Index Not Found
**Solution**:
- Create the index in Pinecone dashboard
- Ensure index name matches `PINECONE_INDEX_NAME` in `.env`
- Index dimension must be `384` for the embedding model used

### Issue: Groq API Error
**Solution**:
- Verify your API key is correct
- Check Groq API rate limits
- Ensure you have sufficient credits

### Issue: Frontend Not Loading
**Solution**:
- Verify `frontend/static` and `frontend/templates` directories exist
- Check that FastAPI is running on port 8000
- Clear browser cache and reload

## Next Steps

1. **Explore the Dashboard**: Navigate to http://localhost:8000 to see your inventory overview
2. **Try AI Agents**: Use the chat interface to interact with AI agents
3. **Generate Forecasts**: Test demand forecasting on the Forecast page
4. **Automate Procurement**: Try automated purchase order generation
5. **Optimize Logistics**: Test route optimization features

## Development

To run in development mode with auto-reload:

```bash
cd backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Production Deployment

For production deployment:
1. Set `ENVIRONMENT=production` in `.env`
2. Use a production WSGI server like Gunicorn
3. Configure proper CORS settings
4. Set up HTTPS
5. Use environment variables for secrets (not `.env` file)

## Support

If you encounter issues:
1. Check the README.md for detailed documentation
2. Review error logs in the terminal
3. Verify all API keys are correct
4. Ensure database schema is initialized
5. Open an issue on GitHub

Happy coding! 🎉

