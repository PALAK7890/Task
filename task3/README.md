# Equipment failure prediction

Run `python -m task3.evaluate` from the root after setup. The first run downloads and verifies [AI4I 2020](https://doi.org/10.24432/C5HS5C) (S. Matzka, UCI, CC BY 4.0). Delete the cached CSV to repeat verification.

The 10,000 synthetic observations contain 339 failures. The label describes failure at observation time. There is no forecast horizon. A seeded stratified 80/20 split preserves the rare class.

## Inputs

We discard UDI, product ID and all five failure flags. Those flags describe the outcome. Grade is one-hot encoded. Numeric inputs are standardized using training statistics. The temperature difference approximates thermal conditions. Torque times angular velocity gives watts. Squared kW lets regression capture a U-shaped risk curve. Wear times torque represents stress on a worn tool.

For example, the first row has grade M, air 298.1 K, process 308.6 K, 1551 rpm, torque 42.8 Nm and zero wear. It yields 10.5 K difference, roughly 6952 W and zero wear-load.

## Held-out results

[Full metrics](results.json) include confusion matrices ordered [[TN, FP], [FN, TP]]. Average precision (AP) has a random baseline near 0.034. Always predicting healthy already scores 96.6% accuracy.

| Model | AP | ROC AUC | Precision | Recall | F1 | False alarms | Missed |
|---|---:|---:|---:|---:|---:|---:|---:|
| Logistic | .472 | .944 | .186 | .882 | .307 | 263 | 8 |
| Forest | .874 | .982 | .921 | .853 | .885 | 5 | 10 |

At the fixed 0.5 cutoff I would pilot the forest. Logistic regression catches two more failures at the cost of 258 additional false alarms. Class balancing changes score calibration, so a 0.5 score should not be interpreted as a measured 50% risk.

## Overfitting

Forest AP falls from .996 to .874 and F1 from .968 to .885 despite a minimum of four samples per leaf. The gap suggests some overfitting. Logistic AP falls only from .490 to .472, but its lower AP suggests the linear boundary misses interactions. Just 68 test positives make recall noisy. Adjacent synthetic rows may share operating conditions. Validate across time and equipment before deployment.
