# Industrial maintenance · AI developer assessment

Two independent Python projects explore how to detect equipment failures and answer questions about maintenance procedures.

| Project | What it does | Sample inputs and outputs |
| --- | --- | --- |
| [Task 3 · Equipment failure prediction](task3/README.md) | Compares logistic regression and random forest on 10,000 synthetic machine observations from UCI. | [Sensor readings and predictions](task3/example.json) · [Training and test metrics](task3/results.json) |
| [Task 4 · Maintenance handbook assistant](task4/README.md) | Searches six handbook sections and uses a local language model to quote a relevant procedure with its source. | [Cited answer](task4/example.json) · [Question outside the handbook](task4/unsupported.json) |

The [design notes](DESIGN.md) cover assumptions, trade-offs and production improvements for both tasks.

## Get started

These commands use **Python 3.12** and Bash on Linux x86-64. Run all commands from the repository root, the directory containing `task3/` and `task4/`.

```bash
git clone https://github.com/PALAK7890/Task.git
cd Task
python3.12 -m venv .venv
source .venv/bin/activate
```

Choose either project or run both in the same environment. Neither requires an API key.

### Task 3 · Train and compare the models

```bash
python -m pip install -r task3/requirements.txt
python -m task3.evaluate
```

The first run downloads the dataset from UCI. The command prints JSON metrics for both models. On the 2,000 test rows, the random forest caught **58 of 68 failures with 5 false alarms**. Logistic regression caught **60 with 263 false alarms**.

Run `python -m task3.examples` to see both classifiers score the same two test readings. The [Task 3 guide](task3/README.md) explains the features, evaluation method and overfitting analysis.

### Task 4 · Search the handbook and generate an answer

```bash
python -m pip install --extra-index-url https://abetlen.github.io/llama-cpp-python/whl/cpu -r task4/requirements.txt
python -m task4.ask "sensor drift"
```

This first query prints the matching passages and their scores. For the full retrieval-augmented generation (RAG) demo, [download and verify the Qwen model](task4/README.md#download-the-model), then run the following command.

```bash
python -m task4.ask "What should I record for unusual pump vibration?" --model qwen.gguf
```

The response includes the retrieved text, an answer and a citation. The handbook contains fictional examples for the assessment.

## Run the tests

With both sets of dependencies installed, run the full suite. The tests use small fixtures and mock model generation, so they require neither the UCI download nor the Qwen weights.

```bash
python -m unittest discover -v
```

To test just one project, follow the [Task 3 test instructions](task3/README.md#run-the-task-3-tests) or the [Task 4 test instructions](task4/README.md#run-the-task-4-tests).
