# Assumptions and trade-offs

## Failure detection

Assume measurements are available when the decision is made. The synthetic data and random split make a reproducible comparison possible but do not establish future performance. The forest handles interactions well at the expense of interpretability. In production, define a lead time, collect timestamped equipment histories, hold out later periods and unseen assets, and tune the alert threshold on validation data using missed-failure and inspection costs. Monitor drift and false alarms per asset.
