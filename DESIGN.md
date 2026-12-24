# Assumptions and trade-offs

## Failure detection

Assume measurements are available when the decision is made. The synthetic data and random split make a reproducible comparison possible but do not establish future performance. The forest handles interactions well at the expense of interpretability. In production, define a lead time, collect timestamped equipment histories, hold out later periods and unseen assets, and tune the alert threshold on validation data using missed-failure and inspection costs. Monitor drift and false alarms per asset.

## Handbook assistant

These fictional procedures demonstrate retrieval only. Real industrial work requires approved site procedures. Lexical embeddings keep the example local and inspectable but can miss paraphrases. Exact quotation sacrifices synthesis and can still select the wrong section. For example, “What about pump issues?” selected the leak procedure even though vibration was also plausible.

Before deployment, ask for clarification on ambiguous queries, version approved documents and persist the index with its encoder. Compare semantic embeddings against this baseline using labeled recall@3, citation correctness and abstention on unsupported questions. Route uncertain cases to a qualified reviewer.
