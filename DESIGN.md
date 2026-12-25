# Design notes for Tasks 3 and 4

## Failure detection

### Assumptions made

The six input readings are available when a decision is made. The AI4I label describes failure at that moment. A stratified random split supports a comparison on this synthetic dataset, but it cannot establish how early the models could warn an operator.

### Trade-offs considered

Logistic regression is easier to interpret. The random forest can learn interactions between measurements. At a score cutoff of 0.5, the forest raised **258 fewer false alarms** but missed **two more failures** on the [test set](task3/README.md#results-on-the-test-set). The choice depends on the cost of a missed failure relative to an inspection.

### Production improvements

Define the required warning time with operators. Collect timestamped readings and failure histories, then test on later dates and unseen machines. Tune the cutoff on separate validation data using inspection and downtime costs. Track missed failures and false alarms per machine after deployment.

## Handbook assistant

### Assumptions made

The six [handbook sections](task4/docs/) are fictional. Each section contains a complete procedure, and a single passage should answer a supported question. Operators would need approved, current site documents for real equipment.

### Trade-offs considered

TF-IDF keeps retrieval small and local, but it can miss paraphrases. Rebuilding the index for each question keeps edits visible at little cost for six sections. Exact quotation prevents the model from adding instructions, yet it can still choose the wrong passage. For example, “What about pump issues?” could refer to either a leak or vibration.

### Production improvements

Version the approved documents, store the index with its encoder and rebuild it when documents change. Test with labeled questions, including paraphrases and unsupported requests. Measure how often the correct section appears in the top three, how often the answer cites the right section and when the assistant should decline. Ask for clarification on ambiguous questions and refer unresolved cases to a qualified reviewer.
