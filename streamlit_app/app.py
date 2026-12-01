from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


ROOT = Path(__file__).resolve().parents[1]
COURSES = ROOT / "courses"
ASSETS = Path(__file__).resolve().parent / "assets"

st.set_page_config(page_title="Alberta Greenness Evidence Story", page_icon="🌿", layout="wide", initial_sidebar_state="expanded")


@st.cache_data
def read_csv(path: Path) -> pd.DataFrame:
    return pd.read_csv(path)


def course_path(course: str, relative: str) -> Path:
    return COURSES / course / relative


def metric_row(items: list[tuple[str, str, str]]) -> None:
    columns = st.columns(len(items))
    for column, (label, value, help_text) in zip(columns, items):
        column.metric(label, value, help=help_text)


def evidence_download(path: Path, label: str) -> None:
    if not path.exists():
        return
    st.caption(f"Evidence file: `{path.relative_to(ROOT)}`")
    st.download_button(f"Download {label}", data=path.read_bytes(), file_name=path.name, key=f"download-{path.as_posix()}")


def process_row(steps: list[tuple[str, str, str]]) -> None:
    columns = st.columns(len(steps))
    for column, (number, title, detail) in zip(columns, steps):
        with column:
            st.markdown(f"### {number}")
            st.markdown(f"**{title}**")
            st.caption(detail)


def limitation_table(rows: list[tuple[str, str]]) -> None:
    st.dataframe(pd.DataFrame(rows, columns=["Considered limitation", "What it means for interpretation"]), use_container_width=True, hide_index=True)


def overview() -> None:
    st.title("Greenness and Chronic Disease Across Alberta")
    st.subheader("A three-course evidence story, from pixels to maps")
    st.write("This page is designed for a live walkthrough. It explains what each course contributed, what decisions were made along the way, which tests support the results, and where the project must stop.")
    metric_row([
        ("Spatial units", "132 LGAs", "Official Alberta local geographic areas"),
        ("Study period", "2023", "The same year is used across the connected work"),
        ("Course contributions", "3", "AIDA 2154, AIDA 2156, and AIDA 2362"),
        ("Use stance", "Descriptive", "Research and teaching use, not operational decisions"),
    ])
    st.divider()
    st.header("The shared question")
    st.info("Can a reproducible image-derived greenness measure support a careful, area-level description of chronic-disease patterns across Alberta local geographic areas?")
    st.markdown("The project is intentionally bounded. It does not estimate individual exposure, diagnose disease, prove causality, rank communities, or set a policy threshold.")
    st.header("How the three courses connect")
    process_row([
        ("01", "Measure", "AIDA 2154 validates the image-derived Green % measure and checks where it can fail."),
        ("02", "Explore", "AIDA 2156 studies associations and tests whether the interpretation survives alternative specifications."),
        ("03", "Map", "AIDA 2362 packages the spatial evidence into a portable QGIS project, maps, and table equivalent."),
    ])
    st.divider()
    st.header("Suggested presentation route")
    route = [
        ("1", "Start with the question", "Who is the user, what is the decision, and what is explicitly outside scope?"),
        ("2", "Show the measurement", "How do pixels become an LGA-level Green % value, and what changed after NoData masking?"),
        ("3", "Challenge the pattern", "Which health associations are stable, and which depend on urban grouping?"),
        ("4", "Put it on a map", "How did QGIS, CRS, geometry, joins, and accessible table equivalents support the result?"),
        ("5", "End with judgement", "What can be released for teaching and research, and what would be a no-go?"),
    ]
    for number, title, question in route:
        with st.expander(f"{number} · {title}", expanded=number == "1"):
            st.write(question)
    st.warning("The evidence supports exploratory questions, not a causal or operational health decision.")


