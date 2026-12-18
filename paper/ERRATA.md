# Errata for the submitted paper

`bua340-term-paper.pdf` is the version as submitted and is left unchanged. These are the corrections to make if the paper is reissued. All numbers in the paper were checked against the notebook and match; the issues are text only.

| Page | Issue | Fix |
| --- | --- | --- |
| 1 | Author name spelled "Hermann" | "Herrmann" |
| 3 | Missing space: "two-stage least squares.The sample" | Add a space after the period |
| 3 | "produces extremely large first-stage F-statistic" | "produces an extremely large first-stage F-statistic" |
| 5-6 | Task 3 shows the first-stage equation (`p401 = pi0 + pi1 e401 + ...`) and its definitions as the OLS model | Replace with `net_tfa = b0 + b1 p401 + b2 age + b3 inc + b4 educ + b5 marr + b6 fsize + e` and define b1 as the OLS coefficient on p401 |
| 5, 6 | Task 3 intro says "I estimated"; the rest of the paper says "we" or uses passive voice | "we estimated" |
| 6 | Difference of OLS and IV given as "approximately $5,344" | Correct (11,964.978 - 6,621.339 = 5,343.639) |
| n/a | Notebook labeled the no-controls IV "Task 2 candidate"; the paper's Task 2 is the weak-instrument check | Notebook relabeled; the no-controls IV ($27,763) is not in the paper |
