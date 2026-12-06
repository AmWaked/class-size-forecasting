# Class Size Forecasting

A capstone project for forecasting enrollment in the UNO computer-science degree progression using a Markov chain model and an interactive Streamlit dashboard.

## Overview

This project models student movement across four states:

- CS1
- CS2
- CS3
- Done

The current forecasting logic uses a fixed transition matrix in which:

- 20% of students remain in their current course state
- 80% move to the next state
- students in Done remain in Done

The app allows a user to enter current enrollment counts, choose a forecast horizon from 1 to 12 semesters, and view the projected enrollments in a table and chart.

## Features

- Interactive Streamlit interface for enrollment forecasting
- Markov-chain forecast for course progression states
- Input validation for:
  - non-negative integer enrollment counts
  - valid state names
  - valid probability matrix rows
  - forecast horizon bounds
- Projected enrollment table and line chart output
- Unit tests covering model behavior and validation rules

## Quick start

### 1) Create and activate a virtual environment

On Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

<<<<<<< HEAD
### 2) Install dependencies
=======
The Streamlit application provides three forecasting models developed across the project milestones.

**Milestone 1 — Four-State Baseline:** Users can enter initial enrollment counts for CS1, CS2, CS3, and Done, select a forecast horizon of 1–12 semesters, and view projected enrollment in a table and chart. The model uses fixed transition probabilities: 20% remain in the current state and 80% advance to the next state, while students in Done remain there.

**Milestone 2 — Eleven-Course Forecast:** The application forecasts enrollment across 11 Computer Science courses using a prerequisite-based Markov model. Users can edit course progression probabilities and generate a four-semester forecast, including a transition matrix, enrollment table, and line chart. Starting enrollment values are synthetic.

**Milestone 3 — Branching Markov Forecast:** The application models students progressing through CS1, CS2, and CS3 before entering two parallel course pathways: CS4 → CS6 and CS5 → CS7. Users can select a forecast horizon of 1–12 semesters and generate a nine-column forecast displayed in a table and line chart. Starting enrollment and transition probabilities are fixed and hypothetical.

All three models are proofs of concept and do not currently use actual UNO enrollment restates. Choose a forecast horizon of 1–12 semesters to view the projected
enrollment records.
>>>>>>> 47e8acee3086b0a46e83064d7e071df6022da0fc

```powershell
python -m pip install -r requirements.txt
```

<<<<<<< HEAD
### 3) Run the app
=======
### Code Milestone 3 — November 2026

Milestone 3 introduces a branching Markov forecasting model that allows students to progress through two parallel course pathways after completing CS3.

The model begins with CS1 → CS2 → CS3 and then separates into two branches:

- **Branch 1:** CS4 → CS6 → Done CS6
- **Branch 2:** CS5 → CS7 → Done CS7

Students completing CS3 enter both branches, allowing the model to forecast enrollment across multiple course pathways.

#### Implemented Features

- Developed two additional Markov transition matrices for the branching course pathways.
- Combined the original Markov chain and both branches into one forecasting function.
- Generated a nine-column NumPy array containing forecast results for each semester.
- Integrated the branching forecasting function into the Streamlit application.
- Allowed users to select a forecast horizon of 1–12 semesters.
- Displayed projected enrollment in a table and line chart.
- Maintained the Milestone 1 and Milestone 2 forecasting demonstrations.

#### Forecast Output

The model produces forecasts for seven courses (CS1, CS2, CS3, CS4, CS6, CS5, and CS7) and two cumulative branch-completion states (Done CS6 and Done CS7).

#### QA Testing and Validation

The Milestone 3 branching forecast was tested using forecast horizons of 1, 4, and 12 semesters. The application returned one forecast row per requested semester and nine forecast values per row in the expected order: CS1, CS2, CS3, CS4, CS6, CS5, CS7, Done CS6, and Done CS7.

The expected values for the first two semesters of the four-semester forecast were verified:

- Semester 1: 25, 105, 90, 80, 0, 80, 0, 0, 0
- Semester 2: 6.25, 50.25, 91.5, 104, 48, 84, 68, 0, 0

Automated tests also verify the forecast dimensions, course-label ordering, expected calculations, and that forecast values remain finite and non-negative.

The Streamlit integration was manually tested to confirm that forecast results are displayed in both the table and line chart.

#### Model Assumptions and Limitations

