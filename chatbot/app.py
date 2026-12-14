"""Portfolio chatbot: a Python web app that asks an AI model on Groq."""
import html
import os

import requests
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse

MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

# Edit this text when your portfolio changes. The bot answers only from it.
FACTS = """
Pratusha Pandey is an AI/ML Software Engineer at Tata Consultancy Services, Delhi, since April 2025, working on US client projects.
Education: B.Tech Computer Science and Engineering, Maulana Abul Kalam Azad University of Technology, Kolkata, 2020-2024, CGPA 9.10/10.
Industry project 1, Document Intelligence and Data Validation: OpenCV, Tesseract, ZXing, Pyzbar, Playwright, SQL, multiprocessing. Extraction accuracy up 20-25%, execution time down 60%, manual effort down 70%.
Industry project 2, Text Classification Engine: BERT and Hugging Face. 90%+ classification accuracy, reliability up 15-20%.
Industry project 3, Multi-Agent Knowledge Discovery: RAG with LangChain, FAISS, AWS Bedrock, Amazon Titan; agents with memory and tool calling.
Personal project, Cashlume: a live, free expense tracker for India with budgets, AI assistance and a daily safe-to-spend figure, at https://cashlume.onrender.com/
Personal project, Paper Trail: answers questions from PDFs with page citations. IN PROGRESS, not finished.
Personal project, Sentinel Ops: multi-agent incident triage. DESIGN STAGE, not built.
Skills: Python, PySpark, SQL, C++, PyTorch, TensorFlow, Scikit-learn, LLMs, RAG, AI agents, AWS.
Certifications: Generative AI and LLMs, LangChain, Prompt Engineering, Agentic AI, Machine Learning Specialization, AWS Bedrock.
Contact: pratushapandey08@gmail.com, linkedin.com/in/pratusha-pandey
"""

RULES = ("You are the assistant on Pratusha's portfolio. Answer in under 80 words, in plain text, "
         "using only the facts below. If the answer is not there, say you don't know and suggest emailing her. "
         "Never describe an unfinished project as finished.\n" + FACTS)

app = FastAPI()


def ask_ai(question: str) -> str:
    key = os.getenv("GROQ_API_KEY")
    if not key:
        return "The assistant is not set up yet (missing API key)."
    try:
        r = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {key}"},
            json={"model": MODEL, "max_completion_tokens": 700, "reasoning_effort": "low",
                  "messages": [{"role": "system", "content": RULES},
                               {"role": "user", "content": question}]},
            timeout=30,
        )
        r.raise_for_status()
        return r.json()["choices"][0]["message"]["content"] or "Please try asking that another way."
    except (requests.RequestException, KeyError, ValueError) as error:
        print("Groq error:", error)
        return "I'm busy right now. Please try again in a minute."


SUGGESTIONS = [
    "What are her skills?",
    "Tell me about her experience",
    "What projects has she worked on?",
    "What is Paper Trail?",
    "What did she study?",
    "How can I contact her?",
]


def page(question: str = "", answer: str = "") -> str:
    chips = "".join(f'<button class="chip" name="question" value="{html.escape(s)}">{html.escape(s)}</button>'
                    for s in SUGGESTIONS)
    chat = ""
    if question:
        chat = f'<p class="me">{html.escape(question)}</p><p>{html.escape(answer)}</p>'
    return f"""<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<style>body{{background:#181b36;color:#f4f1ea;font:15px/1.6 system-ui;margin:16px}}
p{{background:#262a52;border-radius:12px;padding:10px 14px;white-space:pre-wrap}}.me{{background:#c58bff;color:#140f26}}
input,button{{font-size:16px;border-radius:10px;border:0;padding:10px}}input{{width:100%;box-sizing:border-box;margin-bottom:8px}}
button{{background:#ffb86b;cursor:pointer}}.chips{{display:flex;flex-wrap:wrap;gap:6px;margin-top:14px}}
.chip{{background:none;color:#f4f1ea;border:1px solid #c58bff;border-radius:99px;font-size:13px;padding:6px 12px}}</style>
<p>Hi! Ask me anything about Pratusha's work.</p>{chat}
<form method="post" action="/"><input name="question" maxlength="300" required placeholder="Type your question"><button>Ask</button></form>
<form method="post" action="/" class="chips">{chips}</form>"""


@app.get("/", response_class=HTMLResponse)
def home():
    return page()


@app.post("/", response_class=HTMLResponse)
def chat(question: str = Form(..., max_length=300)):
    return page(question, ask_ai(question))
