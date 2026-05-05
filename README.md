# Mini Agent Project

Mini Agent Project is a minimal local AI Agent system built with Python, Ollama, and Qwen2.5.

The goal of this project is to understand the basic workflow of an AI Agent: planning, tool selection, tool execution, and execution history logging.

This project uses a local LLM to generate a structured JSON tool call plan, then Python executes the selected tool.

---

## Project Goal

This project demonstrates how an AI Agent can choose and use tools to complete simple tasks.

The Agent currently supports three types of tasks:

1. Mathematical calculation
2. Local text file reading
3. General LLM question answering

---

## Core Idea

A normal LLM mainly generates answers directly.

An AI Agent can go one step further:

1. Understand the user task
2. Decide which tool to use
3. Generate a structured tool call plan
4. Execute the selected tool with Python
5. Return the result
6. Save the execution history

In this project, the core idea is:

```text
LLM plans, Python executes.
```

---

## Project Structure

```text
mini_agent_project/
│
├── data/
│   └── note.txt
│
├── outputs/
│   └── agent_history.jsonl
│
├── src/
│   ├── agent.py
│   ├── tools.py
│   └── llm.py
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

## File Description

### `src/tools.py`

This file defines the tools that the Agent can use.

Current tools:

- `calculator_tool()`: calculates mathematical expressions
- `file_reader_tool()`: reads local `.txt` files

### `src/llm.py`

This file defines the function for calling the local LLM through Ollama.

- `ask_llm()`: sends a prompt to the local Qwen2.5 model and returns the generated response

### `src/agent.py`

This is the main Agent program.

It performs:

- user input handling
- LLM-based tool planning
- JSON tool call parsing
- tool execution
- result output
- execution history logging

### `data/note.txt`

A sample local text file used for testing the file reading tool.

### `outputs/agent_history.jsonl`

Stores Agent execution history in JSONL format.

---

## Core Workflow

```text
User Input
    ↓
LLM Generates Tool Call Plan in JSON
    ↓
Python Parses JSON
    ↓
Python Executes Selected Tool
    ↓
Tool Returns Result
    ↓
Agent Displays Result
    ↓
Execution History Saved to JSONL
```

---

## Example Tool Call Plan

For a calculation task:

```json
{
  "tool": "calculator",
  "input": "23 * 17"
}
```

For a file reading task:

```json
{
  "tool": "file_reader",
  "input": "data/note.txt"
}
```

For a normal question:

```json
{
  "tool": "llm",
  "input": "Please explain what an AI Agent is."
}
```

---

## Features

- Local LLM integration with Ollama and Qwen2.5
- JSON-based structured tool calling
- Calculator tool
- Local text file reader tool
- General LLM question answering
- Multi-turn command-line interaction
- Agent execution history logging
- Simple and readable project structure

---

## Technologies Used

- Python
- Ollama
- Qwen2.5
- requests
- JSONL logging

---

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

Make sure Ollama is installed and Qwen2.5 is available locally:

```bash
ollama pull qwen2.5:7b
```

Check local models:

```bash
ollama list
```

---

## How to Run

Run the Agent from the project root directory:

```bash
python src/agent.py
```

Then enter tasks in the terminal.

---

## Example Usage

### Calculation

Input:

```text
calculate 23 * 17
```

Expected output:

```text
工具调用计划：
{
  "tool": "calculator",
  "input": "23 * 17"
}

工具结果：
计算结果：23 * 17 = 391
```

---

### File Reading

Input:

```text
read data/note.txt
```

Expected output:

```text
工具调用计划：
{
  "tool": "file_reader",
  "input": "data/note.txt"
}

工具结果：
文件内容：
RAG means Retrieval-Augmented Generation.
An AI Agent can use tools to complete tasks.
Tools can include calculators, file readers, search engines, and APIs.
```

---

### General Question

Input:

```text
请用一句话解释什么是 AI Agent
```

Expected output:

```text
工具调用计划：
{
  "tool": "llm",
  "input": "请用一句话解释什么是 AI Agent"
}

模型回答：
AI Agent 是一种能够理解任务、调用工具并执行步骤来完成目标的智能系统。
```

---

## Execution History

Each Agent execution is saved to:

```text
outputs/agent_history.jsonl
```

Each line contains one JSON record:

```json
{
  "time": "2026-05-05T16:20:10",
  "user_input": "calculate 23 * 17",
  "tool": "calculator",
  "tool_input": "23 * 17",
  "result": "..."
}
```

This helps with debugging and analyzing how the Agent selected and used tools.

---

## What I Learned

Through this project, I learned:

1. What an AI Agent is
2. How an Agent differs from a normal LLM chatbot
3. How to define simple tools in Python
4. How to call a local LLM through Ollama
5. How to let an LLM generate a structured JSON tool call plan
6. How Python can parse the plan and execute the selected tool
7. How to save Agent execution history in JSONL format

---

## Project Summary

This project is a minimal local AI Agent system.

It shows the basic pattern of an Agent:

```text
Plan → Act → Observe
```

In this project:

- Planning is done by Qwen2.5
- Tool execution is done by Python
- Results and execution history are saved locally

The most important idea of this project is:

```text
LLM plans, Python executes.
```

---

## Future Improvements

Possible future improvements include:

- Adding a final answer generation step after tool execution
- Adding more tools, such as todo management or current time lookup
- Adding retry logic when the LLM returns invalid JSON
- Building a Streamlit or FastAPI web interface
- Supporting multi-step tool execution
