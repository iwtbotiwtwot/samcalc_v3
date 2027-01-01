# Duck Essentials 1.3.0 · SAMcalc 4.3.0
Use one line at a time at the new Duck prompt. For a language model, put only commands in the code block and label predictions separately. No commands require a paid service. Export full includes lab answers. Use digits 80 to show 80 places on the new interval commands. They display up to 100 decimal places, with 420 fractional trits internally. Width matters even when many places are printed.

## Native special functions and constants
Plain rational or decimal inputs only, with denominator up to 100000000.
- gamma 1/3, loggamma 1/2 (log of absolute gamma), digamma 1/2. Magnitude <=100 except poles.
- gammainc 1/2 1 gives the upper incomplete gamma for 0<a<=100, 0<=x<=4.
- erf 1, erfc 1, airyai 0, airybi 0, fresnelc 1, fresnels 1, ei -1. Magnitude <=4. Ei excludes zero. Fresnel integrates cos(t^2) or sin(t^2) from zero without pi normalization.
- besselj 0 1 and besseli 0 1 accept integer orders 0..64 and |x|<=4. bessely 0 1 accepts orders 0..16 and 0<x<=4.
- li2 1/2 uses the real dilogarithm on [-1,1]. agm 1 2 takes two positive values <=100.
- zeta 3 takes integer order 2..32. dirichlet -7 evaluates L(2,chi_D) for D=-3,-4,-7,-8.
- constant catalan. Also euler (Euler-Mascheroni), gompertz, gauss, lemniscate (full length), sierpinski and weierstrass.

## Exact integers
- factorial 60, multifac 15 3, doublefac 15, choose 100 40, fib 100, lucas 100. Nonnegative indices up to 10000. Multifactorial stride positive.
- iroot 513 3 returns floor root, remainder and exactness. Nonnegative operand, degree 1..10000. squaretest 81, perfectpower -125, gcdext 21 55, lcm 12 18.
- Unsigned bit operations, lowest bit at index 0. popcount 1023, hamdist 123 456, bitlength 123, bitmask 16, bitset 12 0, bitclear 13 0, bitflip 13 1, bittest 13 1, scan0 7 0, scan1 24 0. Last argument on scans is first index to inspect.

- pihex 1000 64 extracts 64 hexadecimal digits of pi after 1000 skipped fractional hex digits using integer BBP bounds. Offset 0..1000000, count 1..512.

## Optional gmpy2 backend
- fastspectrum 1024 computes the same distribution as spectrum 1024 via GMP integers.
- mp 128 nearest sqrt 2. Precision 2..32768 bits. Rounding nearest, up, down, zero, away. Optional exponent range as in mp 50 up range -20 20 exp 50. Check flags. Inputs are rounded to the selected format. A rounded value is not an interval.
- mp 80 nearest next_above 1. Also next_below and next_toward. Other real verbs include add sub mul div sqrt gamma gamma_inc lngamma digamma log exp sin cos ai erf erfc j0 j1 y0 y1 jn yn agm zeta eint li2 const_pi const_euler const_catalan.
- mp 128 nearest c.div 1 1 2 0. Complex arguments are real imaginary pairs. c.add c.sub c.mul c.div c.sqrt c.log c.exp c.sin c.cos use nearest rounding.
- mp 256 nearest random 42 5 generates five reproducible simulation samples with seed 42.
