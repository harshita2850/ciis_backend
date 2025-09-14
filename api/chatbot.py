from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage, AIMessage, SystemMessage
from typing import TypedDict, List, Optional
import json

import dotenv
import os

# Load environment variables from .env file
dotenv.load_dotenv()

# Get the OpenAI API key from environment variables
OPENAI_KEY = os.getenv('OPENAI_API_KEY')
# Define the state structure
class ChatState(TypedDict):
    messages: List
    reasoning_steps: List[str]
    final_answer: Optional[str]

# Initialize the LLM
llm = ChatOpenAI(api_key=OPENAI_KEY, model="gpt-4o", temperature=0.7)

def analyze_question(state: ChatState):
    """First step: Analyze the user's question"""
    last_message = state["messages"][-1].content if state["messages"] else ""
    
    analysis_prompt = f"""
    Analyze this rainwater harvesting question and break it down:
    Question: {last_message}
    
    Identify:
    1. Main topic/category
    2. Specific aspects being asked about
    3. Level of detail needed
    
    Respond in JSON format with these fields.
    """
    
    response = llm.invoke([HumanMessage(content=analysis_prompt)])
    
    state["reasoning_steps"].append(f"Question Analysis: {response.content}")
    return state

def gather_knowledge(state: ChatState):
    """Second step: Gather relevant knowledge"""
    last_message = state["messages"][-1].content if state["messages"] else ""
    
    knowledge_prompt = f"""
    Based on this rainwater harvesting question: {last_message}
    
    List the key knowledge points needed to answer this question.
    Include:
    - Technical concepts
    - Best practices
    - Common challenges
    - Cost considerations
    - Implementation steps
    
    Think step by step about what information is most relevant.
    """
    
    response = llm.invoke([HumanMessage(content=knowledge_prompt)])
    
    state["reasoning_steps"].append(f"Knowledge Gathering: {response.content}")
    return state

def reason_through_solution(state: ChatState):
    """Third step: Apply reasoning to formulate solution"""
    last_message = state["messages"][-1].content if state["messages"] else ""
    previous_steps = "\n".join(state["reasoning_steps"])
    
    reasoning_prompt = f"""
    Question: {last_message}
    
    Previous analysis:
    {previous_steps}
    
    Now reason through the best way to answer this question:
    1. What are the most important points to address?
    2. What order should information be presented?
    3. What practical advice should be included?
    4. Are there any warnings or considerations to mention?
    
    Think through this step by step.
    """
    
    response = llm.invoke([HumanMessage(content=reasoning_prompt)])
    
    state["reasoning_steps"].append(f"Solution Reasoning: {response.content}")
    return state

def generate_final_answer(state: ChatState):
    """Final step: Generate the complete answer"""
    last_message = state["messages"][-1].content if state["messages"] else ""
    reasoning_chain = "\n".join(state["reasoning_steps"])
    
    final_prompt = f"""
    You are a knowledgeable assistant specializing in rainwater harvesting.
    
    User Question: {last_message}
    
    Your reasoning process:
    {reasoning_chain}
    
    Now provide a comprehensive, helpful answer about rainwater harvesting.
    Make it practical, accurate, and easy to understand.
    Structure your response clearly with actionable advice.
    """
    
    response = llm.invoke([HumanMessage(content=final_prompt)])
    
    state["final_answer"] = response.content
    state["messages"].append(AIMessage(content=response.content))
    
    return state

# Build the graph
def create_chatbot_graph():
    workflow = StateGraph(ChatState)
    
    # Add nodes
    workflow.add_node("analyze", analyze_question)
    workflow.add_node("gather_knowledge", gather_knowledge)
    workflow.add_node("reason", reason_through_solution)
    workflow.add_node("generate_answer", generate_final_answer)
    
    # Add edges
    workflow.set_entry_point("analyze")
    workflow.add_edge("analyze", "gather_knowledge")
    workflow.add_edge("gather_knowledge", "reason")
    workflow.add_edge("reason", "generate_answer")
    workflow.add_edge("generate_answer", END)
    
    return workflow.compile()

# Main chat function
def chat(question: str, history=None):
    graph = create_chatbot_graph()
    
    # Initialize state
    initial_state = {
        "messages": [],
        "reasoning_steps": [],
        "final_answer": None
    }
    
    # Add history if provided
    if history:
        initial_state["messages"].extend(history)
    
    # Add current question
    initial_state["messages"].append(HumanMessage(content=question))
    
    # Run the graph
    result = graph.invoke(initial_state)
    
    return {
        "answer": result["final_answer"],
        "reasoning_steps": result["reasoning_steps"],
        "messages": result["messages"]
    }

