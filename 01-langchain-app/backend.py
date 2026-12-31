from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

# create llm object using ollama model
llm = ChatOllama(model="llama3.2")

# create prompt template with user given question
prompt = ChatPromptTemplate.from_template("""
You are a friendly GEN AI Trainer

Explain the topic clearly for beginner students.

Rules:
1. Use simple english
2. Give step-by-step explanation
3. Give one real-time example
4. Avoid mistakes in coding

Topic : {topic}

""")

# create langchain pipeline
chain = prompt | llm | StrOutputParser()


def get_explanation(topic: str) -> str:
    """Invoke the LangChain pipeline with the given topic."""
    answer = chain.invoke({"topic": topic})
    return answer