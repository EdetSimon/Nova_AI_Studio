<p align="center">
  <img src="assets/nova_ai_studio.png" alt="Nova AI Studio Banner" width="100%">
</p>

<p align="center">

![Python](https://img.shields.io/badge/Python-3.14-blue?style=for-the-badge&logo=python)
![Ollama](https://img.shields.io/badge/Ollama-LLM-purple?style=for-the-badge)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-darkblue?style=for-the-badge&logo=pandas)
![Status](https://img.shields.io/badge/Status-Portfolio-success?style=for-the-badge)

</p>

---

# Nova AI Studio

**Nova AI Studio** is an AI-powered command-line assistant built with Python and Ollama that combines conversational AI with business intelligence.

Unlike a traditional chatbot, Nova can analyze CSV datasets, calculate business metrics, and generate executive-level business reports using an LLM.

This project demonstrates Python software engineering, prompt engineering, data analysis, AI integration, and modular application design.

---

# Features

- AI-powered chatbot using Ollama
- Persistent conversation memory
- Custom command system
- CSV dataset analysis
- Business KPI calculation
- AI-generated executive reports
- Modular project architecture
- Prompt engineering workflow
- Clean and extensible codebase

---

# Demo

## Application Startup

![Startup](assets/startup.png)

---

## Help Command

![Help](assets/help_command.png)

---

## CSV Analysis

Users can analyze any CSV dataset.

```
/analyze
```

Nova automatically calculates business statistics before sending them to the LLM.

![Analyze](assets/analyze_command.png)

---

## AI Executive Report

Instead of simply printing statistics, Nova transforms structured data into a professional executive report.

The report includes:

- Executive Summary
- Business Insights
- Risks
- Opportunities
- Recommendations

![Executive Report](assets/executive_report.png)

---

# Sample Dataset

The project includes a sample sales dataset used for testing.

| OrderID | Product | Region | Revenue |
|----------|----------|---------|---------|
|1001|Laptop|West|1200|
|1002|Phone|East|800|

Screenshot:

![Dataset](assets/sample_dataset.png)

---

# AI Workflow

Nova follows a structured AI workflow.

```
CSV File
      │
      ▼
CSV Analyzer
      │
Business Statistics
      │
      ▼
Prompt Builder
      │
      ▼
Ollama LLM
      │
      ▼
Executive Business Report
```

Workflow Diagram:

![Workflow](assets/workflow.png)

---

# Technologies Used

Nova AI Studio combines AI engineering with data analytics.

![Technologies](assets/technologies.png)

### Core Stack

- Python
- Ollama
- Pandas
- JSON
- Prompt Engineering
- Object-Oriented Programming

---

# Project Structure

```
Nova_AI_Studio/
│
├── analyzers/
│   ├── __init__.py
│   └── csv_analyzer.py
│
├── memory/
│   └── conversation.json
│
├── screenshots/
│
├── analysis_prompts.py
├── chatbot.py
├── commands.py
├── config.py
├── prompts.py
├── app.py
├── requirements.txt
├── README.md
```

Project Layout:

![Project Structure](assets/project_structure.png)

---

# Available Commands

| Command | Description |
|----------|-------------|
| /help | Show available commands |
| /history | View conversation history |
| /save | Save conversation |
| /load | Load conversation |
| /clear | Clear memory |
| /analyze | Analyze CSV file |

---

# Future Roadmap

Nova AI Studio will continue evolving with additional capabilities.

### Planned Features

- Excel (.xlsx) support
- PDF report export
- Interactive dashboard generation
- Data visualization
- Multiple dataset analysis
- SQL database integration
- Streamlit web interface
- RAG knowledge base
- Multi-agent AI workflows

Roadmap:

![Roadmap](assets/future_roadmap.png)

---

# Installation

Clone the repository

```bash
git clone https://github.com/yourusername/Nova_AI_Studio.git
```

Navigate into the project

```bash
cd Nova_AI_Studio
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run Nova

```bash
python app.py
```

---

# Example Usage

```
You: /analyze

CSV Path:
sales.csv

Dataset loaded successfully.

Calculating statistics...

Generating executive report...

Executive Summary

Business Insights

Risks

Opportunities

Recommendations
```

---

# Skills Demonstrated

This project showcases practical experience with:

- Python Development
- Object-Oriented Programming
- Prompt Engineering
- AI Application Development
- Data Analysis
- Business Intelligence
- LLM Integration
- Software Architecture
- Git & GitHub
- Documentation

---

# Why This Project Matters

Most AI chatbot projects only demonstrate conversational ability.

Nova AI Studio goes a step further by integrating:

- AI
- Data Analytics
- Business Intelligence
- Software Engineering

This creates a practical business assistant capable of transforming raw business data into executive insights.

---

# Author

**Edet Simon (Alphaa)**

Python Developer | Backend Developer | AI Engineer | Technical Analyst

GitHub:
```
https://github.com/EdetSimon
```

LinkedIn:
```
https://www.linkedin.com/in/edetsimon/
```

---

# License

This project is licensed under the MIT License.

```
MIT License © 2026 Edet Simon
```

⭐ If you found this project interesting, consider giving it a star.
