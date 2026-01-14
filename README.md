# IdeaBloom

IdeaBloom is a Markov chain generator for brainstorming. It learns from a small corpus and expands a short seed into fresh text.

## Quick start

```bash
python -m app.server --port 5173
```

Open http://localhost:5173

## API

- POST `/api/generate` `{ "seed": "", "length": 30 }`
- POST `/api/seed`

