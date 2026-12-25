# Task 3 · Equipment failure prediction

**Can sensor readings distinguish a failed machine from a healthy one?** This project trains logistic regression and random forest on the same observations and compares the alerts each model would raise.

The target is `Machine failure` at the time of measurement (`1` for failure, `0` for healthy). The dataset has no lead time, so the results measure detection at that moment. They cannot establish how far in advance a failure could be predicted.

## Run the comparison

Use the [Python 3.12 environment](../README.md#get-started) and run these commands from the repository root.

```bash
python -m pip install -r task3/requirements.txt
python -m task3.evaluate
```

On the first run, [data.py](data.py) downloads the [AI4I 2020 Predictive Maintenance Dataset](https://doi.org/10.24432/C5HS5C) by S. Matzka from UCI ([CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)). It checks the archive's SHA-256 digest before extracting `task3/ai4i2020.csv`. Later runs reuse that file.

The command trains both models and prints JSON. To save a new run for comparison with the [recorded results](results.json), redirect the output to a separate file.

```bash
python -m task3.evaluate > my-results.json
```

## Sample inputs and outputs

Run [examples.py](examples.py) to reproduce the [two predictions per model](example.json). It uses the benchmark split and takes the first healthy and first failed test rows before looking at model scores.

```bash
python -m task3.examples
```

| Actual status | Grade | Air (K) | Process (K) | Speed (rpm) | Torque (N·m) | Wear (min) | Logistic score | Forest score |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Healthy | L | 300.5 | 309.8 | 1,345 | 62.7 | 153 | 0.9767 | 0.1378 |
| Failed | L | 303.7 | 312.1 | 1,363 | 51.8 | 90 | 0.7751 | 0.7518 |

At the 0.5 cutoff, logistic regression raises a false alarm on the healthy reading. Both models detect the failure in the second reading. The JSON separates the six inputs from the actual label and each model's score and alert.

## Feature engineering

The dataset contains 10,000 synthetic observations, including 339 failures. The loader excludes row and product identifiers. It also excludes the five failure-mode flags because they reveal information about the outcome.

[features.py](features.py) adds four columns to the original inputs.

| Feature | Calculation | Reason |
| --- | --- | --- |
| `delta_k` | Process temperature − air temperature | Measures how far the process temperature rises above ambient. |
| `watts` | Torque × rpm × 2π / 60 | Combines torque and speed into shaft power. |
| `power_squared` | (Watts / 1,000)² | Lets logistic regression model higher risk at both low and high power. |
| `wear_load` | Tool wear × torque | Captures the combination of a worn tool and high torque. |

For the healthy example above, the temperature difference is 9.3 K, shaft power is about 8,831 W and `wear_load` is 9,593.1 N·m·min.

## How the comparison works

1. [evaluate.py](evaluate.py) splits the rows into 8,000 training and 2,000 test examples with seed 42. Stratification keeps the failure rate similar in both sets.
2. Each [model pipeline](models.py) fits its grade encoder and numeric scaler on the training set. Both models use the same features and split.
3. Logistic regression weights classes inversely to their frequency. The random forest uses 250 trees, rebalances class weights for each bootstrap sample and requires at least four observations per leaf.
4. Both models flag a row when the failure score is at least 0.5. Class weighting affects calibration, so this cutoff does not imply a measured 50% chance of failure.

## Results on the test set

| Model | Accuracy | Precision | Recall | F1 | Average precision | ROC AUC |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Logistic regression | 86.45% | 18.58% | 88.24% | 0.307 | 0.472 | 0.944 |
| Random forest | 99.25% | 92.06% | 85.29% | 0.885 | 0.874 | 0.982 |

Only 68 of the 2,000 test rows contain failures. A classifier that always predicts healthy would score **96.6% accuracy** while missing every failure. Precision is the share of alerts that were correct. Recall is the share of failures the model caught.

| Model | Failures caught | Failures missed | False alarms | Healthy rows correctly cleared |
| --- | ---: | ---: | ---: | ---: |
| Logistic regression | 60 | 8 | 263 | 1,669 |
| Random forest | 58 | 10 | 5 | 1,927 |

**I would pilot the random forest if staff time for inspections is limited.** At this cutoff, logistic regression catches two additional failures but raises 258 extra false alarms. If missed failures carry a high cost, compare thresholds on a separate validation set before deciding.

### Reading the JSON

The top-level keys are `logistic` and `forest`. Each contains `train` and `test` metrics. For example, `forest.test.confusion` contains the following matrix.

```json
[[1927, 5], [10, 58]]
```

Rows represent actual status and columns represent predicted status, with healthy first in both. The top right value counts false alarms. The bottom left counts missed failures.

## Overfitting and limitations

Average precision (AP) summarizes how well the model ranks failures across score thresholds. The test set's failure rate of 0.034 gives a baseline for random ranking.

| Model | Training AP | Test AP | Training F1 | Test F1 |
| --- | ---: | ---: | ---: | ---: |
| Logistic regression | 0.490 | 0.472 | 0.283 | 0.307 |
| Random forest | 0.996 | 0.874 | 0.968 | 0.885 |

The forest's larger drop suggests some overfitting, though its test AP remains higher. Logistic regression has a smaller gap but may miss interactions between readings. With only 68 test failures, a few cases can change recall noticeably. A random split of synthetic observations also cannot establish performance on future dates or unseen machines. See the [production validation plan](../DESIGN.md#failure-detection).

## Run the Task 3 tests

```bash
python -m unittest discover -s task3 -t . -v
```

These tests check input selection, missing readings, feature calculations, sample selection and the alert cutoff without downloading the dataset.
