# 🚀 Docent AI Startup Guide

## Quick Start Options

### Option 1: Automatic (if concurrently works)
```bash
npm run dev
```

### Option 2: Manual (Two Terminals)

**Terminal 1 - Backend:**
```bash
cd packages/backend
source venv/bin/activate  # or just: . venv/bin/activate
python -m uvicorn server:api --reload --port 8000
```

**Terminal 2 - Frontend:**
```bash
cd packages/frontend
npm start
```

### Option 3: Using npm scripts
```bash
# Terminal 1
npm run start:backend

# Terminal 2  
npm run start:frontend
```

## First Time Setup

1. **Install dependencies:**
   ```bash
   npm run setup
   ```

2. **Create environment file:**
   ```bash
   cp packages/backend/.env.sample packages/backend/.env
   ```

3. **Edit .env file and add your OpenAI API key:**
   ```bash
   # Edit packages/backend/.env
   OPENAI_API_KEY=your_actual_openai_api_key_here
   ```

## Access Points

- **Frontend**: http://localhost:3000
- **Backend**: http://localhost:8000  
- **API Documentation**: http://localhost:8000/docs

## Troubleshooting

### Node.js Version Issues
If you get syntax errors with concurrently, your Node.js version might be too old. Try:
```bash
node --version  # Should be 14+ for best compatibility
```

### Python Virtual Environment
If the backend fails to start:
```bash
cd packages/backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Frontend Dependencies
If the frontend fails to start:
```bash
cd packages/frontend
npm install
npm start
```

## Testing the Setup

1. **Test Backend API:**
   ```bash
   curl http://localhost:8000/met/departments
   ```

2. **Test Frontend:**
   - Open http://localhost:3000
   - Select a department (e.g., "European Paintings")
   - Click "Refresh Collection"
   - You should see paintings load

3. **Test Agent Integration:**
   - Click "Ask Curator" or "Ask Critic" on any painting
   - Enter a question and submit
   - You should get an AI-generated response

## Environment Variables

Required in `packages/backend/.env`:
```bash
OPENAI_API_KEY=your_openai_api_key_here
LLM_MODEL=gpt-4o-mini
```
