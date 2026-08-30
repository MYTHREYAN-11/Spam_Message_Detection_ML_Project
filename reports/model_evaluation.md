# Model Evaluation

A stratified 80/20 split with `random_state=42` was used. The test set was held out until final evaluation.

```text
          Accuracy  Precision  Recall     F1  ROC-AUC
Baseline    0.9671     0.9899  0.7481 0.8522   0.9905
Improved    0.9816     0.9516  0.9008 0.9255   0.9933
```

## Improved model classification report
```text
              precision    recall  f1-score   support

         ham       0.99      0.99      0.99       903
        spam       0.95      0.90      0.93       131

    accuracy                           0.98      1034
   macro avg       0.97      0.95      0.96      1034
weighted avg       0.98      0.98      0.98      1034

```

The improved model uses TF-IDF unigrams plus bigrams and selects logistic-regression hyperparameters using 5-fold cross-validation with F1 scoring. Baseline F1 was 0.8522; improved F1 was 0.9255. The model improved on F1 in this held-out evaluation.
