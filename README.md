# Industrial maintenance assessment

* [Task 3](task3) compares failure classifiers on UCI AI4I.
* [Task 4](task4) answers maintenance questions with cited handbook excerpts.

Run commands from the repository root using Python 3.12.

## Setup

Tested on Linux x86-64 with Python 3.12 and SQLite extension loading enabled. Allow about 1 GB free for model weights and dependencies, plus memory for inference.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r task3/requirements.txt
python -m pip install --extra-index-url https://abetlen.github.io/llama-cpp-python/whl/cpu -r task4/requirements.txt
python -m unittest discover -v
```

The extra index supplies CPU wheels. If no wheel matches your platform, install CMake and a C++ compiler before building llama-cpp-python. Each task also works independently with its own requirements.

## Review the submission

```bash
python -m task3.evaluate
python -m task4.ask "pump vibration"
# After downloading the weights as described in task4/README.md
python -m task4.ask "What should I record for unusual pump vibration?" --model qwen.gguf
```

See [benchmark output](task3/results.json), [sample answer](task4/example.json) and [assumptions, trade-offs and production improvements](DESIGN.md).
