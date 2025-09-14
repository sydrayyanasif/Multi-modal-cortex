from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import AgentExecutor, create_openai_functions_agent
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.tools.retriever import create_retriever_tool
from langchain.tools import tool
from langchain.chains.summarize import load_summarize_chain
from langchain_core.documents import Document

# Gemini LLM ko initialize karte hain (yeh humara main AI brain hai)
llm = ChatGoogleGenerativeAI(model="gemini-1.5-pro-latest", temperature=0.7, convert_system_message_to_human=True)

# Tool 1: Document Summarizer
@tool
def summarize_document(context: str) -> str:
    """Yeh tool poore document ki summary banane ke kaam aata hai."""
    docs = [Document(page_content=context)]
    chain = load_summarize_chain(llm, chain_type="stuff")
    summary = chain.run(docs)
    return summary

# Agent ko banane wala function
def get_agent(vectorstore):
    """Yeh function AI agent aur uske tools ko banata hai."""
    retriever = vectorstore.as_retriever()

    # Tool 2: RAG (sawaal-jawaab ke liye)
    retriever_tool = create_retriever_tool(
        retriever,
        "document_qa_search",
        "Yeh tool documents se specific information dhoondne ke kaam aata hai."
    )
    
    # Agent ke paas available tools ki list
    tools = [retriever_tool, summarize_document]

    # Agent ke liye instructions (prompt), taki use pata ho kaise behave karna hai
    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a helpful AI assistant."),
        MessagesPlaceholder(variable_name="chat_history"), # Purani chat yaad rakhne ke liye
        ("user", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad"), # Sochne ke liye jagah
    ])

    # Agent aur uske tools ko ek saath jodte hain
    agent = create_openai_functions_agent(llm, tools, prompt)
    
    # Agent ko run karne ke liye executor banate hain
    agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)
    
    return agent_executor