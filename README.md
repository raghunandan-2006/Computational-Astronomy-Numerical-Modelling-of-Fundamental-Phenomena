# Astronomy basics with Python

## Purpose
A small self-study exercise that connects introductory astronomy concepts to programming, plots and numerical checks.

1. **Orbits and scales:** use the eight planets' rounded Solar System distances/periods to evaluate Kepler's third law (P^2 approximately equals a^3 in Earth years and AU, for objects orbiting the Sun when their mass is small relative to the Sun).
2. **Parallax:** illustrative positive parallaxes in milliarcseconds; distance in parsecs = 1,000/parallax_mas. Inverting small/noisy parallaxes can be biased, so this exercise assumes effectively exact, high-SNR examples.
3. **Brightness:** distance modulus m - M = 5 log10(d/10 pc) without extinction.
4. **Stellar temperature and luminosity:** ideal Planck blackbody curves, Wien peak wavelength proportional to 1/T, luminosity scaling L/Lsun = (R/Rsun)^2 (T/5772 K)^4. The temperature-luminosity scatter is synthetic, not an observed Hertzsprung-Russell diagram.
5. **Redshift:** z = observed wavelength / emitted wavelength - 1; use illustrative shifts of an H-alpha line. This exercise does not infer cosmological distances or distinguish Doppler from cosmological redshift.

## Data and provenance
Planet distances and orbital periods: NASA NSSDC, Planetary Fact Sheet (Metric), https://nssdc.gsfc.nasa.gov/planetary/factsheet/ (rounded table values). The distances approximate semi-major axes; compare the Kepler approximation and discuss small discrepancies. All star/parallax/temperature/radius/redshift values are explicitly illustrative (not observed).
Parallax definition: NASA, https://www.nasa.gov/space-science-and-astrobiology-at-ames/interesting-fact-of-the-month-current/interesting-fact-of-the-month-2019/
Physical constants: scipy.constants. The simple stellar formula uses 5772 K as the solar effective-temperature normalization.

## Run
Run run.py or Colab.ipynb. Four CSV tables, three plots and diagnostic checks should be created in results/.

## Limits
This is a foundation exercise, not an advanced astronomy research project. It avoids claims about actual stellar populations, galaxy evolution or inferred star ages.

## Setup

Run from the folder containing run.py:

```bash
python -m pip install -r requirements.txt
python run.py
```

This is an AI-assisted educational reference implementation. Reproduce the results and document your personal contributions before presenting it as portfolio work.
