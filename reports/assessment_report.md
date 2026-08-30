# Spam Message Detection - Assessment Report

## Problem identification
- Problem statement - classify an SMS message as legitimate ham or unwanted spam.
- Objective - build a reproducible text-classification system that predicts the class of a new message.
- Target variable - `label`, encoded as 0 for ham and 1 for spam.
- Input feature - raw SMS message text.
- ML task - supervised binary classification.
- Importance - spam filtering reduces unwanted communication and exposure to potentially harmful messages.
- Expected output - predicted class and probability.

## Dataset overview
- Rows after duplicate removal - 5,169
- Target distribution - ham 4,516, spam 653
- Missing values after cleaning - none in modeling columns.
- Duplicate handling - exact duplicate rows removed.
- Outliers - message lengths were inspected; extreme lengths were retained because they are valid text observations.

## Preprocessing rationale
Lowercasing and accent stripping reduce superficial vocabulary variation. TF-IDF creates weighted numeric features, while unigrams and bigrams capture individual words and short phrases. A stratified split preserves class proportions. Numerical scaling is not required for the sparse TF-IDF representation.
