# Profile images

- `support`, `teacher`, `innovator`, `dineflow`: the project illustrations, for light and dark, plus `-narrow` layouts for phones.
- `stack`: the tools card. Its icons are simple drawings, not brand logos.
- `hero-*-narrow.svg`: the phone version of the Profilescape hero, whose text is too small at phone width.
- `projects.py` draws all of them. Run `python assets/projects.py assets`.

The hero, social buttons and contribution card are drawn each day by `.github/workflows/profilescape.yml`.

Where the numbers come from:

| On the profile | Source |
| --- | --- |
| Over 91% pass rate, 50 test chats x 3 runs | [multi-agent-customer-support evaluation report](https://github.com/errorboy4O4/multi-agent-customer-support/blob/main/evals/results/suite/report.md): 92.6% and 91.3% for the two designs |
| 94, 54 and 216 tests | `pytest` in Teacher-AI-Platform, ai-innovator-research-agent and DineFlow, all passing on 19 December 2026 |
| 10-stage and 7-stage pipelines | The README of each repository |
