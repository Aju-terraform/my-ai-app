# my-ai-app

# Simple AI Assistant
A minimal web app that answers questions using Google Gemini.
Live demo: https://my-ai-app-65307403324.us-east1.run.app
Stack: FastAPI, Gemini API (google-genai), Docker, Google Cloud Run, Secret Manager

## Run in Cloud Shell
1. git clone https://github.com/aju_terraform/my-ai-app.git
2. cd my-ai-app
3. python3 -m venv .venv && source .venv/bin/activate
4. pip install -r requirements.txt
5. cp .env.example .env, then add your Gemini API key
6. uvicorn main:app --reload --port 8080

## Deploy
## See the gcloud run deploy command in DEPLOY.md.

gcloud run deploy my-ai-app --source . --region us-east1 \
  --service-account=ai-app-sa@$ai-learning-platform-4821.iam.gserviceaccount.com \
  --set-secrets=GEMINI_API_KEY=gemini-api-key:latest \
  --set-env-vars=GEMINI_MODEL=gemini-3.5-flash-lite \
  --allow-unauthenticated --max-instances=2
