"""Everything the profile says. Edit this file, then run: python tools/build.py"""

NAME = "ALI AKDENIZ"
BADGE = ["@ALIAKDENIZZ", "AI ENGINEER", "COMPUTER + INDUSTRIAL ENGINEERING"]
HEADLINE = "ENGINEERING BRIEF"

LINKS = [  # file, label, url
    ("link-linkedin", "LINKEDIN", "https://www.linkedin.com/in/aliakdenizz"),
    ("link-riddle", "RIDDLE", "https://riddle-ai-second.vercel.app"),
    ("link-habitat", "HABITAT", "https://habitat-rho-six.vercel.app"),
    ("link-finance", "FINANCE APP", "https://bbf302e-personal-finance.vercel.app"),
]

TITLE_LINE = "AI ENGINEER | COMPUTER & INDUSTRIAL ENGINEERING STUDENT"
BIO = "I build AI agents and the evals, data pipelines and web apps around them."

SCHOOL = ("ISTANBUL TECHNICAL UNIVERSITY", "Double major · 2022 - 2027")
SCHOOL_CARDS = [("2", "Engineering degrees"), ("2027", "Expected graduation"), ("3", "Foreign languages")]
SCHOOL_LINE = "EXPERIENCE AT COMPUVI, ASELSAN AND TUSAŞ"
SCHOOL_SUB = "AI engineering, embedded software and aerospace."

# Counted on 2026-12-16 in the four project repos. The commit total comes from commits.json.
RECORD_TITLE = ("TWO PROJECTS, FOUR APPS", "Counted from the project repos")
RECORD = [("4", "Apps", "built"), (None, "Commits", ""), ("2,345", "Automated", "tests"),
          ("48", "AI eval", "cases"), ("11", "Weeks of", "real use")]

PROJECTS = [  # section title, subtitle, cards (title, description, footer, url)
    ("LIFE PLANNING SYSTEM", "Plan the week · log what happened · plan the next one better", [
        ("EXCEL AGENT", "Plans each week with Claude Code skills and a separate review agent, then compares the plan with what happened.",
         "Python / Claude Code", ""),
        ("HABITAT", "Habit tracker that receives the weekly plan and records what really happened each day.",
         "Next.js / PostgreSQL / live", "https://habitat-rho-six.vercel.app"),
        ("RIDDLE", "AI knowledge app for chat, documents and notes. Reads the daily log from Habitat.",
         "Next.js / Claude API / live", "https://riddle-ai-second.vercel.app"),
        ("THE LOOP", "Excel Agent sends the plan to Habitat and pulls the results back to forecast the next week.",
         "11 weeks / 77 days logged", ""),
    ]),
    ("PERSONAL FINANCE APP", "Budgets, spending and an AI assistant", [
        ("AI ASSISTANT", "Opens pages, answers spending questions, and adds, edits or deletes transactions once the user confirms.",
         "LangChain / React / live", "https://bbf302e-personal-finance.vercel.app"),
        ("EVALS", "48 test cases covering navigation, questions, transaction changes and out-of-scope requests.",
         "Flask / PostgreSQL / Pytest", "https://bbf302e-personal-finance.vercel.app"),
    ]),
]

STACK = [
    ("LANGUAGES", "Python, TypeScript, JavaScript, SQL"),
    ("AI", "Claude API, OpenAI API, LangChain, AI agents, tool use, RAG, LLM evals, LLM-as-judge, Claude Code skills"),
    ("BACKEND", "Flask, Next.js, Pydantic, Drizzle ORM"),
    ("FRONTEND", "React, Next.js, Tailwind CSS"),
    ("DATA", "PostgreSQL, Neon"),
    ("TESTING", "Pytest, Vitest, Playwright, Braintrust"),
    ("INFRA", "Docker, GitHub Actions, Vercel"),
]

HIGHLIGHTS = [
    "Ranked 1,903rd of about 3 million in Türkiye's university entrance exam",
    "Double major in Computer Engineering and Industrial Engineering",
    "English (full professional proficiency), German (B2), French (B2)",
]
MOTTO, SIGN_OFF = "Plan. Build. Measure. Repeat.", "END OF BRIEF"
