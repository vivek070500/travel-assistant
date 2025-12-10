# 🧳 TravelBuddy - AI-Powered Travel Assistant

A smart travel chatbot that helps you find the best routes between Indian cities using **local LLMs** (no OpenAI API key required!). It handles flight delays/cancellations, suggests alternatives, and compares costs across flights, buses, and trains.

![Python](https://img.shields.io/badge/Python-3.9+-blue)
![Ollama](https://img.shields.io/badge/LLM-Ollama-green)
![Gradio](https://img.shields.io/badge/UI-Gradio-orange)

## ✨ Features

- 🤖 **Local LLM Powered** - Uses Ollama to run Llama 3.2 locally (no API keys needed!)
- ✈️ **Multi-Modal Travel** - Compares flights, buses, and trains
- ⚠️ **Disruption Handling** - Detects delayed/cancelled flights and suggests alternatives
- 🔀 **Connecting Routes** - Finds routes via intermediate cities (e.g., Mumbai → Hyderabad → Bangalore)
- 💰 **Cost Comparison** - Shows cheapest, fastest, and best value options
- 🎨 **Beautiful UI** - Modern, gradient-themed chatbot interface

## 📍 Supported Cities

Mumbai • Delhi • Bangalore • Hyderabad • Chennai • Kolkata • Pune • Goa • Jaipur • Ahmedabad

## 🚀 Quick Start

### 1. Install Ollama

First, install Ollama on your system:

**macOS:**
```bash
brew install ollama
```

**Linux:**
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

**Windows:**
Download from [ollama.ai](https://ollama.ai)

### 2. Pull a Model

```bash
# Start Ollama (keep this running in a terminal)
ollama serve

# In another terminal, pull Llama 3.2 (recommended)
ollama pull llama3.2

# Or use a smaller model for faster responses
ollama pull llama3.2:1b
```

### 3. Set Up the Project

```bash
cd travel-assistant

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 4. Run the Chatbot

```bash
python app.py
```

Open your browser to `http://127.0.0.1:7860` 🎉

## 💬 Example Queries

Try asking TravelBuddy:

- *"How do I travel from Mumbai to Bangalore?"*
- *"What if flights from Mumbai to Bangalore are cancelled?"*
- *"I need the cheapest way to go from Delhi to Hyderabad"*
- *"Compare Mumbai to Bangalore by flight vs bus"*
- *"My flight is delayed. Should I take a bus or go via Hyderabad?"*
- *"What's the fastest way to reach Chennai from Mumbai?"*

## 🏗️ Project Structure

```
travel-assistant/
├── app.py              # Gradio chatbot UI
├── llm_client.py       # Ollama integration & travel assistant logic
├── travel_logic.py     # Route finding & optimization algorithms
├── travel_data.py      # Mock travel data (flights, buses, trains)
├── requirements.txt    # Python dependencies
└── README.md           # You are here!
```

## 🧠 How It Works

1. **User Query** → The chatbot extracts source and destination cities
2. **Travel Analysis** → Fetches all available routes with prices and durations
3. **Disruption Simulation** → Randomly simulates delays/cancellations for realism
4. **Context Building** → Formats travel data as context for the LLM
5. **LLM Response** → Ollama generates intelligent, context-aware recommendations
6. **Display** → Beautiful Gradio interface shows the response

## ⚡ Quick Analysis Mode

Don't want to wait for the LLM? Use the **Quick Analysis** panel on the right side of the UI to get instant route comparisons without AI processing.

## 🔧 Configuration

### Change the LLM Model

Edit `app.py` to use a different model:

```python
assistant = TravelAssistant(model="mistral")  # or llama3.1, codellama, etc.
```

### Available Models

```bash
# List installed models
ollama list

# Pull other models
ollama pull mistral
ollama pull llama3.1
ollama pull gemma2
```

## 📊 Data Notes

- Travel data is **simulated** for demonstration purposes
- Flight disruptions are randomly generated to showcase the alternative route features
- Prices and durations are approximate and based on typical Indian travel costs

## 🐛 Troubleshooting

### "Ollama not running" error

Make sure Ollama is running:
```bash
ollama serve
```

### Slow responses

Try a smaller model:
```bash
ollama pull llama3.2:1b
```

Then update `app.py`:
```python
assistant = TravelAssistant(model="llama3.2:1b")
```

### Port already in use

Change the port in `app.py`:
```python
app.launch(server_port=7861)
```

## 🚀 Future Enhancements

- [ ] Real-time travel API integration (IRCTC, MakeMyTrip)
- [ ] Weather-aware recommendations
- [ ] Multi-day trip planning
- [ ] Price prediction based on booking date
- [ ] Voice input support



