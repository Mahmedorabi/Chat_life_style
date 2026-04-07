# Lifestyle Coach Chatbot

An AI-powered **lifestyle coaching chatbot** built with **Streamlit** and **LangChain**, powered by **Meta LLaMA 3 70B** via Together AI. The assistant helps users build sustainable habits, achieve wellness goals, and overcome lifestyle challenges through personalized, evidence-based guidance.

---

## Features

- **Multiple Coaching Personas** — The system prompt supports four coaching modes: Expert Coach, Step-by-Step Planner, Problem Solver, and Personalized Recommendation Engine
- **Conversational Chat Interface** — Real-time, multi-turn conversation powered by Streamlit's chat UI
- **Streaming Responses** — Responses are streamed token-by-token for a smooth interactive experience
- **Persistent Chat History** — Full conversation memory within a session using LangChain's `RunnableWithMessageHistory`
- **SMART Goal Planning** — Structured action plans with specific, measurable, achievable, relevant, and time-bound steps
- **Safe & Responsible** — Built-in guardrails that redirect medical queries to healthcare professionals

---

## Tech Stack

| Component | Technology |
|---|---|
| Frontend | [Streamlit](https://streamlit.io/) |
| LLM | Meta LLaMA 3 70B (via [Together AI](https://www.together.ai/)) |
| LLM Framework | [LangChain](https://www.langchain.com/) |
| Memory | LangChain `ChatMessageHistory` + `RunnableWithMessageHistory` |

---

## Project Structure

```
Chat_life_style/
├── app.py                  # Main Streamlit application
├── requirements.txt        # Python dependencies
└── utils/
    ├── function.py         # Core logic: LLM chain, streaming, memory
    └── system_prompt.txt   # System prompt with 4 coaching persona options
```

---

## Getting Started

### Prerequisites

- Python 3.9+
- A [Together AI](https://www.together.ai/) API key

### Installation

```bash
git clone https://github.com/Mahmedorabi/Chat_life_style.git
cd Chat_life_style

# (Optional) create and activate a virtual environment
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

pip install -r requirements.txt
```

### Configuration

Open `app.py` and replace the empty `api_key` string with your Together AI API key:

```python
api_key = "your_together_ai_api_key_here"
```

### Run the App

```bash
streamlit run app.py
```

The app opens at `http://localhost:8501`.

---

## How It Works

```
  User Question
       │
       ▼
  ChatPromptTemplate
  (system prompt + conversation history + user message)
       │
       ▼
  ChatTogether — LLaMA 3 70B
  (temperature=0, streaming=True)
       │
       ▼
  RunnableWithMessageHistory
  (maintains full session memory)
       │
       ▼
  Streamed Response → Streamlit Chat UI
```

1. **Send a message** — Type your lifestyle question or challenge in the chat input.
2. **LangChain processes it** — The system prompt, conversation history, and your message are combined into a prompt.
3. **LLaMA 3 responds** — The LLM generates a structured, personalized response.
4. **Streaming display** — Chunks are rendered incrementally so you see the response as it's generated.
5. **Memory** — Every message is stored in session history, enabling context-aware multi-turn dialogue.

---

## Coaching Personas (System Prompt Options)

The `system_prompt.txt` file includes four coaching styles you can choose from:

| Option | Persona | Best For |
|---|---|---|
| 1 | **Expert Coach** | General wellness advice with evidence-based guidance |
| 2 | **Step-by-Step Planner** | Structured SMART action plans with progress tracking |
| 3 | **Problem Solver** | Overcoming specific challenges (stress, sleep, motivation) |
| 4 | **Recommendation Engine** | Personalized recommendations for activities and resources |

To switch personas, update the active system prompt in `utils/system_prompt.txt`.

---

## Example Interaction

```
User:  I want to start exercising but I don't know where to begin.
       I have 30 minutes per day and I'm a complete beginner.

AI:    Goal Definition: You want to build a consistent exercise habit
       starting from scratch with 30 minutes per day.

       Assessment: What type of activity do you enjoy most — indoors or outdoors?
       Do you have any physical limitations I should know about?

       Action Plan:
       1. Week 1-2: Walk 30 minutes daily to build the habit
       2. Week 3-4: Add 10 minutes of bodyweight exercises (push-ups, squats)
       3. Month 2: Progress to 20-min workouts + 10-min walks

       Tracking: Log each session in a simple journal or app like Strava.

       Follow-up: Which step feels most achievable to start tomorrow?
```

---

## Dependencies

```
langchain
langchain_community
langchain-core
langchain-google-genai
PyPDF2
streamlit
```

Install all dependencies:

```bash
pip install -r requirements.txt
```

---

## Contributing

Contributions are welcome!

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push to the branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## License

This project is licensed under the [MIT License](LICENSE).

---

## Contact

For questions or suggestions, open an issue or reach out via [GitHub](https://github.com/Mahmedorabi).
