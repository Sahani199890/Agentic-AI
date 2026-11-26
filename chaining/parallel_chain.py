from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
from langchain_core.runnables import RunnableParallel

load_dotenv()

llm = ChatGroq(
    model="qwen/qwen3.8-27b",
    temperature=0.7,
    max_tokens=512,
)

parser = StrOutputParser()

explain_chain = (
    ChatPromptTemplate.from_messages([
        ("system", "You are an expert AI Engineer."),
        ("human", "Give a standalone, beginner-friendly explanation of {topic} with one brief example."),
    ])
    | llm
    | parser
)

questions_chain = (
    ChatPromptTemplate.from_messages([
        ("system", "You are a technical interviewer."),
        ("human", "Create 3 independent interview questions to test someone's knowledge of {topic}."),
    ])
    | llm
    | parser
)

summarize_chain = (
    ChatPromptTemplate.from_messages([
        ("system", "You are a concise technical writer."),
        ("human", "Write a standalone 3-bullet TL;DR cheat sheet of key takeaways for {topic}."),
    ])
    | llm
    | parser
)

parallel_chain = RunnableParallel(
    explanation=explain_chain,
    questions=questions_chain,
    summary=summarize_chain,
)


if __name__ == "__main__":
    result = parallel_chain.invoke({"topic": "different types of chaining in LangChain"})
    print("=== EXPLANATION ===\n", result["explanation"])
    print("\n=== QUESTIONS ===\n", result["questions"])
    print("\n=== SUMMARY ===\n", result["summary"])