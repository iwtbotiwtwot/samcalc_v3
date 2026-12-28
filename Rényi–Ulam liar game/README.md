# One lie, thirty questions

**Pick a secret integer from 1 through 32,207,208.** Answer at most 30 questions of the form “Is it at most this number?” You may lie once. An adaptive strategy always identifies your number. Add one more candidate and every strategy can fail.

[Read the six-page paper](paper/Duck_Ordered_Search.pdf) · [See all capacities](certificates.csv) · [Review the proposed OEIS extension](OEIS-extension.md)

## Play offline

From this directory, run the following with Python 3.10 or newer. No packages, network or model required.

```sh
python3 play.py 8
python3 play.py 30
```

The eight-question game covers 1 through 22. Try the answers **no, yes, no, no, no, yes, yes, no**. The secret is 18 and question two was the lie. The companion Puck game uses labels starting at zero, so the same play there identifies 17.

## Verify the maximum

```sh
python3 verify.py
python3 audit.py
python3 test_evidence.py
```

The first checker starts from the claimed capacity and the next larger size at every index 0–30. It checks 126,323 winning and 67,808 losing states. The second reconstructs transitions from separate runs of candidates in increasing depth, then uses a direct minimax search through nine questions. Neither checker imports the solver. The tests change each certificate and one term in temporary copies and require both checkers to reject those changes.

[win.txt](win.txt) and [lose.txt](lose.txt) share proof rows across levels. Each line contains five integers in the order **questions remaining, leading spent, fresh, trailing spent, prefix size**. Fresh numbers agree with all answers so far. Spent numbers disagree once. For a winning row both replies at that cut must win. For a losing row the no branch at that cut and the yes branch one place later must lose. Moving the cut right makes yes harder and no easier. These two failures cover every possible first question. The last remaining number can be identified immediately.

[certificates.csv](certificates.csv) gives the root checks, including base cases settled by counting. A blank in the final column means that independent small-game minimax enumeration was outside the chosen range. Both proof tables cover every index.

## Rebuild everything

```sh
python3 sequence.py
bash reproduce.sh
sha256sum -c SHA256SUMS
```

The Python program computes the complete [b-file](b325908.txt) from scratch. The shell script also requires Bash, a C++17 compiler (default g++), awk and cmp. It compiles [solve.cpp](solve.cpp) in a temporary directory and requires byte equality of the terms and both proof tables. The generator targets depths 0–30. Keep assertions enabled. Running the generator manually in this folder would replace its two output tables.

For the paper, run pdflatex on [Duck_Ordered_Search.tex](paper/Duck_Ordered_Search.tex) in the paper directory with newpx and TikZ available. The PDF is included. The mathematical evidence is independent of the typesetting environment.

## Origin and scope

The ordered one-lie game is [OEIS A325908](https://oeis.org/A325908), entered by Mikhail Tikhomirov in 2019. The calculation reproduces the retrieved indices 0–19 and proposes 20–30. It uses adaptive threshold comparisons, with at most one false answer. Arbitrary subsets and forced lies are different rules.

Duck session DRX-000116, 20261228T032906Z, peer THREE, developed the endpoint method and finite search in results THREE-34, THREE-35 and THREE-38. The underlying endpoint.py and depth.cpp source SHA-256 values at review were respectively
`1a3afa8924cf2a5ab7f47ce2fca1d0cd40a7b936f2bd00ce63e764090683c84d`
and `af10e372ee798c8bed6c6c0cabe7b961977bdc3db855a7d976be6e0d016ec7a8`.
The original depth log reached 28. The implementations here add bracketed search near a predicted split and export proofs through 30. The certificates use only integer comparisons and induction. A wrong prediction affects speed only.

See the [repository licensing guide](../LICENSING.md) for software, paper and numerical data terms.