def page_2154() -> None:
    st.title("AIDA 2154 · Computer vision and image validation")
    st.caption("Course contribution 1 of 3 · From raster pixels to a checked greenness measure")
    st.write("This contribution does not train a machine-learning model. It is a deterministic image-analysis workflow: calculate the proportion of GGC class-2 pixels inside each LGA, compare it with existing and independent image-derived evidence, and identify cases that require human review.")
    with st.expander("Step 1 · What problem was being solved?", expanded=True):
        st.markdown("**User:** a researcher or analyst deciding whether an image-derived greenness measure is reliable enough for exploratory use.\n\n**Decision:** can the Green % table be used downstream, and where should the result be withheld or inspected?\n\n**Non-use:** this is not a deployed land-management or public-health system and does not produce individual exposure estimates.")
        st.dataframe(pd.DataFrame([
            ["GGC categorical raster", "Class-2 pixel count", "Image-derived greenness signal"],
            ["Vegetation-index raster", "LGA mean/median and rank", "Independent consistency check"],
            ["Official LGA boundaries", "Polygon windows and pixel inclusion", "132 spatial units"],
            ["Existing Green % table", "One-to-one comparison", "Regression/validation input"],
        ], columns=["Input", "Used for", "Why it matters"]), use_container_width=True, hide_index=True)
    with st.expander("Step 2 · What choices were made in the workflow?"):
        process_row([
            ("01", "Load", "Read the 132 official LGA features and verify unique LOCAL_CODE values."),
            ("02", "Transform", "Transform each polygon from EPSG:4326 into the raster CRS."),
            ("03", "Count", "Use pixel-centre inclusion, exclude GGC NoData value 3, and count class 2."),
            ("04", "Compare", "Calculate differences from the existing table and compare ranks to the index raster."),
        ])
        st.code("Green % = green pixels / valid pixels × 100\nGGC valid = inside polygon AND finite AND value != 3", language="text")
        st.markdown("The baseline is simple enough to inspect, rerun, and explain. The independent vegetation-index raster is treated as a consistency check, not as ground truth.")
    metrics = read_csv(course_path("AIDA-2154", "outputs/image_validation_metrics.csv"))
    comparison, rank = metrics.iloc[0], metrics.iloc[1]
    with st.expander("Step 3 · What did validation show?", expanded=True):
        metric_row([
            ("LGAs processed", f"{int(comparison['N LGAs'])}", "One record per official LGA"),
            ("Green % MAE", f"{comparison['MAE']:.2f} pp", "Corrected GGC result versus existing table"),
            ("Maximum Green % difference", f"{comparison['Max absolute difference']:.2f} pp", "No corrected LGA exceeds the review threshold"),
            ("Rank MAE", f"{rank['MAE']:.3f}", "GGC rank versus vegetation-index mean rank"),
        ])
        st.dataframe(pd.DataFrame([
            ["Before NoData masking", "2.28 pp", "18.24 pp", "Cold Lake appeared as a major disagreement"],
            ["After NoData masking", "0.00 pp", "0.00 pp", "Existing Green % table matched across 132 LGAs"],
        ], columns=["Run", "MAE", "Maximum difference", "Interpretation"]), use_container_width=True, hide_index=True)
        st.success("The NoData correction removed the apparent Green % discrepancy. Remaining rank disagreement is still a descriptive consistency signal, not proof of accuracy.")
    validation = read_csv(course_path("AIDA-2154", "outputs/lga_green_image_validation.csv"))
    validation["Urban group"] = validation["URBAN"].isin(["METRO", "URBAN"]).map({True: "URBAN-DOMINANT", False: "NON-URBAN-DOMINANT"})
    st.subheader("Step 4 · Explore the validation evidence")
    selected_group = st.selectbox("Filter the LGA-level validation view", ["All groups", "URBAN-DOMINANT", "NON-URBAN-DOMINANT"])
    shown = validation if selected_group == "All groups" else validation[validation["Urban group"] == selected_group]
    chart = px.scatter(shown, x="GGC Green %", y="Index mean", color="Urban group", hover_data=["LGA Code", "LGA Name", "Absolute rank difference"], labels={"GGC Green %": "GGC Green %", "Index mean": "Vegetation-index mean"}, title="GGC Green % versus vegetation-index mean")
    st.plotly_chart(chart, use_container_width=True)
    failures = read_csv(course_path("AIDA-2154", "outputs/representative_failure_cases.csv"))
    st.subheader("Step 5 · What would trigger human review?")
    review_threshold = st.slider("Show rank-disagreement cases above this threshold", 0.0, 0.50, 0.10, 0.01)
    shown_failures = failures[failures["Absolute rank difference"] >= review_threshold]
    st.dataframe(shown_failures[["LGA Code", "LGA Name", "GGC Green %", "Existing Green %", "Absolute difference", "Absolute rank difference"]].round(4), use_container_width=True, hide_index=True)
    st.caption("The release rule also blocks downstream use when a new Green % absolute difference exceeds 10 percentage points.")
    with st.expander("Step 6 · Conclusion and limitations", expanded=True):
        st.markdown("**Conclusion:** after correcting NoData handling, the GGC implementation reproduces the existing Green % table across all 132 LGAs. The independent raster provides partial rank consistency, but not ground truth.\n\n**Limitations:** 230 m mixed pixels, GGC class definitions, no ground-truth labels, and area-level ecological interpretation. Large rank disagreements still need inspection before downstream use.")
        limitation_table([
            ("No trained model", "The project validates a deterministic measure; it does not claim predictive performance."),
            ("Independent raster", "Agreement is a consistency check, not an accuracy label."),
            ("Mixed pixels", "A pixel may combine natural, agricultural, and other land covers."),
            ("Human review", "A threshold can flag cases, but interpretation still requires context and judgement."),
        ])
    st.info("Connection to AIDA 2156: the corrected Green % measure is the upstream input for the exploratory health analysis.")
    evidence_download(course_path("AIDA-2154", "validation-and-failure-analysis.md"), "AIDA 2154 validation notes")


