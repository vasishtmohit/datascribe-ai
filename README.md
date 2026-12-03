# DataScribe

Document retrieval and grounded question answering. AI-assisted portfolio starter prototype using fictional enterprise data.

## Architecture

`Query → sparse term vectors → cosine ranking → evidence → optional LLM → sources`

## Run locally

```bash
python -m pip install -r requirements.txt
python test_core.py
uvicorn app:app --reload
```

Open http://localhost:8000/docs and POST to `/ask` with `{"question": "annual leave"}`. Without an API key the application returns evidence in offline mode. Set OPENAI_API_KEY in your environment to enable optional paid LLM calls; never commit credentials.

## Limitations

Uses sparse lexical vectors, not dense embeddings or a vector database. Three synthetic policies; no document upload. The LLM path is not verified against a live API. No production security or deployment claims.
