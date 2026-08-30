# Viva Questions and Answers

1. What is the problem type? Binary supervised text classification.
2. What is the target variable? `label`, with ham and spam classes.
3. Why use TF-IDF? It represents word importance while reducing the impact of very common terms.
4. Why use logistic regression? It is effective for sparse high-dimensional text features and provides probabilities.
5. Why stratify the split? To preserve the class ratio in train and test data.
6. Why report F1-score? It balances precision and recall when class counts differ.
7. What changed in model improvement? Bigrams and cross-validated C/class-weight settings.
8. What does ROC-AUC mean? Ranking quality across classification thresholds.
9. Future improvements? Multilingual modeling, calibration, drift monitoring, and feedback collection.
10. Is deployment verified? No live deployment is claimed; instructions are provided.
