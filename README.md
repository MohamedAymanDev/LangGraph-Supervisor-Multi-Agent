# LangGraph Supervisor Multi-Agent System

A local **Multi-Agent AI System** built with **LangGraph, LangChain, and Ollama**, using a Supervisor architecture to intelligently delegate tasks to specialized AI agents.

The system receives user requests, determines the appropriate agent, executes tasks using specialized tools, and returns a unified final response.

---

## Architecture

![LangGraph Supervisor Multi-Agent Architecture](assets/architecture.png)

The system follows a **Supervisor-based architecture** consisting of:

- **Supervisor:** Coordinates the workflow, analyzes user requests, and delegates tasks.
- **Math Agent:** Handles mathematical calculations using dedicated tools.
- **Research Agent:** Handles general knowledge and weather-related queries using external APIs.

### Workflow

1. User submits a request.
2. Supervisor analyzes the request.
3. The appropriate specialized agent is selected.
4. The agent executes the task using available tools.
5. Results are returned to the Supervisor.
6. Supervisor delivers the final answer.

---

## Features

- **Multi-Agent Architecture:** Multiple specialized agents coordinated by a central Supervisor.
- **Intelligent Task Delegation:** Routes requests to the appropriate agent.
- **Tool Calling:** Executes calculations and retrieves external information.
- **Mathematical Operations:** Supports addition, multiplication, and division.
- **Research Capabilities:** Retrieves information using Wikipedia.
- **Weather Information:** Fetches current weather data using Open-Meteo.
- **Conversation Memory:** Maintains conversation context using LangGraph's in-memory checkpointer.
- **Workflow Streaming:** Displays workflow execution updates.
- **Logging System:** Tracks application execution and events.
- **Local LLM:** Runs the language model locally through Ollama.

---

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | Agent creation and tool integration |
| LangGraph | Workflow orchestration |
| LangGraph Supervisor | Multi-agent coordination |
| Ollama | Local LLM execution |
| Llama 3.2 | Language model |
| Requests | External API communication |
| Python-dotenv | Environment configuration |

---

## Project Structure

```text
LangGraph-Supervisor-Multi-Agent/
│
├── assets/
│   └── architecture.png
│
├── src/
│   ├── agents/
│   │   ├── math_agent.py
│   │   ├── research_agent.py
│   │   └── __init__.py
│   │
│   ├── tools/
│   │   ├── math_tools.py
│   │   ├── research_tools.py
│   │   └── __init__.py
│   │
│   ├── config.py
│   ├── llm.py
│   ├── logger.py
│   ├── supervisor.py
│   └── __init__.py
│
├── tests/
│   ├── test_math_tools.py
│   ├── test_research_agent.py
│   ├── test_workflow.py
│   └── __init__.py
│
├── .env.example
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

---

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/MohamedAymanDev/LangGraph-Supervisor-Multi-Agent.git

cd LangGraph-Supervisor-Multi-Agent
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment:

**Windows:**

```powershell
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama

Download Ollama from:

https://ollama.com/

Pull the required model:

```bash
ollama pull llama3.2
```

Make sure the Ollama service is running.

### 5. Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a reference.

```env
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2
TEMPERATURE=0
```

### 6. Run the Application

```bash
python main.py
```

---

## Example Tasks

### 1. Mathematical Calculation

**User Input:**

```text
What is 25 multiplied by 16?
```

**Workflow:**

```text
User
  |
  v
Supervisor
  |
  v
Math Agent
  |
  v
Multiply Tool
  |
  v
Supervisor
  |
  v
Final Answer: 400
```

### 2. General Research

**User Input:**

```text
Who was Alan Turing?
```

**Workflow:**

```text
Supervisor
    |
    v
Research Agent
    |
    v
Wikipedia Tool
    |
    v
Final Answer
```

### 3. Weather Information

**User Input:**

```text
What is the weather in Cairo?
```

**Workflow:**

```text
Supervisor
    |
    v
Research Agent
    |
    v
Open-Meteo API
    |
    v
Final Answer
```

---

## Conversation Commands

| Command | Description |
|---|---|
| `new` | Start a new conversation |
| `exit` | Exit the application |

---

## Testing

Run the unit tests using:

```bash
python -m unittest discover -s tests -v
```

---

## Configuration

The application uses environment variables to configure the local language model.

| Variable | Description | Default |
|---|---|---|
| `OLLAMA_BASE_URL` | Ollama server URL | `http://localhost:11434` |
| `OLLAMA_MODEL` | Model name | `llama3.2` |
| `TEMPERATURE` | Model temperature | `0` |

---

## Future Improvements

- Add more specialized AI agents.
- Implement advanced multi-agent collaboration.
- Integrate additional external tools and APIs.
- Introduce persistent conversation storage.
- Improve workflow visualization and monitoring.
- Support additional local and cloud-based LLMs.
- Implement more advanced agent evaluation.

---

## Author

**Mohamed Ayman**

Artificial Intelligence Student | Aspiring Machine Learning Engineer

⭐ If you find this project interesting, consider giving it a star!