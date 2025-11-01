# ⚡ Quick Start Guide

Get the application running in 3 simple steps!

## Prerequisites
- Python 3.10 or higher
- pip (Python package manager)

## Step 1: Install Dependencies

```powershell
# Open PowerShell in the project directory
cd backend
pip install -r requirements.txt
```

**Or if you prefer Command Prompt:**
```cmd
cd backend
pip install -r requirements.txt
```

## Step 2: Create Environment File (Optional)

Create `backend/.env` file with your API keys. **You can skip this step to test the UI first** - it will work but AI features won't be available.

Create a file `backend/.env`:
```
GROQ_API_KEY=your_key_here
PINECONE_API_KEY=your_key_here
SUPABASE_URL=your_url_here
SUPABASE_KEY=your_key_here
PINECONE_ENVIRONMENT=us-east-1
PINECONE_INDEX_NAME=retail-inventory
GROQ_MODEL=llama-3.3-70b-versatile
ENVIRONMENT=development
LOG_LEVEL=INFO
```

## Step 3: Run the Application

```powershell
# Make sure you're in the backend directory
cd backend

# Start the server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

**Or using Python:**
```powershell
cd backend
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

## Step 4: Open in Browser

Open your web browser and go to:
**http://localhost:8000**

You should see the dashboard! 🎉

## That's It!

The application is now running. You can:
- Navigate between pages using the top menu
- Test the UI (even without API keys)
- See the modern dashboard interface

## Next Steps (Optional)

### To enable AI features:
1. Get API keys from Groq, Pinecone, and Supabase
2. Add them to `backend/.env`
3. Restart the server

### To populate with sample data:
1. Run `python scripts/init_database.py` to get SQL schema
2. Execute SQL in Supabase SQL Editor
3. Run `python scripts/seed_data.py` to add sample data

## Troubleshooting

**Port already in use?**
```powershell
# Use a different port
uvicorn app.main:app --reload --port 8001
```

**Module not found?**
```powershell
# Make sure dependencies are installed
pip install -r backend/requirements.txt
```

**Can't find app.main?**
```powershell
# Make sure you're in the backend directory
cd backend
# Then run
uvicorn app.main:app --reload
```

## Full Documentation

- See `RUN.md` for detailed instructions
- See `SETUP.md` for complete setup guide
- See `README.md` for full documentation

Happy coding! 🚀

