"""
This module contains tests for the TaskExecutorAgent.
"""
import pytest
from unittest.mock import MagicMock, patch

# Since the agent code is in a sibling directory, we need to add the src path
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../src')))

from agents.task_executor import TaskExecutorAgent

# Mock the ADK LlmAgent class for testing purposes
# In a real scenario, you might have a test-specific version of the ADK or mock it differently
class MockCodeAnalysisAgent:
    def process(self, task_description):
        return "Task processed by CodeAnalysisAgent"

class MockDefaultAgent:
    def process(self, task_description):
        return "Task processed by DefaultAgent"

@pytest.fixture
def agent_map():
    """Provides a map of mock agents for testing dynamic routing."""
    return {
        "code_analysis": MockCodeAnalysisAgent(),
        "default": MockDefaultAgent()
    }

def test_task_executor_initialization(agent_map):
    """Tests that the TaskExecutorAgent initializes correctly."""
    agent = TaskExecutorAgent(other_agents=agent_map)
    assert agent is not None
    assert agent.other_agents == agent_map

def test_llm_agent_functionality(agent_map):
    """
    Tests the basic LlmAgent functionality by checking if the agent can be instantiated.
    This is a basic test to demonstrate ADK integration.
    """
    # In a real ADK, LlmAgent would have more complex functionality to test.
    # Here, we just check that our agent is an instance of the (mocked) base class.
    from agents.task_executor import LlmAgent
    agent = TaskExecutorAgent(other_agents=agent_map)
    assert isinstance(agent, LlmAgent)

@patch('agents.task_executor.dynamic_route')
def test_dynamic_routing_delegation(mock_dynamic_route, agent_map):
    """
    Tests that the TaskExecutorAgent correctly delegates tasks based on dynamic routing.
    """
    # Configure the mock router to return the code analysis agent
    mock_code_agent = agent_map["code_analysis"]
    mock_dynamic_route.return_value = mock_code_agent

    # Spy on the process method of the mock agent
    mock_code_agent.process = MagicMock(return_value="Processed by mocked code agent")

    # Initialize the agent and execute a task
    agent = TaskExecutorAgent(other_agents=agent_map)
    task_description = "analyze the main.py file for bugs"
    result = agent.execute_task(task_description)

    # Assert that the router was called correctly
    mock_dynamic_route.assert_called_once_with(task_description, agent_map)

    # Assert that the correct agent's process method was called
    mock_code_agent.process.assert_called_once_with(task_description)

    # Assert that the result is what the delegate agent returned
    assert result == "Processed by mocked code agent"


def test_dynamic_routing_to_code_agent(agent_map):
    """
    Tests the actual routing logic (without mocking the router itself)
    for a task that should go to the code analysis agent.
    """
    agent = TaskExecutorAgent(other_agents=agent_map)
    task_description = "Review this piece of code"
    result = agent.execute_task(task_description)
    assert result == "Task processed by CodeAnalysisAgent"

def test_dynamic_routing_to_default_agent(agent_map):
    """
    Tests the actual routing logic for a task that should go to the default agent.
    """
    agent = TaskExecutorAgent(other_agents=agent_map)
    task_description = "Summarize this document"
    result = agent.execute_task(task_description)
    assert result == "Task processed by DefaultAgent"
