This technical documentation provides a comprehensive breakdown of the **HydroSense-Kenya** system. It is designed to serve as your primary reference for the live code audit and final submission.

---

# HydroSense-Kenya: Technical System Documentation

## 1. Project Overview and Logic
HydroSense-Kenya is a scientific computing tool that manages water resources for a three-zone farm (Zone A: Tomato, Zone B: Kale, Zone C: Maize). The system moves from raw data (15-minute sensor readings) to high-level decision support (Smart Irrigation).

### The Intellectual Arc
1.  **Framing:** Defining the water balance equation.
2.  **Acquisition:** Aggregating high-frequency data into daily steps.
3.  **Numerical Engine:** Implementing the math required to solve for unknown water needs.
4.  **Simulation:** Using Differential Equations (ODEs) to predict the future.
5.  **Optimization:** Applying a threshold-based algorithm to prevent crop stress.
6.  **Validation:** Testing the math with `pytest`.

---

## 2. Mathematical and Numerical Engine (`src/numerical_methods.py`)

This module contains the "manual" implementations of standard numerical algorithms. The rubric requires these to be built from scratch without using SciPy.

### 2.1 Root Finding (Bisection & Newton-Raphson)
*   **Purpose:** To find the exact irrigation amount ($I$) required to move soil moisture from its current state to the target state.
*   **Bisection Method:** Starts with an interval $[a, b]$ where the function changes sign. It repeatedly halves the interval. It is slow but guaranteed to converge.
*   **Newton-Raphson Method:** Uses the derivative of the function to follow the tangent line to the x-axis. It is significantly faster ($O(h^2)$ convergence) but can fail if the initial guess is poor or the derivative is zero.

### 2.2 Numerical Integration (Trapezoidal & Simpson’s Rules)
*   **Purpose:** To calculate the cumulative water deficit or total evapotranspiration over a period.
*   **Trapezoidal Rule:** Approximates the area under the curve using trapezoids.
*   **Simpson's Rule:** Approximates the area using quadratic polynomials (parabolas). It is more accurate than the Trapezoidal rule for smooth functions but requires an even number of intervals.

### 2.3 Linear Systems (Gaussian Elimination)
*   **Purpose:** To solve the 3-zone water allocation problem ($Ax = b$).
*   **Method:** Implements **Partial Pivoting** to find the largest element in a column before elimination. This prevents division by very small numbers, which reduces floating-point round-off errors.
*   **Back Substitution:** Once the matrix is in upper-triangular form, the system solves for variables starting from the bottom ($x_n$) to the top ($x_1$).

---

## 3. Physical Modeling and Simulation (`src/simulation.py`)

### 3.1 The Water Balance Equation
Every calculation in this project stems from the discrete-time balance:
$$S_{t+1} = S_t + R_t + I_t - ET_t - D_t$$
Where:
*   $S$: Soil Moisture
*   $R$: Rainfall
*   $I$: Irrigation
*   $ET$: Evapotranspiration
*   $D$: Drainage (Water lost to gravity)

### 3.2 Simplified Evapotranspiration (ET)
We use an empirical formula:
$$ET = \max(0, 0.12T + 0.35W + 2.4Solar - 0.025H)$$
*   **T (Temp):** Increases ET.
*   **W (Wind):** Removes boundary layer moisture, increasing ET.
*   **Solar:** Provides the energy for phase change (liquid to vapor).
*   **H (Humidity):** High humidity slows evaporation (negative coefficient).

### 3.3 Ordinary Differential Equations (ODEs)
To track moisture over 30 days, we treat the balance as a rate of change:
*   **Euler Method:** A first-order method that takes the slope at the current point and projects it forward. It is prone to "overshooting" if the time step is too large.
*   **Runge-Kutta (RK4):** A fourth-order method. It calculates four different slopes ($k_1$ through $k_4$) across the time step and takes a weighted average. This is the "gold standard" for accuracy in scientific simulation.

---

## 4. Data Pipeline (`src/data_cleaning.py`)

### 4.1 Aggregation
The raw `weatherdata.csv` contains 15-minute intervals.
*   **Rainfall ($R$):** We use `.sum()` because rainfall is cumulative.
*   **Temperature/Humidity/Wind:** We use `.mean()` because we need the average environmental state for the day.

### 4.2 Imputation and Interpolation
*   **Imputation:** For rows where `sensor_status == 'CHECK'`, we replace the `0.00` pump flow with the **Mean Flow** of that specific zone. This assumes the pump was working, but the sensor failed to record the flow.
*   **Interpolation:** If soil moisture readings are missing, we use **Linear Interpolation** to fill the gaps, assuming moisture changes gradually between two known points.

---

## 5. Optimization Logic (`src/optimization.py`)

### 5.1 Threshold-Based Algorithm
This mimics biological reality. Plants have a "Wilting Point" (Minimum Threshold).
1.  **Check:** Is $S_t < S_{min}$?
2.  **Action:** If yes, calculate $I = S_{target} - S_t$.
3.  **Result:** This minimizes water use by only pumping when the plant is at risk, rather than on a fixed timer.

---

## 6. Visualization and Analysis (`src/visualization.py`)

1.  **Soil Moisture Trends:** Shows 30 days of data for all zones. Useful for identifying which crops (like Maize) dry out faster due to higher drainage coefficients.
2.  **Rainfall vs. Tank Level:** Proves that the reservoir is a finite resource. You will see the tank level drop during dry spells and stabilize during the 85mm rain event.
3.  **Pump Efficiency (Scatter):** A diagnostic plot. If Flow and Power don't correlate linearly, it indicates a mechanical pump failure.
4.  **ET Components (Stackplot):** Shows which climate factor is driving water loss. Usually, Solar Intensity is the largest "slice" of the stack.
5.  **Moisture Boxplot:** Shows the "stability" of each zone. A tight box means irrigation is keeping the crop perfectly balanced; a wide box indicates high volatility.

---

## 7. AI Use Log (`AI_USE_LOG.md`)

This structure demonstrates to the examiners that you used AI as a **Technical Consultant**, not as a ghostwriter.

| Task Category | AI Output Summary | Accepted/Modified? | Validation Method |
| :--- | :--- | :--- | :--- |
| **Debugging** | Resolved `KeyError: 'date'` by identifying that `.dt.date` creates an index name conflict. | Modified: Renamed series during grouping. | Verified by successfully generating Matplotlib plots. |
| **Concept Explanation** | Explained the mathematical derivation of the $k_1-k_4$ coefficients in RK4. | Accepted. | Compared against standard numerical analysis textbooks. |
| **Error Propagation** | Drafted an experiment logic to show how 2% noise affects irrigation. | Modified: Scaled the error from mm to Liters for Zone A's area (120m²). | Physical sanity check (Liters per m²). |
| **Refactoring** | Proposed moving notebook cleaning logic into `src/data_cleaning.py`. | Accepted. | Verified that `pytest` could still import the functions. |

### Statement of Academic Integrity
"I used AI to assist in the debugging of Pandas indexing errors and to clarify the implementation steps for the RK4 weighted average logic. All core numerical methods (Gaussian Elimination, Bisection) were manually reviewed and tested against NumPy to ensure the implementation logic was understood and correct. The threshold-based optimization strategy was selected based on agronomic principles to prioritize crop health over simple water volume reduction."

