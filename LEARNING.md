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
| 2026-12-26 | AI as a Judge: why it exists, criteria in judge prompts (own topic) | -- | In progress. Tested by hand: vague prompt scored the apology 2 in 7/7 chats, own rubric scored it 1 in 3/3, own score was 3. Then wrote build_judge_prompt() in 03-ai-as-judge/judge.py; with the new rubric, judge matched own predictions on 3/3 clear-cut replies. Borderline reply "I understand how frustrating this must be.": judge 3 in 3/3 chats, own score 1. **Resume here:** check that reply against each rubric line, fix the rubric or the score, retest all 4 replies; then parse_score(), then call a model from Python (provider not chosen yet) |

## Review queue
- Cross-entropy (`01-language-modeling-metrics/src/cross_entropy.py`): how many distributions does it compare? Flagged 2026-12-26.
- Perplexity (`01-language-modeling-metrics/src/ppl.py`): do the log and the exponent match? Flagged 2026-12-26.
- AI as a Judge, choosing a method: what does semantic similarity measure, and what does it miss? Flagged 2026-12-26. Worked through with the late-order example; recheck with a new example next session.
- AI as a Judge, repeat runs: if the same old summaries score 4.1 once and 4.4 the next time, what does that say about 4.5 vs 4.1? Asked 2026-12-26, not answered yet.
