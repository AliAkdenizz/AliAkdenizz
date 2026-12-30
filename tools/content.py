"""Everything the profile says. Edit this file, then run: python tools/build.py"""

NAME = "ALI AKDENIZ"
BADGE = ["@ALIAKDENIZZ", "AI ENGINEER", "COMPUTER + INDUSTRIAL ENGINEERING"]
HEADLINE = "ENGINEERING BRIEF"

LINKS = [  # file, label, url
    ("link-linkedin", "LINKEDIN", "https://www.linkedin.com/in/aliakdenizz"),
    ("link-portfolio", "PORTFOLIO", "https://aliakdeniz.dev"),
]

TITLE_LINE = "AI ENGINEER | COMPUTER & INDUSTRIAL ENGINEERING STUDENT"
BIO = "I build AI agents and the evals, data pipelines and web apps around them."

SCHOOL = ("ISTANBUL TECHNICAL UNIVERSITY", "Double major · 2022 - 2027")
SCHOOL_CARDS = [("2", "Engineering degrees"), ("2027", "Expected graduation"), ("3", "Foreign languages")]
SCHOOL_LINE = "EXPERIENCE AT COMPUVI, ASELSAN AND TUSAŞ"
SCHOOL_SUB = "AI engineering, embedded software and aerospace."

# Rank insignia: one chevron per year. The years add up two GitHub accounts (this one since 2025).
YEARS = 4
RECORD_TITLE = (f"{YEARS} YEARS ON GITHUB", "Since 2022 · one chevron per year")

PROJECTS = [  # section title, subtitle, cards (title, description, footer, url)
    ("PROJECTS", "Three connected planning apps and a finance app", [
        ("PLANNER", "Creates and checks weekly plans, compares them with what happened and uses the result to plan the next week.",
         "Python / Claude Code / Codex", "https://aliakdeniz.dev/projects/planner"),
        ("HABITAT", "Life tracker that records what actually happened each day and feeds it back into weekly planning.",
         "Next.js / PostgreSQL / live", "https://habitat-rho-six.vercel.app"),
        ("RIDDLE", "Knowledge and learning workspace for reading documents, research, notes and studying with AI.",
         "Next.js / Claude Agent SDK / live", "https://riddle-ai-second.vercel.app"),
        ("PERSONAL FINANCE", "Tracks spending and monthly plans. Its AI assistant answers questions and edits transactions after you confirm.",
         "Flask / LangChain / live", "https://bbf302e-personal-finance.vercel.app"),
    ]),
]

STACK = [  # short version of the featured skills on aliakdeniz.dev (new-portfolio home-content.ts)
    ("AGENTS", "Agent harnesses, LangGraph, LangChain, MCP, A2A, durable execution, HITL, context engineering"),
    ("LLM", "RAG, hybrid search, LoRA/QLoRA, SFT, inference optimization, DSPy, vLLM"),
    ("EVALS", "LLM-as-a-judge, RAGAS, LangSmith, OpenTelemetry, Braintrust"),
    ("SOFTWARE", "Python, TypeScript, FastAPI, PostgreSQL/pgvector, Next.js, React, Docker, Playwright"),
]

HIGHLIGHTS = [
    "Ranked 1,903rd of about 3 million in Türkiye's university entrance exam",
    "On track to be ITU's first to finish Computer Engineering in 3 years",
    "English (full professional proficiency), German (B1), French (B1)",
]
MOTTO, SIGN_OFF = "Plan. Build. Measure. Repeat.", "END OF BRIEF"