def page_2156() -> None:
    st.title("AIDA 2156 · Exploratory data analysis")
    st.caption("Course contribution 2 of 3 · From checked Green % values to qualified associations")
    st.write("This contribution asks whether 2023 Green % is associated with age-standardized prevalence rates for diabetes, hypertension, COPD, and ischemic heart disease. The central reasoning question is whether a visible pattern survives different analytical specifications.")
    with st.expander("Step 1 · What problem was being solved?", expanded=True):
        st.markdown("**User:** a researcher exploring environmental-health questions.\n\n**Decision:** which descriptive patterns deserve further investigation?\n\n**Non-use:** no individual-risk inference, clinical decision, community ranking, or causal claim.")
        st.dataframe(pd.DataFrame([
            ["Green %", "Predictor", "Area-level greenness measure validated in AIDA 2154"],
            ["Diabetes / Hypertension", "Outcome", "2023 age-standardized prevalence rate"],
            ["COPD / IHD", "Outcome", "2023 age-standardized prevalence rate"],
            ["URBAN classification", "Sensitivity grouping", "Compare 40 urban-dominant with 92 non-urban-dominant LGAs"],
        ], columns=["Variable", "Role", "Reason for inclusion"]), use_container_width=True, hide_index=True)
    with st.expander("Step 2 · What analytical methods were used?"):
        process_row([
            ("01", "Check", "Verify 132 unique 2023 records, no missing fields, and 0–100 ranges."),
            ("02", "Describe", "Summarize distributions and urban/non-urban group differences."),
            ("03", "Associate", "Compute Pearson, Spearman, simple regression, and bootstrap intervals."),
            ("04", "Stress-test", "Trim 5% Green extremes, split urban groups, and inspect Moran’s I."),
        ])
        st.code("Base result = association across all 132 LGAs\nSensitivity = does direction or interpretation change under another specification?", language="text")
    associations = read_csv(course_path("AIDA-2156", "output/eda_correlation_regression_results.csv"))
    sensitivity = read_csv(course_path("AIDA-2156", "output/sensitivity-results.csv"))
    with st.expander("Step 3 · What did the base analysis show?", expanded=True):
        metric_row([
            ("LGAs", "132", "Base analysis"),
            ("Outcomes", "4", "Diabetes, hypertension, COPD, and IHD"),
            ("Largest Spearman rho", f"{associations['Spearman rho'].max():.3f}", "IHD in the full sample"),
            ("Urban / non-urban", "40 / 92", "Group counts used in sensitivity analysis"),
        ])
        base_chart = px.bar(associations, x="Outcome", y="Spearman rho", color="Outcome", hover_data=["Pearson r", "Pearson bootstrap 95% low", "Pearson bootstrap 95% high"], title="Base-sample Spearman associations", labels={"Spearman rho": "Spearman rho"})
        st.plotly_chart(base_chart, use_container_width=True)
        st.dataframe(associations[["Outcome", "Pearson r", "Spearman rho", "Pearson bootstrap 95% low", "Pearson bootstrap 95% high", "R-squared"]].round(3), use_container_width=True, hide_index=True)
    st.subheader("Step 4 · Interactively test the conclusion")
    outcome = st.selectbox("Outcome to inspect", associations["Outcome"].tolist(), key="eda-outcome")
    plot_data = sensitivity[sensitivity["Outcome"] == outcome].copy()
    chosen = associations[associations["Outcome"] == outcome].iloc[0]
    st.write(f"For **{outcome}**, the full-sample Spearman rho is **{chosen['Spearman rho']:.3f}** and the Pearson bootstrap interval is **{chosen['Pearson bootstrap 95% low']:.3f} to {chosen['Pearson bootstrap 95% high']:.3f}**.")
    sensitivity_chart = px.bar(plot_data, x="Specification", y="Spearman rho", color="Direction", hover_data=["N", "Pearson r", "Spearman p-value"], title=f"How the {outcome} interpretation changes by specification", labels={"Spearman rho": "Spearman rho", "Specification": "Specification"})
    sensitivity_chart.update_layout(xaxis_tickangle=-25)
    st.plotly_chart(sensitivity_chart, use_container_width=True)
    st.dataframe(plot_data[["Specification", "N", "Pearson r", "Spearman rho", "Direction"]].round(3), use_container_width=True, hide_index=True)
    with st.expander("Step 5 · What is stable, and what is not?", expanded=True):
        stable, unstable = st.columns(2)
        with stable:
            st.success("The 5% trimming sensitivity preserves the positive direction for all four outcomes and leaves the overall magnitudes broadly similar.")
        with unstable:
            st.warning("The urban split changes the interpretation. COPD and IHD are much weaker in the urban-dominant subset, so the overall pattern is not a stable Alberta-wide relationship.")
        st.markdown("The right conclusion is conditional: the full sample contains positive exploratory associations, but subgroup differences and spatial dependence mean they should generate research questions rather than policy thresholds.")
    with st.expander("Step 6 · What were the statistical limitations?", expanded=True):
        limitation_table([
            ("Area-level ecological design", "Relationships between LGA averages do not describe individual people."),
            ("Spatial dependence", "Nearby LGAs may not be independent; simple p-values are screening values only."),
            ("One year of data", "The analysis cannot establish a time trend or temporal ordering."),
            ("Different denominators", "Raster pixels and health prevalence rates represent different measurement bases."),
            ("Urban/rural confounding", "Urban groups differ in many characteristics beyond Green %."),
        ])
    image = course_path("AIDA-2156", "output/eda_green_disease_scatterplots.png")
    if image.exists():
        st.image(image, caption="The four outcome scatterplots from the EDA package", use_container_width=True)
    st.info("Connection to AIDA 2362: these LGA-level relationships are communicated alongside the spatial package, but the map remains descriptive.")
    evidence_download(course_path("AIDA-2156", "output/AIDA2156_EDA_summary.md"), "AIDA 2156 EDA summary")


