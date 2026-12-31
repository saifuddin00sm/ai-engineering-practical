import re
from llm import ask_model

checks = {
    "apology": "Mentions an apology or expresses regret for the situation.",
    "empathy": "Names or describes the customer's feeling or difficult situation. for example, 'worrying', 'stressful' or 'upsetting'.",
    "help": "Says the company is doing something, or has done some actions to help the customer instead of just showing willingness to help or being informative.",
}


def build_judge_prompt(reply: str, checks: dict[str, str]) -> str:

    check_items = checks.items()

    text = f"You are a judge for customer service responses to identify the empathy, offer, and apology in the given reply and give your verdict based on the criteria provided. The reply is:\n<reply>{reply}</reply>"
    checks = ""

    for check, message in check_items:
        checks += f"\n{check.capitalize()}: {message}"

    return f"{text}\n\n<checks>{checks}\n</checks>\n\nFollow the checks literally, even if you disagree with it.\nApology: yes or no\nEmpathy: yes or no\nHelp: yes or no"


def score_from_checks(apology: bool, empathy: bool, helps: bool) -> int:

    score = 1 + empathy + helps + apology

    return score



def parse_line(line: str) -> bool:
    trimmed_line = line.strip()  # Extract the part after the colon and trim whitespace
    if trimmed_line.lower() == "yes":
        return True
    elif trimmed_line.lower() == "no":
        return False
    else:
        raise ValueError(f"Invalid input: {line}. Expected 'yes' or 'no'.")


def score_answer(answer: str) -> int:
    # lines = answer.splitlines()
    outputs = re.findall(r"\b(?:apology|empathy|help):\s*(.*)", answer, flags=re.IGNORECASE)

    checks = []
    for line in outputs:
        parsed_line = parse_line(line)
        checks.append(parsed_line)

    apology, empathy, helps = checks

    return score_from_checks(apology, empathy, helps)



def judge_reply(reply: str) -> int:

    prompt = build_judge_prompt(reply, checks)
    model_output = ask_model(prompt)
    score = score_answer(model_output)

    return score

