# My AI Engineering Path
<!-- Managed by the ai-engineering-from-scratch learning skills.
     Repo: https://github.com/rohitg00/ai-engineering-from-scratch -->

## Mission
Ship an AI product. Build goal: not sure yet.

Currently studying: AI as a Judge and LLM evaluation.

## Placement
- Date: 2026-12-26
- Score: self-selected
- Entry point: Phase 1: Math Foundations
- Pace: ~10 hours/week

## Path
| Phase | Name | Status | Est. hours |
|-------|------|--------|------------|
| 0 | Setup & Tooling | Skip | -- |
| 1 | Math Foundations | Do | 23 |
| 2 | ML Fundamentals | Do | 26 |
| 3 | Deep Learning Core | Do | 15 |
| 4 | Computer Vision | Do | 27 |
| 5 | NLP: Foundations to Advanced | Do | 30 |
| 6 | Speech & Audio | Do | 18 |
| 7 | Transformers Deep Dive | Do | 14 |
| 8 | Generative AI | Do | 14 |
| 9 | Reinforcement Learning | Do | 13 |
| 10 | LLMs from Scratch | Do | 26 |
| 11 | LLM Engineering | Do | 19 |
| 12 | Multimodal AI | Do | 65 |
| 13 | Tools & Protocols | Do | 76 |
| 14 | Agent Engineering | Do | 55 |
| 15 | Autonomous Systems | Do | 20 |
| 16 | Multi-Agent & Swarms | Do | 28 |
| 17 | Infrastructure & Production | Do | 34 |
| 18 | Ethics, Safety & Alignment | Do | 31 |
| 19 | Capstone Projects | Do | 620 |

Total: ~1,154 hours across 19 phases (620 of them are capstone projects).

## Progress log
| Date | Lesson | Quiz | Note |
|------|--------|------|------|
| 2026-12-26 | AI as a Judge: why it exists, criteria in judge prompts (own topic) | -- | In progress. Tested by hand: vague prompt scored the apology 2 in 7/7 chats, own rubric scored it 1 in 3/3, own score was 3. Then wrote build_judge_prompt() in 03-ai-as-judge/judge.py; with the new rubric, judge matched own predictions on 3/3 clear-cut replies. Borderline reply "I understand how frustrating this must be.": judge 3 in 3/3 chats, own score 1. Next step then: check that reply against each rubric line, fix the rubric or the score, retest all 4 replies; then parse_score(), then call a model from Python (provider not chosen yet) |
| 2026-12-28 | AI as a Judge: rubric gaps, visible checks, scoring in code (own topic) | -- | In progress. Found that the 1/3/5 rubric had gaps and that judge/human agreement did not come from its wording (same score of 3 with no rubric). Asking for yes/no checks made the judge's score traceable (one run). Defined empathy: names or describes the customer's feeling or difficult situation; "I understand" alone does not count. New rule: 1 + number of yeses (apology, empathy, help); was given the final one-line function after getting stuck, then explained the rule correctly. Next step then: write the `help` definition, replace `rubric` with `checks` in the prompt, ask for three yes/no lines only, test in a new chat; then parse the three lines in Python and pass them to score_from_checks(); then call a model from Python (provider not chosen yet) |
| 2026-12-30 | AI as a Judge: checks in the prompt, parsing the judge's answer (own topic) | -- | In progress. Defined help (the company is doing or has done something to help the customer) and apology; moved all three into `checks` in the prompt. Own predictions matched the judge on 3/3 replies (one run each, old Score ending). Prompt now asks for three yes/no lines; one clean run on reply_two. Wrote parse_line() (raises ValueError on anything but yes/no) and score_answer(), which gives 3 for yes/no/yes. Borderline reply "I understand how frustrating this must be.": empathy flipped between yes and no on the old definition; reworded it with example feelings, then yes in all of 10-12 runs across two LLMs (predicted 2, got 2). Counter-test "I understand. Your order will arrive Friday.": empathy no in all of about 10 runs across two LLMs, as predicted. Chose Groq (`openai/gpt-oss-20b`, key in `.env`); wrote ask_model() in llm.py and judge_reply() in judge.py, so the judge now runs from Python: borderline reply scored 2 as predicted. Labelled 6 replies by hand before running the judge; first run agreed 6/6, but repeat runs showed "We are always happy to help our customers!" got help = yes in 7 of 8. Reworded `help` to exclude just saying 'help': then no in 5 of 5, and a real action was still yes in 2 of 2; own reruns 6/6 five times. Added 3 more cases, including an own tricky one ("I am really sorry about this. I wish could help you, but our team is on holiday now.", expected 2): 9/9 in 5-7 own runs. Moved test_cases and the loop into evaluate.py. Added "Our team is ready to lend a hand." (first labelled 2, corrected to 1: willingness is not action). gpt-oss-20b often says help = yes on it and on "It will arrive Friday."; DeepSeek was right on both by hand. Same prompt on gpt-oss-120b, 5 runs: Friday right 4/5, lend a hand right 1/5, so the help definition is still unclear. Reworded `help` to exclude willingness: lend a hand 5/5, Friday still 4/5. Then excluded plain information too: as expected in all of 20 own runs on gpt-oss-120b. Regression check: the 4 help = yes cases 4/4 in about 10 own runs, then the full set 10/10 in 5-7 own runs on gpt-oss-120b. score_answer() now picks out the three answers with a regex, so extra text around them is skipped and `maybe` or a missing line still raises an error; 7 asserts pass. Practical part finished. Left for later: comparing two answers, judge biases. **Resume here:** turn the last print in judge.py into an assert, commit, then the next topic |
| 2026-12-31 | Sampling: temperature, top-k, top-p (own topic) | -- | Skipped the coding exercise by choice. Explained top-k and top-p correctly from memory. Corrected in chat: temperature divides the logits before softmax, and the last step is a random draw, not the highest token. **Resume here:** follow the book order (Chip Huyen, AI Engineering): Evaluate AI Systems next, then Prompt Engineering, then RAG and Agents |

## Review queue
- Cross-entropy (`01-language-modeling-metrics/src/cross_entropy.py`): how many distributions does it compare? Flagged 2026-12-26.
- Perplexity (`01-language-modeling-metrics/src/ppl.py`): do the log and the exponent match? Flagged 2026-12-26.
- AI as a Judge, choosing a method: what does semantic similarity measure, and what does it miss? Flagged 2026-12-26. Worked through with the late-order example; recheck with a new example next session.
- AI as a Judge, repeat runs: if the same old summaries score 4.1 once and 4.4 the next time, what does that say about 4.5 vs 4.1? Asked 2026-12-26, not answered yet.
- AI as a Judge, tests: why should an expected value come from the rule and not from what the code printed? Flagged 2026-12-28.
- Python, try/except: when does an `except ValueError` block run, and when is it skipped? Came up in parse_line(), 2026-12-30.
