from operator import itemgetter
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableParallel
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="qwen/qwen3.8-27b",
    temperature=0.7,
    max_tokens=1024,
)

parser = StrOutputParser()

# --- Level 3: Nested sequential sub-chain (Generate Questions -> Draft Answers) ---
generate_questions_chain = (
    ChatPromptTemplate.from_messages([
        ("system", "You are a technical interviewer."),
        ("human", "Write 2 short interview questions about {topic}."),
    ])
    | llm
    | parser
)

answer_questions_chain = (
    ChatPromptTemplate.from_messages([
        ("system", "You are a senior AI Engineer."),
        ("human", "Provide concise 2-sentence answers for each of these questions:\n\n{questions}"),
    ])
    | llm
    | parser
)

qa_subchain = (
    RunnableParallel(
        questions=generate_questions_chain,
    )
    | RunnableParallel(
        questions=itemgetter("questions"),
        answers=answer_questions_chain,
    )
)

# --- Level 2: Worker chains running in parallel ---
concept_chain = (
    ChatPromptTemplate.from_messages([
        ("system", "You are an expert AI tutor."),
        ("human", "Explain {topic} clearly in 3-4 bullet points."),
    ])
    | llm
    | parser
)

team_layer = RunnableParallel(
    topic=itemgetter("topic"),
    concept=concept_chain,
    qa=qa_subchain,
)

# --- Level 1: Top-level Manager chain combining worker outputs ---
manager_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a lead curriculum designer combining inputs from your team into a crisp study guide."),
    ("human", (
        "Topic: {topic}\n\n"
        "Concept Summary:\n{concept}\n\n"
        "Interview Questions:\n{questions}\n\n"
        "Draft Answers:\n{answers}\n\n"
        "Organize this into a clean final study guide with sections: Overview, Key Points, and Q&A."
    )),
])

hierarchical_chain = (
    team_layer
    | (lambda x: {
        "topic": x["topic"],
        "concept": x["concept"],
        "questions": x["qa"]["questions"],
        "answers": x["qa"]["answers"],
    })
    | manager_prompt
    | llm
    | parser
)

hierarchical_chain.get_graph().print_ascii()

if __name__ == "__main__":
    result = hierarchical_chain.invoke({"topic": "Model Context Protocol (MCP)"})
    print(result)
