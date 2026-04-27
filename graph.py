import os
from typing import TypedDict
from langgraph.graph import StateGraph, END
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from models import TripPlan
import prompts


os.environ["GOOGLE_API_KEY"] = "AIzaSyD9NVd0isGWv6DYvscS72OLw-SWq2qNeDQ"


class GraphState(TypedDict):
    destination: str
    days: int
    budget: str
    research_data: str
    final_plan: dict


llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0.5)
llm_structured = llm.with_structured_output(TripPlan)

research_prompt = ChatPromptTemplate.from_messages([
    ("system", prompts.RESEARCHER_SYSTEM),
    ("human", prompts.RESEARCHER_HUMAN)
])

plan_prompt = ChatPromptTemplate.from_messages([
    ("system", prompts.PLANNER_SYSTEM),
    ("human", prompts.PLANNER_HUMAN)
])


def research_node(state: GraphState):
    chain = research_prompt | llm
    response = chain.invoke({
        "destination": state['destination'],
        "days": state['days'],
        "budget": state['budget']
    })
    return {"research_data": response.content}


def plan_node(state: GraphState):
    chain = plan_prompt | llm_structured
    response = chain.invoke({
        "budget": state['budget'],
        "research_data": state['research_data']
    })

    if response is None:
        return {"final_plan": {}}

    return {"final_plan": response.model_dump()}


workflow = StateGraph(GraphState)
workflow.add_node("researcher", research_node)
workflow.add_node("planner", plan_node)

workflow.set_entry_point("researcher")
workflow.add_edge("researcher", "planner")
workflow.add_edge("planner", END)

app_graph = workflow.compile()