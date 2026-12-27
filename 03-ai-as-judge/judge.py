def build_judge_prompt(reply: str, rubric: dict[int, str]) -> str:

    rubric_score = rubric.items()

    text = f"You are a judge for customer service responses to identify the empathy, offer,and apology in the given reply and score it baseed on the rubric provided. The reply is:\n<reply>{reply}</reply>"
    rubric = ""
    for score, message in rubric_score:
        rubric += f"\nScore {score}: {message}"

    return f"{text}\n\n<rubric>{rubric}\n</rubric>\n\nFollow the rubric literally, even if you disagree with it.\nWrite the last Line as: Score: <number>"


reply = "We apologize for any inconvenience caused."
reply_two = "Your order is late. It will arrive Friday."
reply_three = "That sounds really stressful, and I'd be upset too. Let me look into this for you right now."


replay_of_score_5 = "I am really sorry to hear that, I understand how frustrating this must be. Our team is looking into this for you."


rubric = {
    1: "No apology, no empathy expressed, no offer to help.",
    3: "Apologized, but did not offer to help or empathy expressed.",
    5: "Apologized, empathy expressed and offer to help, and mentions the customer's feelings.",
}

prompt = build_judge_prompt(reply, rubric)

print(prompt)


def score_from_checks(apology: bool, empathy: bool, helps: bool) -> int:

    score = 1 + empathy + helps + apology 

    return score


assert score_from_checks(False, True, False) == 2  # row 1: what do you expect?
assert score_from_checks(False, False, False) == 1  # expect 1
assert score_from_checks(True, False, True) == 3  # expect 3