def page_2362() -> None:
    st.title("AIDA 2362 · GIS decision package")
    st.caption("Course contribution 3 of 3 · From checked tables to a portable spatial handoff")
    st.write("This contribution makes the results inspectable as spatial evidence. QGIS is the primary workflow; GeoPandas and PostGIS provide supporting checks for geometry, identifiers, joins, and output counts.")
    with st.expander("Step 1 · What problem was being solved?", expanded=True):
        st.markdown("**User:** a GIS analyst or researcher reviewing a reproducible map and spatial data package.\n\n**Decision:** can the 2023 LGA-level greenness and health package be inspected and used for descriptive research or teaching?\n\n**Non-use:** no individual exposure estimate, causal health map, community ranking, or operational land-management decision.")
    with st.expander("Step 2 · What did the GIS workflow do?"):
        process_row([
            ("01", "Prepare", "Load LGA boundaries, greenness input, and health table with documented sources."),
            ("02", "Validate", "Check geometry, CRS, stable IDs, joins, missingness, and output counts."),
            ("03", "Process", "Run QGIS joins and zonal statistics to produce the final Green % layer."),
            ("04", "Communicate", "Export five maps and an exact CSV table equivalent for inspection."),
        ])
        st.code("LGA Green % = green_sum / green_count × 100\nInput boundary: EPSG:4326\nRaster CRS: NAD 1983 / Canada Albers, metres", language="text")
        st.markdown("The equal-area raster CRS is appropriate for comparing pixel counts and proportions across Alberta. The transformation improves geometric consistency; it does not remove the raster's 230 m spatial limitations.")
    with st.expander("Step 3 · What validation evidence supports the package?", expanded=True):
        metric_row([
            ("Features", "132", "Official LGA records"),
            ("Join failures", "0", "Recorded GeoPandas check"),
            ("Invalid geometries", "0", "Recorded GeoPandas check"),
            ("PostGIS checks", "9 / 9", "Supporting structural validation"),
        ])
        st.markdown("These checks strengthen confidence in the stored joins and geometry, but they do not replace validation of the raster-derived greenness measure.")
    gis = read_csv(course_path("AIDA-2362", "outputs/lga_green_health_green_pixels_2023.csv"))
    st.subheader("Step 4 · Explore the map and table equivalent")
    map_options = {"Green percentage": "green-percentage-map.png", "Diabetes prevalence": "diabetes-map.png", "Hypertension prevalence": "hypertension-map.png", "COPD prevalence": "copd-map.png", "IHD prevalence": "ihd-map.png"}
    selected_map = st.selectbox("Map layer", list(map_options), key="gis-map")
    map_file = ASSETS / map_options[selected_map]
    if map_file.exists():
        st.image(map_file, caption=f"{selected_map} · 2023 Alberta LGAs", use_container_width=True)
    search = st.text_input("Filter table by LGA name or code", placeholder="e.g. Calgary or Z2.4.A.01", key="gis-search")
    table = gis[["LGA Code", "LGA Name", "URBAN_2", "Green %", "Diabetes %", "Hypertension %", "COPD %", "IHD %"]].copy()
    if search:
        mask = table.astype(str).apply(lambda column: column.str.contains(search, case=False, na=False))
        table = table[mask.any(axis=1)]
    st.dataframe(table.round(3), use_container_width=True, hide_index=True)
    with st.expander("Step 5 · Governance, uncertainty, and release decision", expanded=True):
        st.markdown("**Release decision: conditional release for research and teaching only.** The clean extracted-copy test, permitted-input review, relative paths, processing history, and documented limitations must remain part of the handoff.\n\nThe LGA is an ecological reporting unit, not a person or a uniform exposure area. The 230 m raster contains mixed pixels, GGC class 2 combines natural and agricultural surfaces, map class breaks can change visual impressions, and nearby LGAs may be dependent.")
        limitation_table([
            ("MAUP and scale", "Patterns may change if a different geographic unit or classification scheme is used."),
            ("Mixed pixels", "Green % does not measure access to usable green space."),
            ("Community impact", "Area-level maps should not rank or blame communities."),
            ("Indigenous authority", "No distinctions-based decision should be inferred without appropriate engagement and authority."),
            ("No-go condition", "Do not use operationally if the clean package cannot open or a critical validation check fails."),
        ])
    evidence_download(course_path("AIDA-2362", "gis-decision-brief.md"), "GIS decision brief")


