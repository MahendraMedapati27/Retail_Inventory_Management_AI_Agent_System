# 🚀 How to Run the Application

Follow these steps to get the Retail Inventory Management AI Agent System running.

## Step 1: Install Dependencies

Open a terminal in the project root directory and run:

```bash
cd backend
pip install -r requirements.txt
```

This will install all Python dependencies including FastAPI, LangChain, Groq, Supabase, Pinecone, etc.

## Step 2: Setup API Keys

Before running, you need to configure your API keys. Create a file `backend/.env` with the following content:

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

**Where to get API keys:**
- **Groq**: https://console.groq.com (Sign up → API Keys)
- **Pinecone**: https://www.pinecone.io (Sign up → API Keys)
- **Supabase**: https://supabase.com (Create project → Settings → API)

> ⚠️ **Note**: The application will still run without API keys, but AI agent features won't work. You can test the basic UI without them initially.

## Step 3: Initialize Database (Optional but Recommended)

### 3.1 Generate SQL Schema

```bash
# From project root directory
python scripts/init_database.py
```

This will print SQL statements. Copy the SQL output.

### 3.2 Execute SQL in Supabase

1. Go to your Supabase project dashboard
2. Click on "SQL Editor" in the sidebar
3. Click "New Query"
4. Paste the SQL from step 3.1
5. Click "Run" (or press Ctrl+Enter)

### 3.3 Seed Sample Data

```bash
python scripts/seed_data.py
```

This creates sample products, suppliers, sales history, and inventory records.

> ⚠️ **Note**: If you skip database setup, the UI will still work but show "No data" messages. The API will return empty arrays instead of errors.

## Step 4: Run the Application

### Option A: Using uvicorn directly

```bash
# From project root directory
cd backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Option B: Using Python module

```bash
# From project root directory
cd backend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Option C: Running main.py directly

```bash
# From project root directory
cd backend
python app/main.py
```

You should see output like:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

## Step 5: Access the Application

Open your web browser and navigate to:

- **🏠 Main Dashboard**: http://localhost:8000
- **📦 Inventory**: http://localhost:8000/inventory
- **📈 Forecast**: http://localhost:8000/forecast
- **🛒 Procurement**: http://localhost:8000/procurement
- **🚚 Logistics**: http://localhost:8000/logistics
- **📚 API Documentation**: http://localhost:8000/docs
- **❤️ Health Check**: http://localhost:8000/health

## Quick Start (Minimal Setup)

If you just want to see the UI without full setup:

```bash
# 1. Install dependencies
cd backend
pip install -r requirements.txt

# 2. Run the server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Then visit http://localhost:8000 - the UI will load but show "No data" or "Loading..." messages since the database isn't initialized yet.

## Troubleshooting

### Issue: "ModuleNotFoundError" or import errors

**Solution**: Make sure you installed dependencies:
```bash
cd backend
pip install -r requirements.txt
```

### Issue: Port 8000 already in use

**Solution**: Use a different port:
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8001
```
Then access at http://localhost:8001

### Issue: "Templates directory not found"

**Solution**: Make sure you're running from the project root and the `frontend/templates` directory exists. The paths are relative to the backend directory.

### Issue: Database connection errors

**Solution**: 
1. Verify your Supabase credentials in `backend/.env`
2. Ensure the database schema has been initialized (see Step 3)
3. Check that your Supabase project is active

### Issue: API calls return errors

**Solution**: 
- Check that API keys are correctly set in `backend/.env`
- Verify keys are valid and have sufficient credits/quota
- Check the terminal for error messages

### Issue: Frontend not loading CSS/JS

**Solution**: 
- Verify `frontend/static` directory exists
- Check browser console for 404 errors
- Clear browser cache and reload

## Running in Production

For production deployment:

1. Set `ENVIRONMENT=production` in `.env`
2. Use a production WSGI server:
   ```bash
   pip install gunicorn
   gunicorn app.main:app --workers 4 --bind 0.0.0.0:8000
   ```
3. Configure proper CORS settings
4. Use environment variables (not `.env` file) for secrets
5. Set up HTTPS with a reverse proxy (nginx)

## Development Mode

For development with auto-reload (automatically restarts on code changes):

```bash
cd backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The `--reload` flag enables auto-reload during development.

## Next Steps

Once the application is running:

1. **Explore the Dashboard**: See KPIs and overview at http://localhost:8000
2. **Try AI Chat**: Use the chat interface at the bottom of the dashboard
3. **Generate Forecasts**: Go to `/forecast` and ask about demand predictions
4. **Manage Inventory**: View and update products at `/inventory`
5. **Automate Procurement**: Test automated purchase orders at `/procurement`
6. **Optimize Logistics**: Check route optimization at `/logistics`

## Need Help?

- Check `README.md` for detailed documentation
- Review `SETUP.md` for setup instructions
- See `PROJECT_STRUCTURE.md` for architecture details
- Check terminal output for error messages
- Verify all API keys are correctly configured

Happy coding! 🎉

