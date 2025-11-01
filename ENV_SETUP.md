# 🔑 Environment Variables Setup Guide

## Created `.env` File

I've created the `backend/.env` file with all required environment variables.

## 📝 Update Your API Keys

Open `backend/.env` and replace the placeholder values with your actual API keys:

### 1. Groq API Key (for AI agents)
1. Go to https://console.groq.com
2. Sign up or log in
3. Navigate to API Keys
4. Create a new API key
5. Copy the key and replace `your_groq_api_key_here` in `.env`

### 2. Pinecone API Key (for vector database)
1. Go to https://www.pinecone.io
2. Sign up for a free account
3. Create a new index (name: `retail-inventory`, dimension: `384`, metric: `cosine`)
4. Go to API Keys section
5. Copy the API key and replace `your_pinecone_api_key_here` in `.env`

### 3. Supabase Configuration (for PostgreSQL database)
1. Go to https://supabase.com
2. Sign up for a free account
3. Create a new project
4. Go to **Project Settings > API**
5. Copy:
   - **Project URL** → Replace `your_supabase_url_here`
   - **anon/public key** → Replace `your_supabase_anon_key_here`

## 📄 Current .env File Structure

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

## ✅ After Updating .env

1. **Restart the server** if it's running:
   ```powershell
   # Stop the current server (Ctrl+C)
   # Then restart:
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

2. **The app will work without API keys** but AI features won't be available
   - UI will load and display
   - Database connections will be lazy-loaded
   - AI agents will return helpful error messages if keys are missing

## 🚀 Quick Start Without API Keys

You can run the app immediately without API keys:
- The server starts successfully
- The UI loads at http://localhost:8000
- You'll see "No data" or "Loading..." messages
- AI features will show messages about missing API keys

Add API keys later to enable full functionality!

## 🔒 Security Note

- **Never commit `.env` to git** (already in `.gitignore`)
- Keep your API keys secure
- Don't share your `.env` file publicly

## 📍 File Location

The `.env` file is located at:
```
D:\github\Retail_Inventory_Management_AI_Agent_System\backend\.env
```

## Need Help?

- Check `README.md` for detailed setup instructions
- See `SETUP.md` for complete setup guide
- Review `RUN.md` for running instructions

