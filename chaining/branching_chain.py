from dotenv import load_dotenv
from langchain_core.runnables import RunnableBranch, RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_groq import ChatGroq
from typing import Literal
from pydantic import BaseModel,Field

class RouteIntent(BaseModel):
    intent:Literal["questions", "summary", "explain"]=Field( description="The best matching category for the user request.")

load_dotenv()

llm = ChatGroq(
    model="qwen/qwen3.8-27b",
    temperature=0.7,
    max_tokens=512,
)

parser = StrOutputParser()

classifier_chain = (
    ChatPromptTemplate.from_messages([
        ("system", "Classify the request as exactly one word: 'questions', 'summary', or 'explain'. Output only that word."),
        ("human", "{topic}"),
    ])
    | llm.with_structured_output(RouteIntent)
    | parser
)

question_chain = (
    ChatPromptTemplate.from_messages([
        ("system", "You are a technical interviewer."),
        ("human", "Create 3 independent interview questions based on this request: {topic}"),
    ])
    | llm
    | parser
)

summary_chain = (
    ChatPromptTemplate.from_messages([
        ("system", "You are a concise technical writer."),
        ("human", "Write a standalone 3-bullet TL;DR summary for this request: {topic}"),
    ])
    | llm
    | parser
)

explain_chain = (
    ChatPromptTemplate.from_messages([
        ("system", "You are an expert AI Engineer."),
        ("human", "Give a clear, beginner-friendly explanation for this request: {topic}"),
    ])
    | llm
    | parser
)

branch_chain = RunnableBranch(
    (lambda x: "question" in x["intent"].lower(), question_chain),
    (lambda x: "summary" in x["intent"].lower(), summary_chain),
    explain_chain,
)

full_chain = RunnablePassthrough.assign(intent=classifier_chain) | branch_chain
full_chain.get_graph().print_ascii()

if __name__ == "__main__":
    samples = [
        "Quiz me on LangChain chaining",
        "Give me a quick summary of RAG",
        "How does LangChain LCEL work?",
    ]

    for sample in samples:
        print(f"=== INPUT: {sample} ===")
        print(full_chain.invoke({"topic": sample}), "\n")