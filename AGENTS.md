# Zenith Repository - AGENTS.md

## Repository Overview

Zenith is an AI agent system, built on **Google's Agent Development Kit (ADK)**, that transforms thoughts into actionable results through automated software engineering tasks and intelligent workflow management. This file describes the agents, tools, and conventions in this codebase for optimal AI assistant interaction.

## ADK Foundation

Zenith is built on the following ADK principles:
- **Model-Agnostic**: Compatible with various LLMs.
- **Deployment-Agnostic**: Can be deployed locally, on Vertex AI, Cloud Run, or with Docker.
- **Framework-Compatible**: Works with LangChain, CrewAI, and other popular frameworks.

## Agent Architecture (ADK-Powered)

### 1. **TaskExecutorAgent**
- **Purpose**: Primary agent for executing user-defined tasks. Uses `LlmAgent` with dynamic routing.
- **Location**: `src/agents/task_executor.py`

### 2. **CodeAnalysisAgent**
- **Purpose**: A specialized `LlmAgent` for bug detection, code review, and feature implementation.
- **Location**: `src/agents/code_analysis.py`

### 3. **WorkflowManagerAgent**
- **Purpose**: Manages complex multi-step processes using ADK's `Sequential`, `Parallel`, and `Loop` agents.
- **Location**: `src/agents/workflow.py`

## Tool Ecosystem

- **Built-in ADK Tools**: Search, Code Execution, File Management.
- **External Framework Adapters**: For LangChain and CrewAI.
- **Custom Tools**: Existing tools are integrated with ADK.

## Interaction Patterns (ADK-based)

- **Sequential/Parallel Workflows**: Using ADK's `Sequential` and `Parallel` agents.
- **Dynamic LLM Transfer Routing**: Agents can transfer tasks to other agents.
- **Loop Workflows**: For continuous or iterative operations.

## Production-Ready Features

- **Deployment**: Local, Vertex AI, Cloud Run, Docker.
- **Evaluation**: Built-in evaluation with trajectory analysis.
- **Safety & Security**: Follows ADK best practices.
- **Monitoring**: Performance metrics and compliance logging.

## Development Guidelines for AI Assistants

1.  **Generate ADK-compliant code**.
2.  **Leverage ADK's built-in capabilities**.
3.  **Follow ADK best practices** for safety, security, and deployment.
4.  **Integrate seamlessly** with the Google ecosystem.

## Quick Start for Development

### Setting Up Development Environment
```bash
# Clone and setup
git clone https://github.com/idkwhyandwho/Zenith.git
cd Zenith
pip install -r requirements.txt
cp .env.example .env  # Configure your API keys

# Run basic agent test
python -m pytest tests/agents/test_task_executor.py
```
