import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain.chains import create_retrieval_chain
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate

# Load environment variables
load_dotenv()

VECTOR_DB_DIR = "vector_db"

def get_planner_agent():
    # 1. Initialize LLM
    llm = ChatOpenAI(model="gpt-4o", temperature=0)

    # 2. Connect to Vector DB
    embeddings = OpenAIEmbeddings()
    if not os.path.exists(VECTOR_DB_DIR):
        print("Vector DB not found. Please run Pipeline A first.")
        return None
        
    vectorstore = Chroma(
        persist_directory=VECTOR_DB_DIR,
        embedding_function=embeddings
    )
    retriever = vectorstore.as_retriever()

    # 3. Create Chain
    system_prompt = (
        "You are an AI Restaurant Planner Agent. "
        "Use the provided context to answer questions about the menu, invoices, and restaurant operations. "
        "If you don't know the answer, say so. "
        "\n\n"
        "{context}"
    )

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_prompt),
            ("human", "{input}"),
        ]
    )

    question_answer_chain = create_stuff_documents_chain(llm, prompt)
    rag_chain = create_retrieval_chain(retriever, question_answer_chain)

    return rag_chain

def run_planner(query: str):
    agent = get_planner_agent()
    if agent:
        response = agent.invoke({"input": query})
        return response["answer"]
    return "Agent could not be initialized."

if __name__ == "__main__":
    user_query = input("Enter your query for the Restaurant Planner: ")
    answer = run_planner(user_query)
    print(f"Answer: {answer}")
