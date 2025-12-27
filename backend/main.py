from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from backend.graph import immigration_graph

app = FastAPI(title="Immipedia LangGraph Demo")
app.mount("/frontend", StaticFiles(directory="frontend"), name="frontend")
templates = Jinja2Templates(directory="frontend")

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/ask")
def ask(question: str):
    state = {
        "question": question,
        "intent": "",
        "answer": "",
        "handled_by": "",
        "history": [f"User asked: {question}"],
    }
    result = immigration_graph.invoke(state)
    return {
        "question": question,
        "answer": result["answer"],
        "handled_by": result["handled_by"],
        "history": result["history"],
    }
