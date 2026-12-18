# Running the Enrollment Forecast Demo

These instructions start the local Streamlit app for forecasting course
enrollment and viewing the results.

## Setup and start

1. Open PowerShell in the project folder.
2. Create a virtual environment:

   ```powershell
   py -m venv .venv
   ```

3. Activate it:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell does not allow script activation, open Command Prompt in the
   project folder and run:

   ```cmd
   .venv\Scripts\activate.bat
   ```

4. Install the project dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

5. Start the app:

   ```powershell
   python -m streamlit run app/main.py
   ```

6. Open the local URL printed in the terminal by Streamlit.

## Try the Milestone 5 joint completion forecast

Under **Milestone 5 — Joint Branch Completion**, leave the passing rates
and starting enrollment at their defaults and click **Generate Joint
Completion Forecast**.

The app displays a table and chart with ten columns. The new column is
Done Both, which tracks students who have completed both branches.
Expected first two rows at defaults:

| Semester |   CS1 |    CS2 |   CS3 | CS4 | CS6 |  CS5 | CS7 | Done CS6 | Done CS7 | Done Both |
| -------- | ----: | -----: | ----: | --: | --: | ---: | --: | -------: | -------: | --------: |
| 1        |    25 |    105 |    90 |  80 |   0 |   80 |   0 |        0 |        0 |         0 |
| 2        |  6.25 |  50.25 |  91.5 | 104 |  48 |   84 |  68 |        0 |        0 |         0 |

Done Both is included in both Done CS6 and Done CS7. These three
counts should not be added together.

Change the CS1 passing rate from 0.75 to 0.50 and re-run to verify the
output changes.

## Try the Milestone 4 configurable forecast

Under **Milestone 4 — Configurable Branching Forecast**, leave the
passing rates and starting enrollment at their defaults and click
**Generate Configurable Forecast**.

The app displays a table and chart with the same nine columns as
Milestone 3. Expected first two rows at defaults:

| Semester |   CS1 |    CS2 |   CS3 | CS4 | CS6 |  CS5 | CS7 | Done CS6 | Done CS7 |
| -------- | ----: | -----: | ----: | --: | --: | ---: | --: | -------: | -------: |
| 1        |    25 |    105 |    90 |  80 |   0 |   80 |   0 |        0 |        0 |
| 2        |  6.25 |  50.25 |  91.5 | 104 |  48 |   84 |  68 |        0 |        0 |

The defaults use the same fixed probabilities as Milestone 3 so the
output should match. Passing rates must be between 0 and 1. Starting
enrollment must be non-negative.

Change the CS1 passing rate from 0.75 to 0.50 and re-run to verify the
output changes.

## Try the Milestone 3 branching forecast

Under **Milestone 3 — Branching Markov Forecast**, set **Semesters to
forecast** to `4` (the default) and click **Generate Branching Forecast**.

The app displays a table and chart with nine columns. Expected first two
rows:

| Semester |   CS1 |    CS2 |   CS3 | CS4 | CS6 |  CS5 | CS7 | Done CS6 | Done CS7 |
| -------- | ----: | -----: | ----: | --: | --: | ---: | --: | -------: | -------: |
| 1        |    25 |    105 |    90 |  80 |   0 |   80 |   0 |        0 |        0 |
| 2        |  6.25 |  50.25 |  91.5 | 104 |  48 |   84 |  68 |        0 |        0 |

Each CS3 completion enters both branches, so row values sum to more than
300. Done CS6 and Done CS7 are branch-completion counts not course
enrollments. Transition probabilities are fixed.

Change the semester count to 1 or 12 and re-run to verify the table shows
the correct number of rows.

## Try a Milestone 2 forecast

Expand **Milestone 2 — Course Enrollment Forecast** to see the 11-course
model. The sample uses 320 synthetic students across 11 courses and
forecasts four semesters. The default probabilities are hypothetical.

Click **Generate Markov Forecast**. The app displays the transition matrix,
forecast table, and chart. In semester 1, the expected enrollment is 30
for CIST1400 and 55 for CSCI1620.

Change the probability from CIST1400 to CSCI1620 from 0.40 to 0.50.
Press Enter, then click **Generate Markov Forecast** again. The semester 1
counts should change to 20 for CIST1400 and 65 for CSCI1620.

To try an invalid value, change the same probability to 0.80. Leave the
probability from CIST1400 to CSCI2030 at 0.30. Click **Generate Markov
Forecast** again. The app displays an error because the two probabilities
add up to 1.10. Change 0.80 back to 0.40 to restore the default.

## Try the Milestone 1 forecast

Expand **Milestone 1 — Four-State Baseline**.

Enter these initial enrollment counts:

| State | Enrollment |
| ----- | ---------: |
| CS1   |        100 |
| CS2   |         80 |
| CS3   |         50 |
| Done  |          0 |

Set **Semesters to forecast** to `2`, then click **Generate forecast**. The
app displays the projections in a table and chart. Expected projections are:

| Semester | CS1 |  CS2 |  CS3 | Done |
| -------- | --: | ---: | ---: | ---: |
| 1        |  20 |   96 |   74 |   40 |
| 2        |   4 | 35.2 | 91.6 | 99.2 |

The input counts must be non-negative whole numbers. The forecast horizon
must be between 1 and 12 semesters. Projected enrollment may be fractional
because the Markov model calculates expected values.

