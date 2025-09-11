# Docent AI - Art Expert System

A sophisticated AI-powered art analysis system featuring specialized curator and critic agents that provide expert insights on artworks from the Metropolitan Museum of Art collection.

## 🎨 Features

- **Met Museum Integration**: Browse and analyze artworks from the Met's extensive collection
- **AI Art Experts**: Specialized curator and critic agents with distinct expertise
- **Interactive Frontend**: Modern React interface for exploring art and getting expert insights
- **Real-time Analysis**: Ask questions and get immediate expert responses about any artwork

## 🚀 Quick Start

### Prerequisites
- Node.js 18+ and npm 9+
- Python 3.9+
- OpenAI API key (optional, works with mock responses)

### Installation & Setup

1. **Clone and install dependencies:**
```bash
git clone <repository-url>
cd docent
npm run setup
```

2. **Configure environment (optional):**
```bash
cd packages/backend
cp .env.sample .env
# Edit .env and add your OpenAI API key
```

3. **Start the application:**
```bash
# Start both frontend and backend
npm run dev

# Or start individually:
npm run dev:frontend  # React app on http://localhost:3000
npm run dev:backend   # FastAPI server on http://localhost:8000
```

## 📁 Project Structure

```
docent/
├── packages/
│   ├── frontend/          # React TypeScript app
│   │   ├── src/
│   │   │   ├── components/    # React components
│   │   │   ├── styles/        # CSS modules
│   │   │   ├── services/      # API service layer
│   │   │   └── types/         # TypeScript definitions
│   │   └── package.json
│   ├── backend/           # Python FastAPI server
│   │   ├── agent_bios/        # AI agent definitions
│   │   ├── adapters/          # External service adapters
│   │   ├── server.py          # FastAPI application
│   │   └── requirements.txt
│   └── shared/            # Shared utilities (future)
├── package.json           # Root package.json with workspaces
└── README.md
```

## 🎯 Usage

1. **Browse Artworks**: Select a museum department to view paintings
2. **Explore Details**: Each painting card shows title, artist, date, and medium
3. **Ask Experts**: Click "Ask Curator" or "Ask Critic" to get expert analysis
4. **Custom Questions**: Modify the default questions or ask your own
5. **Expert Responses**: Get detailed, structured responses from AI experts

## 📡 API Endpoints

### Met Museum Integration
- `GET /met/departments` - Get all museum departments
- `GET /met/paintings` - Get paintings with filters (department, limit, has_images)
- `GET /met/artwork/{object_id}` - Get detailed artwork information
- `POST /met/ask-agent` - Ask curator or critic about an artwork

### Artwork Submission (Legacy)
- `POST /artwork/submit` - Submit artwork for expert analysis

## 🎯 Core Capabilities

- **Curatorial Expertise**: Museum curator agents provide exhibition planning, educational content development, and institutional perspective
- **Critical Evaluation**: Art critic agents deliver sophisticated aesthetic analysis, cultural interpretation, and scholarly critique
- **Real-time Analysis**: Get instant expert insights on any artwork from the Met collection

## 🔧 Development

### Frontend Development
```bash
cd packages/frontend
npm start
```

### Backend Development
```bash
cd packages/backend
python -m uvicorn server:api --reload --port 8000
```

### Available Scripts
- `npm run dev` - Start both frontend and backend
- `npm run dev:frontend` - Start only frontend
- `npm run dev:backend` - Start only backend
- `npm run build` - Build frontend for production
- `npm run test` - Run tests

## 🤖 AI Agents

### Art Curator Agent
- **Expertise**: Museum curation, exhibition planning, educational programming
- **Focus**: Institutional perspective, audience engagement, cultural context
- **Outputs**: Curatorial statements, exhibition concepts, educational materials

### Art Critic Agent
- **Expertise**: Aesthetic analysis, art theory, cultural criticism
- **Focus**: Formal analysis, historical context, critical interpretation
- **Outputs**: Critical essays, aesthetic evaluations, scholarly analysis

## 🌐 Environment Variables

Required in `packages/backend/.env`:
```bash
OPENAI_API_KEY=your_openai_api_key_here
LLM_MODEL=gpt-4o-mini
```

## 🧪 Testing

The system works with or without an OpenAI API key:
- **With API key**: Uses GPT-4o-mini for real AI responses
- **Without API key**: Uses mock responses for development and testing

## 🚀 Deployment

### Frontend
```bash
cd packages/frontend
npm run build
# Deploy the build/ directory to your hosting service
```

### Backend
```bash
cd packages/backend
pip install -r requirements.txt
python -m uvicorn server:api --host 0.0.0.0 --port 8000
```

## 📝 License

This project is licensed under the MIT License.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📞 Support

For questions or issues, please open an issue on GitHub.