- Starting enrollment is synthetic and fixed at 100 students each in CS1, CS2, and CS3.
- Transition probabilities are fixed and hypothetical rather than estimated from historical UNO enrollment data.
- Each student completing CS3 enters both modeled branches, so row totals can exceed the original 300 students.
- Done CS6 and Done CS7 represent cumulative branch-completion counts rather than course enrollment.
- The Streamlit interface restricts forecasts to 1–12 semesters; the forecasting function itself relies on the interface to enforce this range.
- The model remains a proof of concept and should not be interpreted as a validated prediction of actual UNO enrollment.

### Code Milestone 2 — November 2026

Milestone 2 introduces an 11-course Markov enrollment forecasting model for the UNO Computer Science degree plan.

#### Implemented features:
- Dynamic generation of a course transition matrix using prerequisite relationships.
- Editable course progression probabilities through the Streamlit interface.
- Validation of probability values and outgoing transition totals.
- Four-semester enrollment forecasts calculated using NumPy.
- Display of the transition matrix, forecast table, and line chart.
- Continued availability of the Milestone 1 four-state Markov model.

#### Current limitations:
- Starting enrollment counts and progression probabilities are hypothetical.
- Individual student prerequisite eligibility is not fully enforced.
- Students taking multiple courses simultaneously are not fully represented.
- Discrete event simulation is not yet implemented.
- Historical enrollment data is not yet integrated into the forecasting interface.

Milestone 2 is a working proof of concept rather than a validated prediction of actual UNO enrollment.


### Code Milestone 1 — Four-State Baseline

The current submission includes a working Streamlit interface for entering
initial enrollment in CS1, CS2, CS3, and Done, selecting a forecast horizon of
1–12 semesters, and viewing projected enrollment in a table and chart. The
Markov model uses fixed transition probabilities rather than probabilities
estimated from historical enrollment data. Forecasts may be fractional because
they represent expected enrollment.
>>>>>>> 47e8acee3086b0a46e83064d7e071df6022da0fc

```powershell
python -m streamlit run app/main.py
```

Then open the local URL shown in the terminal.

<<<<<<< HEAD
## Example forecast

Enter these starting values:

| State | Enrollment |
|---|---:|
| CS1 | 100 |
| CS2 | 80 |
| CS3 | 50 |
| Done | 0 |

If you forecast 2 semesters, the expected projections are:

| Semester | CS1 | CS2 | CS3 | Done |
|---|---:|---:|---:|---:|
| 1 | 20 | 96 | 74 | 40 |
| 2 | 4 | 35.2 | 91.6 | 99.2 |

The app expects whole-number, non-negative enrollment values and a forecast horizon between 1 and 12 semesters.
=======
- `main` — Contains the main project code and the Milestone 1 four-state Markov forecasting model.
- `feature/markov-milestone2` — Contains the Milestone 2 implementation, including the 11-course dynamic Markov transition matrix, editable progression probabilities, and multi-semester enrollment forecasting.
- `gilberto` — Development and testing branch.
- `michele` — QA and testing branch.

For Code Milestone 2, review `feature/markov-milestone2` for the new forecasting features until they are merged into `main`.
>>>>>>> 47e8acee3086b0a46e83064d7e071df6022da0fc

## Project structure

```text
app/            Streamlit app, validation helpers, visualization, and baseline forecast logic
models/         Forecasting model implementations and transition logic
requirements.txt  Python dependencies
README.md        Project overview and setup guide
RUNNING_THE_DEMO.md  Step-by-step demo instructions
tests/           Automated pytest checks
data/            Local data directory for project-specific files (not committed)
```

## Model notes

The repo currently includes:

- a Markov model implementation in [models/markov.py](models/markov.py)
- transition logic in [models/markov_model.py](models/markov_model.py)
- a standalone per-course growth-rate baseline in [app/forecast.py](app/forecast.py)
- a CSV loading helper with formula-injection sanitization in [app/ingestion.py](app/ingestion.py)
- a simulation model stub in [models/simulation.py](models/simulation.py)

The primary interactive demo is the Streamlit app in [app/main.py](app/main.py). The growth-rate baseline and CSV helper are not currently connected to the UI. The simulation model is not implemented.

## Release notes

See [RELEASE_NOTES.md](RELEASE_NOTES.md) for release highlights and known limitations.

## Running tests

```powershell
pytest tests/ -v
```

## Notes

- Forecasted enrollment can be fractional because the model calculates expected values rather than integer counts.
- The work is designed as a forecasting prototype and planning tool rather than a production-grade enrollment system.
