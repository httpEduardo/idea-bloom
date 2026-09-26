# Markov Text Generator

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)

Markov Text Generator is a Markov chain generator for brainstorming. It learns from a small corpus and expands a short seed into fresh text.

## Quick start

```bash
python -m markov_text_generator.server --port 5173
```

Open http://localhost:5173

## API

- POST `/api/generate` `{ "seed": "", "length": 30 }`
- POST `/api/seed`

