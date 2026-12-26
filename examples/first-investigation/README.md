# Can two different journeys end at the same number?

[Home](../../README.md) · [How the digits arise](../../docs/README.md)

Run the commands below from the top of the repository. Use Python 3.12 on Linux. No packages or credentials are needed.

## 1. See the arithmetic

```sh
python3 examples/first-investigation/measure.py
```

Four readings come in time order. Multiply them by **−23, −21, 9 and 27**, respectively, and add the products. SAM calls this the work integer. Page 2 of the [illustrated guide](../../docs/SAM_Native_Arithmetic_Foundations_20261226_rev5.pdf) derives these weights.

| Readings | Work | Position on the 54-step wheel | Direction after quarter turns |
| --- | ---: | ---: | --- |
| (0, 0, 0, 1) | 27 | 27 | −i |
| (0, 0, 0, −1) | −27 | 27 | i |

Start facing right. Each positive step turns you a quarter turn counterclockwise. Four steps return you to the start. So 27 steps leave three turns after full revolutions, pointing down (−i). Going backward by 27 points up (i).

## 2. Check every record

The last line should read

```text
81 records, 54 wheel positions, 81 distinct pairs. All 81 records recovered.
```

[measure.py](measure.py) generates every length-four record with digits −1, 0 and 1. It calls SAMcalc to compute each work integer and decode each pair. The decoder needs only the wheel position reduced modulo 27, the phase and the known length. It compares the recovered digits with the original every time.

The recovered object is the four-digit record. Where a digit is zero, the original pair of face signs could still be either two pluses or two minuses.

## 3. See Duck coordinate the same work

```sh
python3 examples/first-investigation/demo.py
```

[demo.py](demo.py) gives Duck a [target](target.md) and a temporary workspace. Duck starts two copies of a [scripted peer](peer). ONE calls `compare()` and TWO calls `count()`. Duck collects both reports. The demo checks the combined report, prints it and removes its temporary workspace.

The calculations are real. The division of labor is scripted, so editing the target alone will not change the calculations. To explore a different pair, change the tuples in `compare()` and run step 1. The demo checks the original example.

[How to set up live peers](../../Duck/README.md) · [More calculator examples](../../SAMcalc/README.md)
