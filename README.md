<p align="center"><img src="docs/banner.svg" alt="BMI Calculator banner" width="100%"></p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.10%2B-8B5CF6">
  <img alt="GUI" src="https://img.shields.io/badge/GUI-Tkinter-241743">
  <img alt="Tests" src="https://img.shields.io/badge/tests-unittest-34D399">
  <img alt="License" src="https://img.shields.io/badge/license-MIT-blue">
</p>

# BMI Calculator

A polished desktop **Body Mass Index** calculator built with Python and Tkinter — Abid Hasan's very first project (1st year, 1st semester), upgraded to a premium, tested, downloadable app while keeping its original kg + inches flow.

<p align="center"><img src="images/ai-generated-bmi-calculator-illustration.svg" alt="AI-generated illustration of the BMI Calculator" width="560"></p>
<p align="center"><em>AI-generated illustration — not a real screenshot.</em></p>

## Download

Grab the ready-to-run Linux build from the **[latest-demo release](https://github.com/hasan2733/bmi_calculator_project/releases/tag/latest-demo)**, unzip it, and run `./bmi-calculator`. No Python install needed.

## Features

- **Flexible units** — weight in kg or lb; height in inches, centimetres, or metres
- **Instant result** — BMI value, WHO category, and a colour-coded gauge with a marker
- **Healthy weight range** for your height, shown with every result
- **Friendly validation** — clear messages for empty, non-numeric, negative, or unrealistic input (including the classic cm-typed-as-inches mistake)
- **Keyboard friendly** — press Enter to calculate
- **Tested core** — all maths lives in `bmi_core.py` with unit tests; the GUI is a thin shell

## How it works

```text
BMI = weight (kg) / height (m)^2        height (m) = height (in) x 0.0254
```

| BMI range | Category |
| --- | --- |
| Below 18.5 | Underweight |
| 18.5 – 24.9 | Normal weight |
| 25.0 – 29.9 | Overweight |
| 30.0 – 34.9 | Obesity class I |
| 35.0 – 39.9 | Obesity class II |
| 40.0 and above | Obesity class III |

> BMI is a screening guide for adults, not a diagnosis and not medical advice.

## Run from source

Requires Python 3.10+ with Tkinter (bundled on Windows/macOS; on Debian/Ubuntu: `sudo apt install python3-tk`).

```bash
git clone https://github.com/hasan2733/bmi_calculator_project.git
cd bmi_calculator_project
python Bmicalculator.py
```

Run the tests:

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
Bmicalculator.py    Tkinter interface (entry point)
bmi_core.py         Pure BMI logic: unit conversion, categories, validation
tests/              Unit tests for the core logic
docs/banner.svg     README banner
images/             AI-generated showcase illustration (labelled)
```

## Author

**Abid Hasan** — CSE, Southeast University
[Portfolio](https://abidhasan27.me) · [GitHub](https://github.com/hasan2733) · [LinkedIn](https://www.linkedin.com/in/abid-hasan-592083282)

⭐ This was my very first project — feedback and suggestions are always welcome!
