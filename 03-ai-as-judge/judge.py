def build_judge_prompt(reply: str, rubric: dict[int, str]) -> str:

    rubric_score = rubric.items()

    text = f"You are a judge for customer service responses to identify the empathy, offer,and apology in the given reply and score it baseed on the rubric provided. The reply is: <reply>{reply}</reply>"

    for score, message in rubric_score:
        text += f"\nScore {score}: {message}"

    return text + "\noutput only 1 to 5"


reply = "We apologize for any inconvenience caused."
reply_two = "Your order is late. It will arrive Friday."
reply_three = "That sounds really stressful, and I'd be upset too. Let me look into this for you right now."


rubric = {
    1: "No apologies or empathy expressed.",
    3: "Apologized, and Some empathy expressed, but does not mention the customer's feelings or offer to help.",
    5: "Empathy expressed and offer to help, and mentions the customer's feelings.",
}

prompt = build_judge_prompt('I understand how frustrating this must be.', rubric)


print(prompt)
