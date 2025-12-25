# Planner Agent

An AI-powered **planning and search agent** built with the **OpenAI Agents SDK**.  
The agent decomposes a user request into structured search tasks and executes them to gather relevant information.

---

## Overview

**Planner Agent** takes a high-level user query (e.g. *"Find the best headphones for the price"*), breaks it down into smaller search-oriented steps, and performs targeted searches to collect results.

This project focuses on **planning + information retrieval**, not final decision-making or recommendations.

---

## Core Capabilities

- 🧠 **Task Decomposition**  
  Splits a single user request into multiple search subtasks.

- 🔍 **Search-Oriented Planning**  
  Each step is designed to retrieve specific information (price, specs, reviews, comparisons).

- 🧩 **Agentic Workflow**  
  Uses OpenAI's agent abstraction with tools and handoffs.

- 🔧 **Tool-Based Execution**  
  Search steps are executed via defined tools (API calls, web search, data fetch).

---

## Tech Stack

- Python 3.13+
- OpenAI SDK (Agents API)
- python-dotenv

---

## Project Structure
```
planner-agent/
├── src/
│   ├── agent.py      # Planner agent logic
│   ├── tools.py      # Search tools used by the agent
│   ├── prompts.py    # System and planning prompts
│   └── main.py       # Entry point
├── .env              # API keys (not committed)
├── pyproject.toml
└── README.md
```

---

## Requirements

- Python 3.10 or higher
- OpenAI API key
- Internet connection

---

## Installation
```bash
git clone https://github.com/1butenko/planner-agent.git
cd planner-agent
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the project root:
```ini
OPENAI_API_KEY=your_openai_api_key
```

⚠️ **Do not commit this file to version control.**

---

## Usage

Run the agent:
```bash
python src/main.py
```

**Example input:**
```
Find the best budget noise-canceling headphones
```

**Agent flow:**

1. Analyze user intent
2. Break request into search queries
3. Execute search steps via tools
4. Return structured search results

---

## How It Works

### Input Analysis
The agent interprets the user's request and identifies required information types.

### Planning Phase
A plan is generated as a list of search tasks (e.g. price lookup, feature comparison).

### Search Execution
Each step calls a search tool to retrieve relevant data.

### Result Aggregation
Collected information is returned in a structured format.

---

## Example Workflow
```
User Query: "Find the best budget noise-canceling headphones"

Agent Plan:
1. Search for budget noise-canceling headphones under $100
2. Compare top 3 models by price and features
3. Check user reviews for each model
4. Identify best value option

Search Results:
- Model A: $79, 30hr battery, 4.5★
- Model B: $95, 40hr battery, 4.3★
- Model C: $85, 35hr battery, 4.6★
```

---

## Configuration

You can customize agent behavior in `src/prompts.py`:

- **Planning style** (detailed vs. concise)
- **Search depth** (number of subtasks)
- **Tool selection** (which APIs to use)

---

## Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-capability`)
3. Commit your changes (`git commit -m 'Add new capability'`)
4. Push to the branch (`git push origin feature/new-capability`)
5. Open a Pull Request

---

## License

This project is licensed under the **MIT License**. See [LICENSE](LICENSE) for details.

---

## Contact

**Author:** 1butenko  
**GitHub:** [https://github.com/1butenko](https://github.com/1butenko)  
**Issues:** [Report a bug](https://github.com/1butenko/planner-agent/issues)

---

## Roadmap

- [ ] Add support for multi-modal inputs (images, documents)
- [ ] Implement result caching for faster repeated queries
- [ ] Add web UI for easier interaction
- [ ] Support for custom search APIs (Google, Bing, etc.)
- [ ] Export results to JSON/CSV formats

---

## Acknowledgments

- Built with [OpenAI Agents SDK](https://platform.openai.com/docs/agents)
- Inspired by research in AI planning and information retrieval

---

## FAQ

**Q: Can I use this with other LLMs?**  
A: Currently optimized for OpenAI models, but adaptable to other APIs.

**Q: Does it make purchasing decisions?**  
A: No, it only gathers and structures information. Decision-making is left to the user.

**Q: What search tools are supported?**  
A: Default tools include web search APIs. Custom tools can be added in `tools.py`.

---

**Happy Planning! 🚀**