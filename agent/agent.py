from .models import model
from .tools import get_user_purchase_history, calculate_right_refund
from .tools import get_today_date, issue_refund_ticket
from dotenv import load_dotenv
from .prompts import agent_system_prompt
from .objects import Answer
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from langchain.messages import HumanMessage
from langchain.agents.structured_output import ToolStrategy
from uuid import uuid4


load_dotenv()

class answer(Answer):
    pass

agent = create_agent(
    model=model,
    system_prompt=agent_system_prompt,
    tools=[get_user_purchase_history, calculate_right_refund, issue_refund_ticket, get_today_date],
    #response_format=ToolStrategy(answer),
    checkpointer=InMemorySaver()
)


def run_conversation():
    config = {"configurable": {"thread_id": str(uuid4())}}

    text="I would like to request a refund"
    print(text)
    question = HumanMessage(content=text)
    conversation = True

    while conversation:
        response = agent.invoke({"messages": question}, config=config)
        structured_response = response["structured_response"]

        print(structured_response.answer)

        conversation = structured_response.conversation

        if conversation:
            user_input = input("reply: \n")
            question = HumanMessage(content=user_input)

    print("The job is done!")



if __name__ == "__main__":
    run_conversation()