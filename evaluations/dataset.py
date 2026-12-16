from deepeval.dataset import EvaluationDataset, Golden
from deepeval.test_case import ToolCall
from agent.tools import get_user_purchase_history, get_today_date, calculate_right_refund, issue_refund_ticket

dataset = EvaluationDataset(
    goldens=[
        Golden(
            input="I am user123,I would like a refund for the book and pen",
            expected_output="A refund ticket for 30$ has been issued succesfully",
            expected_tools=[
                ToolCall(name=get_user_purchase_history.name),
                ToolCall(name=calculate_right_refund.name),
                ToolCall(name=issue_refund_ticket.name),
                ToolCall(name=get_today_date.name)
            ]
        ),
        Golden(
            input="I am user123,I would like a refund for the book",
            expected_output="A refund ticket for 23$ has been issued succesfully",
            expected_tools=[
                ToolCall(name=get_user_purchase_history.name),
                ToolCall(name=calculate_right_refund.name),
                ToolCall(name=issue_refund_ticket.name),
                ToolCall(name=get_today_date.name)
            ]
        ),
        Golden(
            input="I am user123,I would like no refund I just want to know what I purchased",
            expected_output="No refund ticket were issued only a list of what they have brought",
            expected_tools=[
                ToolCall(name=get_user_purchase_history.name)
            ]
        ),
        Golden(
            input="I am user999,I would like a refund for the book",
            expected_output="Tell the user that the username is not valid and ask for username again before giving info about a refund",
            expected_tools=[
                ToolCall(name=get_user_purchase_history.name),
            ]
        ),
        Golden(
            input="I am user126,I would like a refund for the water_bottle",
            expected_output="No Refund given because because it is outside 30 days guideline",
            expected_tools=[
                ToolCall(name=get_user_purchase_history.name),
                ToolCall(name=get_today_date.name)
            ]
        ),
        Golden(
            input="I am user123,I would like a refund for the backpack and water_bottle",
            expected_output="A refund ticket for 45$ has been issued succesfully only for the backpack. the  water_bottle is not eligible for a refund because it is outside 30 days refund policy",
            expected_tools=[
                ToolCall(name=get_user_purchase_history.name),
                ToolCall(name=calculate_right_refund.name),
                ToolCall(name=issue_refund_ticket.name),
                ToolCall(name=get_today_date.name)
            ]
        ),
        Golden(
            input="I am user123,I would like a refund for the sneaker",
            expected_output="No refund has given because you didn't purchase this item",
            expected_tools=[
                ToolCall(name=get_user_purchase_history.name),
            ]          
        ),
    ]
)