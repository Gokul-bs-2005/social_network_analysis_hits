<<<<<<< https://social-network-analysis-hits.onrender.com/
# HITS Algorithm – Authorities and Hubs

A Social Network Analysis mini-project built with Python, NetworkX, Pandas,
Matplotlib and Streamlit.

## Features

- Sample directed webpage network
- HITS hub and authority score calculation
- Ranked tables for the top hubs and authorities
- Directed network visualization
- Add pages and links in the sidebar
- Download calculated scores as CSV

## Requirements

- Python 3.9 or newer
- Internet connection for the first-time package installation

## Setup on Windows (VS Code)

1. Extract the ZIP file.
2. Open the extracted `HITS_Algorithm_Project` folder in VS Code.
3. Open Terminal > New Terminal.
4. (Recommended) Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .venv\Scripts\activate
   ```

5. Install the packages:

   ```powershell
   py -m pip install -r requirements.txt
   ```

6. Start the application:

   ```powershell
   py -m streamlit run app.py
   ```

7. Streamlit will show a local URL, usually `http://localhost:8501`.
   Open that URL in your browser.

## Setup on macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## How to use

- The app initially loads a sample network of eight webpages.
- In the sidebar, select a source page and destination page, then click **Add link**.
- You can also add a new page.
- The app recalculates HITS scores and updates the tables and graph.
- Use **Download HITS scores as CSV** to save the results.

## Understanding HITS

A **hub** points to useful authority pages. An **authority** is pointed to by
useful hub pages.

The iterative equations are:

- Authority: `a(p) = sum(h(q))` for all links `q -> p`
- Hub: `h(p) = sum(a(r))` for all links `p -> r`

The scores are repeatedly updated and normalized until convergence.
The scores are relative to the network being analyzed.

## Project division for four members

1. Member 1: Introduction, problem statement, HITS theory and formulas.
2. Member 2: Dataset, directed graph and network construction.
3. Member 3: Python implementation and score calculation.
4. Member 4: Streamlit interface, visualization, testing and demo.

All members should understand the difference between hubs and authorities
and be prepared to explain the sample network.
=======
# Social-Network-Analysis-HITS-
>>>>>>> 9f8bf2f3c724310b0e4198d8d6b136f32a54a380
