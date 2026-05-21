from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from agent import run_research

app = FastAPI(title="AI Research Agent")

class ResearchRequest(BaseModel):
    topic: str

@app.get("/", response_class=HTMLResponse)
async def root():
    return """
<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8">
<title>AI Research Agent</title>
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  body { font-family: -apple-system, sans-serif; background: #0f0f0f; color: #e0e0e0; min-height: 100vh; display: flex; flex-direction: column; align-items: center; padding: 2rem; }
  h1 { font-size: 24px; font-weight: 500; margin-bottom: 8px; color: white; }
  p { font-size: 14px; color: #888; margin-bottom: 2rem; }
  .box { width: 100%; max-width: 700px; }
  input { width: 100%; padding: 12px 16px; background: #1a1a1a; border: 1px solid #333; border-radius: 8px; color: white; font-size: 15px; outline: none; margin-bottom: 10px; }
  input:focus { border-color: #555; }
  button { width: 100%; padding: 12px; background: #2563eb; color: white; border: none; border-radius: 8px; font-size: 15px; cursor: pointer; }
  button:hover { background: #1d4ed8; }
  button:disabled { background: #333; color: #666; cursor: not-allowed; }
  .result { margin-top: 1.5rem; background: #1a1a1a; border: 1px solid #333; border-radius: 8px; padding: 1.5rem; white-space: pre-wrap; font-size: 14px; line-height: 1.7; display: none; }
  .status { font-size: 13px; color: #888; margin-top: 8px; text-align: center; display: none; }
</style>
</head>
<body>
<div class="box">
  <h1>🔍 AI Research Agent</h1>
  <p>Введи тему — агент сам найдёт информацию и напишет отчёт</p>
  <input type="text" id="topic" placeholder="Например: LangGraph для AI агентов 2025" />
  <button onclick="research()" id="btn">Исследовать</button>
  <div class="status" id="status">⏳ Агент ищет информацию... это займёт 20-40 секунд</div>
  <div class="result" id="result"></div>
</div>
<script>
async function research() {
  const topic = document.getElementById('topic').value.trim();
  if (!topic) return;
  const btn = document.getElementById('btn');
  const status = document.getElementById('status');
  const result = document.getElementById('result');
  btn.disabled = true;
  btn.textContent = 'Исследую...';
  status.style.display = 'block';
  result.style.display = 'none';
  try {
    const res = await fetch('/research', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ topic })
    });
    const data = await res.json();
    result.textContent = data.report;
    result.style.display = 'block';
  } catch(e) {
    result.textContent = 'Ошибка. Попробуй снова.';
    result.style.display = 'block';
  }
  btn.disabled = false;
  btn.textContent = 'Исследовать';
  status.style.display = 'none';
}
document.getElementById('topic').addEventListener('keypress', e => {
  if (e.key === 'Enter') research();
});
</script>
</body>
</html>
"""

@app.post("/research")
async def research(request: ResearchRequest):
    report = run_research(request.topic)
    return {"report": report}