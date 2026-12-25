# Rules of Machine Learning

Source: [Martin Zinkevich, Google for Developers](https://developers.google.com/machine-learning/guides/rules-of-ml), reviewed 25 December 2026.

## Study notes

- Rule 1: a useful product can start without ML; collect evidence and establish a simple baseline first.
- Rules 2, 4, 5: define measurements early, keep the first model understandable, and test the data and serving pipeline independently of model training.
- Rules 8–10: monitor data freshness and silent failures. A prediction service can appear functional even when input data is stale or missing.
- Rules 13–14: a directly measurable objective and interpretable first model make debugging easier.
- Training-serving skew: compare the features available during training with the features actually available at prediction time.

## Practical example

For bank customer churn, first establish a baseline from historical churn rates. Use data available strictly before each prediction timestamp. Compare a simple logistic regression with a tree-based classifier using a time-based validation split; report PR-AUC, recall and calibration when the positive class is rare. Keep the final test set untouched until model selection is complete.

## Critical discussion

Starting simple is useful, but a single convenient metric may conceal poor calibration, unfair subgroup outcomes, or harmful business actions. A performance measure should be checked against additional quality and safety constraints.

Personal reflection to complete: Which rule would have prevented a weakness in one of your Task 3 churn plans?
