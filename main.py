import os
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from google import genai
from pydantic import BaseModel, Field

load_dotenv()  # reads .env in Cloud Shell; does nothing on Cloud Run

API_KEY = os.environ.get("GEMINI_API_KEY")
MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite")
if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY is not set")

client = genai.Client(api_key=API_KEY)
app = FastAPI(title="Simple AI Assistant")

class PromptRequest(BaseModel):
    prompt: str = Field(min_length=1, max_length=2000)

@app.get("/health")
def health():
    return {"status": "ok", "model": MODEL}

@app.post("/ask")
def ask_ai(request: PromptRequest):
    try:
        response = client.models.generate_content(model=MODEL, contents=request.prompt)
        return {"reply": response.text}
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"AI request failed: {exc}")

@app.get("/", response_class=HTMLResponse)
def home():
    return """
<!doctype html>
<html>
<head><meta charset="utf-8"><title>Simple AI Assistant</title></head>
<body style="font-family: sans-serif; max-width: 640px; margin: 40px auto;">
<h2>Simple AI Assistant</h2>
<textarea id="prompt" rows="4" style="width:100%;"></textarea><br><br>
<button onclick="send()">Ask AI</button>
<pre id="output" style="white-space: pre-wrap; margin-top: 20px;"></pre>
<script>
async function send() {
  const out = document.getElementById("output");
  const prompt = document.getElementById("prompt").value;
  out.innerText = "Thinking...";
  try {
    const res = await fetch("/ask", {method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({prompt})});
    const data = await res.json();
    out.innerText = res.ok ? data.reply : "Error: " + JSON.stringify(data.detail);
  } catch (e) { out.innerText = "Network error: " + e; }
}
</script>
</body>
</html>
"""
