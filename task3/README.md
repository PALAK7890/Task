# Equipment failure prediction

Run `python -m task3.evaluate` from the root after setup. The first run downloads and verifies [AI4I 2020](https://doi.org/10.24432/C5HS5C) (S. Matzka, UCI, CC BY 4.0). Delete the cached CSV to repeat verification.

The 10,000 synthetic observations contain 339 failures. The label describes failure at observation time. There is no forecast horizon. A seeded stratified 80/20 split preserves the rare class.

## Inputs

We discard UDI, product ID and all five failure flags. Those flags describe the outcome. Grade is one-hot encoded. Numeric inputs are standardized using training statistics. The temperature difference approximates thermal conditions. Torque times angular velocity gives watts. Squared kW lets regression capture a U-shaped risk curve. Wear times torque represents stress on a worn tool.

For example, the first row has grade M, air 298.1 K, process 308.6 K, 1551 rpm, torque 42.8 Nm and zero wear. It yields 10.5 K difference, roughly 6952 W and zero wear-load.
