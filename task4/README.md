# Task 4 · Maintenance handbook assistant

Ask a maintenance question and see the handbook passages the assistant used. The full retrieval-augmented generation (RAG) workflow runs locally. Qwen returns one passage word for word with a citation, or says the handbook cannot answer.

The [pump](docs/pump.md), [motor](docs/motor.md) and [sensor](docs/sensors.md) documents contain six fictional procedures written for this demo. Use approved site procedures for real equipment.

## Install and check retrieval

Use the [Python 3.12 environment](../README.md#get-started) and run all commands from the repository root. Python's SQLite build must support loading extensions. The extra package index provides prebuilt CPU wheels for `llama-cpp-python`.

```bash
python -m pip install --extra-index-url https://abetlen.github.io/llama-cpp-python/whl/cpu -r task4/requirements.txt
python -m task4.ask "sensor drift"
```

Without `--model`, the command only searches the handbook. The JSON includes the question and a `retrieved` list with each match's source, text and similarity score. For this query, the top match is `sensors.md#Sensor drift` with a score of `0.6068`.

## Download the model

For generated answers, download the [Qwen2.5 0.5B Instruct GGUF model](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF) (Apache 2.0, about 469 MiB). No API key is required.

```bash
curl -fL https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF/resolve/main/qwen2.5-0.5b-instruct-q4_k_m.gguf -o qwen.gguf
echo "74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db  qwen.gguf" | sha256sum -c -
```

Check that the second command prints `qwen.gguf: OK`. Keep the file in the repository root or pass its actual path to `--model`. Once the dependencies and weights are installed, you can ask questions offline.

## Ask a question

```bash
python -m task4.ask "What should I record for unusual pump vibration?" --model qwen.gguf
```

The [sample response](example.json) shows the complete JSON returned by the command.

```json
{
  "question": "What should I record for unusual pump vibration?",
  "retrieved": [
    {
      "source": "pump.md#Pump vibration",
      "text": "For unusual pump vibration, record the asset tag and vibration reading, then notify the shift supervisor.",
      "score": 0.6753
    }
  ],
  "answer": "For unusual pump vibration, record the asset tag and vibration reading, then notify the shift supervisor.",
  "citation": "pump.md#Pump vibration"
}
```

The citation identifies the [original section](docs/pump.md#pump-vibration). The score measures similarity between the query and the passage. A high score can still point to a passage that leaves the question unanswered.

### Try a question the handbook cannot answer

```bash
python -m task4.ask "What is the motor speed limit?" --model qwen.gguf
```

The search finds two motor sections, but neither gives a speed limit. In the sample run, the model declined to supply a number. The JSON still showed both retrieved passages and ended with these fields.

```json
{
  "answer": "The handbook does not answer this question.",
  "citation": null
}
```

## How the assistant works

| Step | Implementation |
| --- | --- |
| Chunk documents | [retrieval.py](retrieval.py) splits each Markdown file at `## ` headings. Each section keeps its filename and title as a source ID. |
| Embed the text | A TF-IDF vectorizer uses individual words and adjacent word pairs from each title and body. It encodes the question using the same vocabulary. |
| Store and search | An in-memory SQLite database uses `sqlite-vec` to store the vectors. The search returns up to three passages with cosine similarity of at least 0.15. |
| Generate an answer | [answer.py](answer.py) sends the question and matching passages to Qwen. A decoding grammar restricts the output to one complete passage or `UNKNOWN`. |
| Verify and cite | The code checks for an exact match before attaching a citation. If retrieval finds nothing, it skips Qwen. Empty retrieval, `UNKNOWN` and unmatched output all yield the fallback answer and a null citation. |
| Display evidence | [ask.py](ask.py) prints the question, retrieved passages and scores as JSON. Supplying `--model` adds the answer and citation. |

## Extending the handbook

Add a Markdown file under [task4/docs](docs/) or edit an existing file. Start each section with a unique level-two heading followed by a short, self-contained procedure. The index rebuilds on each invocation, so rerunning the query picks up edits automatically.

## Limitations

TF-IDF works well when questions share words with the handbook. It can miss paraphrases, and a broad query such as “pump issues” can match both vibration and leaks. Exact quotation keeps the wording faithful but cannot guarantee that the selected passage fits the question. See the [design notes](../DESIGN.md#handbook-assistant) for production improvements.

## Run the Task 4 tests

```bash
python -m unittest discover -s task4 -t . -v
```

The tests exercise chunking, retrieval for all six procedures, missing matches, output validation and citation selection. They mock Qwen, so the model download is optional for testing. If you add a section, update the expected count and search cases in [test_retrieval.py](test_retrieval.py).
