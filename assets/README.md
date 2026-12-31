# Profile pictures

`draw.py` draws every picture with the Python standard library: `python assets/draw.py`. To change a project or a skill, edit `CARDS` or `SKILLS` there and the alt text in the profile README.

- The cat is from my profile photo. It tests the name, and the name holds.
- Day and night live inside each picture (`prefers-color-scheme` in the SVG), so they follow the theme picked on GitHub as well as the system's.
- `-narrow` pictures are for phones.
- `year.svg` is redrawn every hour from my GitHub contributions by `.github/workflows/city.yml`.
- The letters are Sansita Black and Alegreya Sans, both under the SIL Open Font License (`fonts/`), stored as outlines in `glyphs.json`.

Where the numbers come from:

| On the profile | Source |
| --- | --- |
| Over 91% pass rate, 50 test chats x 3 runs | [multi-agent-customer-support evaluation report](https://github.com/errorboy4O4/multi-agent-customer-support/blob/main/evals/results/suite/report.md): 92.6% and 91.3% for the two designs |
| 187, 666 and 216 tests | `pytest` in Teacher-AI-Platform, ai-innovator-research-agent and DineFlow, all passing: the first two on 26 December 2026, the last on 25 December 2026 |
| 10-stage and 7-stage pipelines | The README of each repository |

Where each skill is used:

| Skills | Repositories |
| --- | --- |
| Agent design, LangGraph, guardrails, human approval | multi-agent-customer-support |
| LLM evaluation and failure analysis | multi-agent-customer-support, ai-innovator-research-agent |
| Grounding and hallucination checks | Teacher-AI-Platform, ai-innovator-research-agent |
| RAG, ChromaDB, embeddings, vector search | indiamandi (`src/embed.py`, `src/agent.py`) |
| Claude API | DineFlow, criciq, indiamandi |
| Gemini API | multi-agent-customer-support, Teacher-AI-Platform, ai-innovator-research-agent, DineFlow |
| Prompt engineering, structured outputs | ai-innovator-research-agent, Teacher-AI-Platform |
| Pandas, NumPy, scikit-learn, statistics | criciq, Engage2Value, Flix-Hackathon-2026 |
| SQL | multi-agent-customer-support (PostgreSQL), bharatcommerce and DineFlow (SQLite) |
| Plotly, Streamlit | bharatcommerce, criciq, indiamandi |
| Power BI, Excel | Power-BI-Sales-Store-Dashboard-Project, vrinda-store-sales-analysis |
| Flask, SQLAlchemy | DineFlow |
| FastAPI | multi-agent-customer-support, Teacher-AI-Platform |
| Suites of up to 1,106 tests, GitHub Actions | multi-agent-customer-support: 1,106 passed in CI at `c4d4a85` |
| Vercel, Render | multi-agent-customer-support (both), Teacher-AI-Platform (Vercel) |
| LangChain | multi-agent-customer-support (`langchain-core`, `langchain-google-genai`) |
| Hugging Face | indiamandi (`sentence-transformers`, all-MiniLM-L6-v2) |
