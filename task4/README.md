# Maintenance handbook assistant

Follow the root setup, then download [Qwen2.5 0.5B Instruct GGUF](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF) (Apache 2.0). No API key is required.

```bash
curl -fL https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/resolve/main/qwen2.5-0.5b-instruct-q4_k_m.gguf -o qwen.gguf
echo "74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db  qwen.gguf" | sha256sum -c -
```

## Ask a question

```bash
python -m task4.ask "What should I record for unusual pump vibration?" --model qwen.gguf
python -m task4.ask "What is the motor speed limit?" --model qwen.gguf
python -m task4.ask "sensor drift"
```

The [first run](example.json) returned the pump procedure and its source. The second returned “The handbook does not answer this question.” The last command omits the model to inspect retrieval only. Every result includes the supplied passages and scores.

## How it works

Three original demonstration documents contain six short procedures. Each level-two heading starts a self-contained chunk. The heading and body produce a normalized TF-IDF embedding using words and adjacent word pairs. SQLite with sqlite-vec stores float32 vectors in an in-memory vec0 table. A row ID maps back to a procedure. Each invocation rebuilds this tiny index, so edits take effect immediately.

Cosine search returns up to three passages scoring at least 0.15. The cutoff is a heuristic. A zero vector or no matches causes abstention. Qwen generates a single extractive answer under a grammar allowing only complete retrieved passages or UNKNOWN. A second exact-match check binds the answer to its citation. This prevents invented wording. Relevance still depends on the model.
