from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()


llm=ChatGroq(
    model="qwen/qwen3.8-27b",
    temperature=0.7,
    max_tokens=1000
)

prompt=ChatPromptTemplate.from_messages(
    [
        ('system', "You are an concise explainer of {topic}"),
        ('human', "expain about {question}")
        ]
    )

parser=StrOutputParser()


chain=prompt | llm | parser


if __name__=="__main__":


#     user_input = {
#         "topic": "Artificial Intelligence",
#         "question": "Explain what an LLM is in 3 simple bullet points."
#     }
#     result=chain.invoke(user_input)



    prompts = [
        {"topic": "AI Engineer", "question": "tell me about MCP"},
        {"topic": "AI Engineer", "question": "what is RAG?"},
        {"topic": "Python", "question": "how do decorators work?"},
    ]
    responses = chain.batch(prompts)
    for item, response in zip(prompts, responses):
        print(f"=== {item['topic']}: {item['question']} ===")
        print(response, "\n")

    print(response)








    