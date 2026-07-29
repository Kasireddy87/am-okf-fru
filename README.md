# FRU Knowledge Bundle — Running `query.py`

This folder contains the FRU OKF knowledge bundle (`knowledge/`) and a small
CLI (`query.py`) that lets you ask natural-language questions against it,
answered by a local Ollama model.

## 1. Install dependencies

```bash
pip install requests pyyaml
```

## 2. Install and start Ollama

```bash
brew install ollama        # macOS, if not already installed
ollama serve                # run in its own terminal, keep it running
```

Pull the default model (or any model you plan to pass via `--model`):

```bash
ollama pull qwen2.5:7b
```

## 3. Run queries

From the `FRU` directory:

```bash
# Ask a question
python query.py "How does fingerprint capture work?"

# List all known pages in the knowledge base
python query.py --list

# Retrieve more/fewer context pages (default 3)
python query.py "How does fingerprint capture work?" --top 5

# See exactly what context was sent to the model
python query.py "How does fingerprint capture work?" --show-context

# Use a different Ollama model
python query.py "How does fingerprint capture work?" --model llama3.1:8b

# Point at a non-default Ollama host
python query.py "..." --api-base http://localhost:11434
```

## Troubleshooting

- **`Could not reach Ollama at http://localhost:11434`** — `ollama serve` isn't
  running, or is running on a different host/port. Start it, or pass
  `--api-base`.
- **`No matching pages found for that question`** — none of the markdown
  pages under `knowledge/` scored a keyword match; try different wording or
  browse `knowledge/index.md` for available topics.
