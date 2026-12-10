# Top-k Lazy FCA and its mathematical basis

For each query, I compare the record with every training example and rank the rules they generate. The [project assignment](https://github.com/Al-Toretto/lazy_fca_topk_ranking) specifies this local classification task. The choice of description determines what two records have in common.

## From records to rules

On Raisin, the smallest interval containing both values describes each numerical feature. On Voting, the description contains the known votes on which the two records agree. German Credit combines these operations, using intervals for numerical features and shared attribute-value pairs for categorical features.

A rule generated from training example $s$ predicts its class $c=y(s)$. I merge rules with identical premises and class labels. If the same premise occurs in both classes, I keep both rules so that their votes can reflect conflicting evidence.

For a rule predicting class $c$, let $P_c$ and $P_{1-c}$ denote the numbers of training records in the two classes. Of the records covered by the rule, $tp$ belong to class $c$ and $fp$ belong to the other class. Precision measures how often the rule is correct among the records it covers. Support measures how much of its own class it covers.

$$
\mathrm{precision}=\frac{tp}{tp+fp}, \qquad
\mathrm{support}=\frac{tp}{P_c}.
$$

The implementation also records the uncovered counts, class prior, lift and counterexample rate. Locality depends on the query and the rule premise, so identical premises receive the same locality score regardless of which training record generated them.

## Two ways to use counterexamples

### Filtering

I adapted the counterexample criterion from Masyutin et al. (2015) to the local rules generated for each query. The filter retains a rule if it covers at most 10% of the opposite class.

$$
\frac{fp}{P_{1-c}} \leq \alpha, \qquad \alpha=0.1.
$$

I rank the surviving rules by precision times locality. If none survive, the classifier uses the training proportion of class 1 as its vote share.

### Proposed ranking score

The proposed score uses the difference between the two class coverage rates. A rule receives zero if it covers an equal or larger fraction of the opposite class. Otherwise, precision and locality increase its score, while longer descriptions reduce it.

$$
s(r)=\max\left(0,\frac{tp}{P_c}-\frac{fp}{P_{1-c}}\right)
\frac{\mathrm{precision}(r)\,L(r,q)}{\sqrt{1+t_r}}.
$$

Here $L(r,q)$ denotes locality and $t_r$ counts numerical intervals and categorical conditions. I introduced this combination for the project. During greedy selection, I reduce each remaining score by up to 50% according to its largest Jaccard overlap with an already selected rule's training coverage. Two ablations remove the length penalty and the overlap penalty separately.

## Selection and prediction

Both selection strategies retain at most $k$ rules in total. In a shared pool, all candidates compete for the same places. With class quotas, each class initially receives half the available places, rounded down. The highest eligible score determines who gets an odd remaining place. Either class can fill unused places. At $k=1$, both strategies select the highest-scoring rule.

I use precision as the voting weight. The classifier predicts class 1 when rules supporting that class account for at least half the total weight. The separate abstention experiment also checks for weak or conflicting evidence.

## Experimental comparisons

I evaluated 11 ranking methods, including random selection and the counterexample filter, at $k=1,3,5,10$. Combining these budgets with both selection strategies gave 88 configurations. Retaining all candidates supplied the 89th.

On each of five splits, I used validation Macro-F1 to select an FCA configuration and one of four settings for each baseline. I then evaluated the selected models on the corresponding test set. The baselines were logistic regression, a decision tree, k-nearest neighbors and a random forest.

The supplementary analyses were conducted after reviewing the test results and should be considered exploratory.

## References
| Source | Role in the project |
|---|---|
| [Ganter & Wille, Formal Concept Analysis: Mathematical Foundations (1999)](https://doi.org/10.1007/978-3-642-59830-2) | The basic FCA terminology for objects, attributes and common descriptions. |
| [Ganter & Kuznetsov, Pattern Structures and Their Projections (2001)](https://doi.org/10.1007/3-540-44583-8_10) | The meet operation on structured descriptions. |
| [Kuznetsov, Pattern Structures for Analyzing Complex Data (2009), DOI 10.1007/978-3-642-10646-0_4](https://publications.hse.ru/data/2013/02/20/1306840761/Pattern%20Structures%20for%20Analyzing%20Complex%20Data.pdf) | The representation of mixed records as a pair of numerical and categorical descriptions. |
| [Kuznetsov, Fitting Pattern Structures to Knowledge Discovery in Big Data (2013)](https://economics.hse.ru/data/2014/05/19/1322069822/78800254.pdf) | The motivation for generating candidates locally when a query arrives. |
| [Masyutin, Kashnitsky & Kuznetsov, Lazy Classification with Interval Pattern Structures: Application to Credit Scoring (2015)](https://ceur-ws.org/Vol-1430/paper5.pdf) | The interval hull and the counterexample rate used in the filter below. |
| [Kaytoue, Kuznetsov & Napoli, Revisiting Numerical Pattern Mining with Formal Concept Analysis (2011)](https://ijcai.org/proceedings/2011/227) | The use of intervals to describe numerical patterns. |
