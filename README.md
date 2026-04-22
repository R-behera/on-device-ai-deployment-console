# On-Device AI Deployment Console

Mobile and embedded teams need a console for packaging, validating, and shipping on-device AI applications.

Inspired by [pytorch/executorch](https://github.com/pytorch/executorch).

## What is included

- Production-style FastAPI app scaffold
- 3D GitHub Pages landing page
- Upstream issue and pull request review memo
- Docker, Compose, CI, and smoke test

## Run locally

```bash
pip install -r requirements.txt
uvicorn src.app.main:app --reload
```

## Pages target

`https://r-behera.github.io/on-device-ai-deployment-console/`
