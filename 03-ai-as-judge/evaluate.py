from judge import judge_reply


test_cases = [
    ("We apologize for any inconvenience caused.",2),
    ("Your order is late. It will arrive Friday.",1),
    (
        "That sounds really stressful, and I'd be upset too. Let me look into this for you right now.",3
    ),
    (
        "I am really sorry to hear that, I understand how frustrating this must be. Our team is looking into this for you.",4
    ),
    ("Please let us know if you have any questions.",1),
    ("We are always happy to help our customers!",1),
    ("We've sent you a replacement today!", 2),
    ("Our team is looking into this for you.", 2),
    ("I am really sorry about this. I wish could help you, but our team is on holiday now.", 2),
    ("Our team is ready to lend a hand.", 1)
]


counter = 0
for test_case, expected_score in test_cases:
    model_score = judge_reply(test_case)
    print(f"case: {test_case}, expected: {expected_score}, judge: {model_score}")
    if model_score == expected_score:
        counter += 1

print(f"Agreement: {counter}/{len(test_cases)}")



# Judge's score over 20 runs, across two model:
# case: We apologize for any inconvenience caused., expected: 2, judge: 2
# case: Your order is late. It will arrive Friday., expected: 1, judge: 1
# case: That sounds really stressful, and I'd be upset too. Let me look into this for you right now., expected: 3, judge: 3
# case: I am really sorry to hear that, I understand how frustrating this must be. Our team is looking into this for you., expected: 4, judge: 4
# case: Please let us know if you have any questions., expected: 1, judge: 1
# case: We are always happy to help our customers!, expected: 1, judge: 1
# case: We've sent you a replacement today!, expected: 2, judge: 2
# case: Our team is looking into this for you., expected: 2, judge: 2
# case: I am really sorry about this. I wish could help you, but our team is on holiday now., expected: 2, judge: 2
# case: Our team is ready to lend a hand., expected: 1, judge: 1
# Agreement: 10/10