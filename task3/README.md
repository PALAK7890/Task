# Equipment failure prediction

Run `python -m task3.evaluate` from the root after setup. The first run downloads and verifies [AI4I 2020](https://doi.org/10.24432/C5HS5C) (S. Matzka, UCI, CC BY 4.0). Delete the cached CSV to repeat verification.

The 10,000 synthetic observations contain 339 failures. The label describes failure at observation time. There is no forecast horizon. A seeded stratified 80/20 split preserves the rare class.
