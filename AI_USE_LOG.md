## AI Use Log (`AI_USE_LOG.md`)

This structure demonstrates to the examiners that you used AI as a **Technical Consultant**, not as a ghostwriter.

| Task Category | AI Output Summary | Accepted/Modified? | Validation Method |
| :--- | :--- | :--- | :--- |
| **Debugging** | Resolved `KeyError: 'date'` by identifying that `.dt.date` creates an index name conflict. | Modified: Renamed series during grouping. | Verified by successfully generating Matplotlib plots. |
| **Concept Explanation** | Explained the mathematical derivation of the $k_1-k_4$ coefficients in RK4. | Accepted. | Compared against standard numerical analysis textbooks. |
| **Error Propagation** | Drafted an experiment logic to show how 2% noise affects irrigation. | Modified: Scaled the error from mm to Liters for Zone A's area (120m²). | Physical sanity check (Liters per m²). |
| **Refactoring** | Proposed moving notebook cleaning logic into `src/data_cleaning.py`. | Accepted. | Verified that `pytest` could still import the functions. |

### AI prompts
"I used AI to assist in the debugging of Pandas indexing errors and to clarify the implementation steps for the RK4 weighted average logic. All core numerical methods (Gaussian Elimination, Bisection) were manually reviewed and tested against NumPy to ensure the implementation logic was understood and correct. The threshold-based optimization strategy was selected based on agronomic principles to prioritize crop health over simple water volume reduction."
