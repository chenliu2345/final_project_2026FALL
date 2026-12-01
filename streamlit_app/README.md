# Streamlit final-project walkthrough

This app is the interactive presentation layer for the connected AIDA 2154, AIDA 2156, and AIDA 2362 project. The course evidence remains in the three `courses/` folders; the app reads the saved CSV, PNG, Markdown, and map-preview assets without replacing the underlying evidence packages.

## Run locally

From the repository root:

```text
python -m pip install -r streamlit_app/requirements.txt
streamlit run streamlit_app/app.py
```

The presentation order is:

1. Overview: shared question, users, scope, and the connection between courses
2. AIDA 2154: problem framing, inputs, pixel workflow, NoData correction, validation, failure cases, conclusion, and limitations
3. AIDA 2156: variables, methods, base results, interactive sensitivity analysis, stable/unstable conclusions, and statistical limitations
4. AIDA 2362: GIS purpose, processing chain, CRS and validation checks, map/table exploration, governance, and release decision
5. Final handoff: end-to-end story and likely presentation questions

The app is descriptive and educational. It does not change or rerun the course pipelines.