def workflow() -> None:
    st.title("Final handoff · From evidence to responsible use")
    st.caption("Use this page to close the presentation and answer likely questions")
    st.write("The project is strongest when the audience can see not only the result, but also the decision boundary around the result.")
    process_row([
        ("01", "Scope", "Define the intended user, 132-LGA boundary, 2023 period, permitted inputs, and non-use conditions."),
        ("02", "Measure", "Calculate and validate image-derived Green %, including the corrected NoData rule and failure review."),
        ("03", "Explore", "Test associations, bootstrap uncertainty, urban grouping, trimmed extremes, and spatial dependence."),
        ("04", "Map", "Use QGIS to validate the spatial package and communicate maps with an exact table equivalent."),
        ("05", "Decide", "Release only as a bounded research/teaching artifact, with human review and no-go conditions."),
    ])
    st.header("Questions I can defend in the presentation")
    questions = {
        "Why no trained model?": "The AIDA 2154 task is deterministic greenness measurement validation. There are no reliable ground-truth labels, so adding training would expand scope without improving the current decision.",
        "What changed after validation?": "The apparent Green % disagreement was caused by treating GGC NoData value 3 as a valid non-green pixel. Excluding it made the corrected Green % match the existing table across all 132 LGAs.",
        "Which EDA conclusion is safest?": "The overall relationships are exploratory. The 5% trimming direction is broadly stable, but COPD and IHD weaken substantially in the urban-dominant subset.",
        "What does the map prove?": "It communicates area-level patterns and a checked spatial package. It does not prove causality, individual exposure, or a community ranking.",
        "What would happen next?": "Use multi-year data, a ground-truth strategy, spatially appropriate uncertainty analysis, and human/community review before any policy or operational decision.",
    }
    for question, answer in questions.items():
        with st.expander(question):
            st.write(answer)
    register = ROOT / "functional-requirements-test-register.md"
    st.subheader("Evidence register")
    st.write("The cross-course register connects each functional requirement to a test, evidence location, status, and limitation.")
    st.download_button("Download the functional requirements register", register.read_bytes(), file_name=register.name)
    st.warning("Human judgement remains necessary for permissions, uncertainty, failure interpretation, community context, and responsible release.")


pages = {
    "Overview": overview,
    "AIDA 2154 · Image validation": page_2154,
    "AIDA 2156 · EDA": page_2156,
    "AIDA 2362 · GIS": page_2362,
    "Final handoff · Q&A": workflow,
}

with st.sidebar:
    st.title("🌿 Project walkthrough")
    st.caption("Greenness and Chronic Disease across Alberta LGAs")
    page = st.radio("Presentation route", list(pages), label_visibility="collapsed")
    st.divider()
    st.caption("Recommended order")
    st.caption("Overview → 2154 → 2156 → 2362 → Final handoff")
    st.divider()
    st.caption("Use the expanders to reveal the reasoning behind each step.")

pages[page]()
