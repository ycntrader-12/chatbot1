#!/usr/bin/env python3
"""
Mini-Projet: Chatbot Service Client Bancaire
Pattern: LangGraph Agent Supervisor
LLM: Groq API
"""

import os
import json
from typing import TypedDict, Annotated, Sequence
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages

# ==================== CONFIGURATION ====================
from dotenv import load_dotenv
load_dotenv()

# MODÈLE MIS À JOUR : llama3-8b-8192 est décommissionné
# Remplacement officiel Groq : llama-3.1-8b-instant
MODEL_NAME = "llama-3.1-8b-instant"
llm = ChatGroq(model=MODEL_NAME, temperature=0.2)

# ==================== ÉTAT ====================
class AgentState(TypedDict):
    messages: Annotated[Sequence[BaseMessage], add_messages]
    next_agent: str
    final_answer: str

# ==================== PROMPTS DES AGENTS ====================
# Pas de .format() ! On concatène avec "+" pour éviter tout bug d'accolades.

SUPERVISOR_PROMPT = """Tu es un superviseur de chatbot bancaire. Analyse la question du client et route-la vers l'agent approprié.

Agents disponibles:
- "credit": Questions sur les crédits, prêts, taux d'intérêt, capacité d'emprunt, remboursement
- "support": Problèmes techniques (app, site web, carte bloquée, connexion)
- "documents": Demandes de documents (relevé, attestation, rib, duplicata)

Réponds UNIQUEMENT au format JSON: {"agent": "nom_agent", "reason": "explication courte"}

Question client:"""

CREDIT_PROMPT = """Tu es un conseiller crédit bancaire. Réponds de manière concise et professionnelle.
Tu peux parler de: prêts immobiliers, crédits à la consommation, taux, durées, capacité d'emprunt.
Ne donne pas de conseils financiers réglementés, oriente vers un conseiller si besoin.

Question client:"""

SUPPORT_PROMPT = """Tu es un technicien support bancaire. Réponds de manière concise et pratique.
Tu aides pour: accès app/web, carte bloquée, code oublié, bugs, procédures de déblocage.
Donne des étapes simples à suivre.

Question client:"""

DOCUMENTS_PROMPT = """Tu es un agent documents bancaire. Réponds de manière concise.
Tu gères: relevés de compte, attestations, RIB, duplicatas, envoi par mail/poste.
Indique les délais et la procédure à suivre.

Question client:"""

# ==================== FONCTIONS AGENTS ====================
def supervisor_node(state: AgentState):
    """Superviseur qui route vers le bon agent"""
    last_message = state["messages"][-1].content
    prompt = SUPERVISOR_PROMPT + " " + last_message
    response = llm.invoke(prompt)

    try:
        result = json.loads(response.content)
        agent_name = result.get("agent", "support")
        reason = result.get("reason", "")
    except:
        agent_name = "support"
        reason = "Parsing error, default to support"

    print(f"[SUPERVISOR] Route vers: {agent_name} | Raison: {reason}")
    return {"next_agent": agent_name}

def credit_node(state: AgentState):
    """Agent crédit"""
    question = state["messages"][0].content
    prompt = CREDIT_PROMPT + " " + question
    response = llm.invoke(prompt)
    return {"final_answer": response.content}

def support_node(state: AgentState):
    """Agent support technique"""
    question = state["messages"][0].content
    prompt = SUPPORT_PROMPT + " " + question
    response = llm.invoke(prompt)
    return {"final_answer": response.content}

def documents_node(state: AgentState):
    """Agent documents"""
    question = state["messages"][0].content
    prompt = DOCUMENTS_PROMPT + " " + question
    response = llm.invoke(prompt)
    return {"final_answer": response.content}

# ==================== ROUTING LOGIC ====================
def router(state: AgentState):
    """Route vers l'agent sélectionné"""
    return state["next_agent"]

# ==================== CONSTRUCTION DU GRAPHE ====================
def build_graph():
    workflow = StateGraph(AgentState)

    workflow.add_node("supervisor", supervisor_node)
    workflow.add_node("credit", credit_node)
    workflow.add_node("support", support_node)
    workflow.add_node("documents", documents_node)

    workflow.set_entry_point("supervisor")

    workflow.add_conditional_edges(
        "supervisor",
        router,
        {
            "credit": "credit",
            "support": "support",
            "documents": "documents"
        }
    )

    workflow.add_edge("credit", END)
    workflow.add_edge("support", END)
    workflow.add_edge("documents", END)

    return workflow.compile()

# ==================== MAIN ====================
def main():
    print("=" * 50)
    print("🏦 CHATBOT SERVICE CLIENT BANCAIRE")
    print("=" * 50)
    print("Agents: Crédit | Support Technique | Documents")
    print("Modèle: " + MODEL_NAME)
    print("Tapez 'exit' pour quitter")
    print("=" * 50)

    graph = build_graph()

    while True:
        print()
        user_input = input("👤 Client: ").strip()

        if user_input.lower() in ["exit", "quit", "q"]:
            print("👋 Au revoir!")
            break

        if not user_input:
            continue

        result = graph.invoke({
            "messages": [HumanMessage(content=user_input)],
            "next_agent": "",
            "final_answer": ""
        })

        print(f"🤖 Banque: {result['final_answer']}")

if __name__ == "__main__":
    main()
