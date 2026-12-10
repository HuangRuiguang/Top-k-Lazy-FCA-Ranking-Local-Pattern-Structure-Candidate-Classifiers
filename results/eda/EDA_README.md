# Exploratory data analysis

I checked class counts, missing values and duplicate records across each full dataset. Distributions, correlations and outlier summaries use only the training partition for seed 0. I retained observations flagged as outliers.

## Raisin

900 records, 7 features and 0 missing or unknown entries. Class 0 contains 450 records and class 1 contains 450.

Repeated rows beyond the first occurrence: 0. Feature patterns with conflicting labels: 0. Patterns shared by training and test sets under a row-wise split: 0.

Kecimen is class 0 and Besni is class 1. Each rule uses seven numerical intervals. The correlation plot shows which measurements may convey similar information.

## Congressional Voting Records

435 records, 16 features and 392 missing or unknown entries. Class 0 contains 267 records and class 1 contains 168.

Repeated rows beyond the first occurrence: 93. Feature patterns with conflicting labels: 0. Patterns shared by training and test sets under a row-wise split: 14.

Grouping identical feature patterns kept each pattern in a single partition. The training figures use this grouped split.

Democrats are class 0 and Republicans are class 1. A question mark denotes an unknown vote. The main analysis keeps the record and omits that vote. A separate comparison encodes it explicitly. Different legislators can share the same voting pattern.

## German Credit

1000 records, 20 features and 0 missing or unknown entries. Class 0 contains 700 records and class 1 contains 300.

Repeated rows beyond the first occurrence: 0. Feature patterns with conflicting labels: 0. Patterns shared by training and test sets under a row-wise split: 0.

Good credit risk is class 0 and bad credit risk is class 1. A2, A5, A8, A11, A13, A16 and A18 are numerical. The other fields are categorical. The evaluation records Macro-F1, bad-risk recall and misclassification cost with a 5:1 cost ratio.
