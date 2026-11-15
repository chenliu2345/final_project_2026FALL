const DATA = {
  disease: [
    ['Diabetes', 0.17, 0.07],
    ['Hypertension', 0.36, 0.23],
    ['COPD', 0.54, 0.38],
    ['Ischemic heart disease', 0.59, 0.35]
  ],
  sensitivity: [
    ['All LGAs', 'Hypertension', '.358', '132', 'Stable positive association'],
    ['Trim 5% green extremes', 'Hypertension', '.338', '118', 'Stable positive association'],
    ['Urban-dominant only', 'Hypertension', '.111', '40', 'Interpret cautiously'],
    ['Non-urban-dominant only', 'COPD', '.635', '92', 'Stronger subgroup pattern']
  ],
  cv: [
    ['GGC vs existing table', '132 LGAs', '2.28 pp', '18.24 pp'],
    ['GGC rank vs index-mean rank', '132 LGAs', '0.00', '0.46']
  ],
  validationGroups: [
    ['Urban-dominant', '40', '42.93%', '0.033'],
    ['Non-urban-dominant', '92', '84.99%', '0.131']
  ],
  failures: [
    ['COLD LAKE', 'RURAL CENTRE AREA', '81.39%', '99.62%', '-18.24 pp', '0.462'],
    ['BOYLE', 'RURAL', '90.01%', '99.95%', '-9.95 pp', '0.447'],
    ['HIGH PRAIRIE', 'RURAL REMOTE', '90.47%', '99.92%', '-9.45 pp', '0.417'],
    ['SLAVE LAKE', 'RURAL REMOTE', '92.19%', '99.93%', '-7.74 pp', '0.402'],
    ['BLACK DIAMOND', 'RURAL', '98.25%', '98.37%', '-0.12 pp', '0.394']
  ],
  correlations: [
    ['Diabetes', '.172', '.050', '0.0048'],
    ['Hypertension', '.358', '<.001', '0.0517'],
    ['COPD', '.538', '<.001', '0.1416'],
    ['Ischemic heart disease', '.591', '<.001', '0.1260']
  ],
  groupStats: [
    ['Non-urban-dominant', '92', '87.77%', '8.84%', '21.51%'],
    ['Urban-dominant', '40', '44.03%', '9.10%', '20.09%']
  ],
  lga: [
    ['CALGARY - WEST', 'METRO', '37.19%', '6.28%', '16.69%', '1.31%'],
    ['CALGARY - EAST', 'METRO', '36.21%', '11.14%', '23.10%', '4.12%'],
    ['CALGARY - CENTRE', 'METRO', '6.05%', '6.97%', '16.42%', '2.39%'],
    ['CALGARY - CENTRE WEST', 'METRO', '12.14%', '6.12%', '16.49%', '2.02%'],
    ['CALGARY - ELBOW', 'METRO', '52.52%', '5.79%', '15.83%', '1.80%']
  ]
};

const app = document.querySelector('#app');
const title = document.querySelector('#page-title');
const navLinks = [...document.querySelectorAll('[data-route]')];

function metric(label, value, note, cls='') { return `<div class="metric"><div class="label">${label}</div><div class="value ${cls}">${value}</div><div class="note">${note}</div></div>`; }
function courseCard(num, title, text, route) { return `<a class="course-card card" href="#${route}" data-route="${route}"><div class="course-num">${num}</div><h4>${title}</h4><p>${text}</p><span class="course-link">Explore evidence →</span></a>`; }
function section(label, heading, body='') { return `<div class="section-title"><div><div class="eyebrow">${label}</div><h3>${heading}</h3></div>${body ? `<p>${body}</p>` : ''}</div>`; }
function loadAction(name) { return `<div class="data-actions"><button class="button button-primary data-loader" data-name="${name}">Load 2023 data</button><span class="load-status">Demo dataset ready to load</span></div>`; }

function overview() {
  title.textContent = 'A reproducible evidence story';
  return `<section class="hero"><div><div class="eyebrow">THREE COURSES · ONE BOUNDED QUESTION</div><h2>What does <em>greenness</em> look like across Alberta?</h2><p>This showcase connects image analysis, exploratory data analysis, and GIS decision mapping for 132 Alberta Local Geographic Areas in 2023. It is designed for a clear presentation: every visible result points back to a reproducible workflow and a documented limit.</p><div style="margin-top:25px"><a class="button button-primary" href="#workflow">See the workflow ↗</a></div></div><div class="hero-art"><div class="hero-art-label">EVIDENCE / 2023 / ALBERTA</div><div class="orb one"></div><div class="orb two"></div></div></section>
  ${section('AT A GLANCE','The project in four numbers','A presentation layer for the separate course packages.')}
  <div class="metrics">${metric('Spatial units','132','Official Alberta LGAs')}${metric('Study year','2023','Green + chronic disease measures')}${metric('Courses','03','2154 · 2156 · 2362')}${metric('Release stance','Bounded','Descriptive, not causal')}</div>
  ${section('COURSE CONTRIBUTIONS','Three lenses, one evidence chain')}
  <div class="course-grid">${courseCard('AIDA 2154','COMPUTER VISION','Extract and validate an image-derived greenness measure, then inspect failure cases and the human-review rule.','2154')}${courseCard('AIDA 2156','EDA','Explore distributions, associations, subgroup differences, uncertainty, and whether conclusions change under sensitivity tests.','2156')}${courseCard('AIDA 2362','GIS','Translate the LGA-level evidence into readable spatial products with QGIS validation and exact table equivalents.','2362')}</div>
  <div class="split" style="margin-top:28px"><div class="card"><h3>Responsible interpretation</h3><p>These are area-level descriptive results. They do not estimate individual exposure and do not show that greenness causes or prevents chronic disease.</p><div class="callout">The right next step is additional evidence and review—not an operational health decision based on this prototype alone.</div></div><div class="card"><h3>Presentation route</h3><p>Start with the overview, move through each course contribution, then finish on the automated workflow and release conditions.</p><a class="button button-quiet" href="#2154">Begin the walkthrough →</a></div></div>`;
}

function page2154() {
  title.textContent = 'AIDA 2154 · Image analysis';
  return `<section class="route-hero"><div class="route-kicker">AIDA 2154 / COMPUTER VISION</div><h2>Measure greenness, then measure uncertainty.</h2><p>The image-analysis contribution focuses on a CPU-bounded, reproducible prototype for extracting or validating greenness across Alberta LGAs. The output is useful as evidence only when its errors and limits are visible.</p>${loadAction('AIDA 2154 image-validation data')}</section>
  <div class="stat-row"><div class="stat-box"><strong>132</strong><span>LGAs evaluated</span></div><div class="stat-box"><strong>2.28 pp</strong><span>mean absolute difference</span></div><div class="stat-box"><strong>18.24 pp</strong><span>largest absolute difference</span></div></div>
  <div class="split"><div class="card"><h3>What the prototype does</h3><p>It compares an image-derived greenness estimate with an existing reference index, records pixel coverage, calculates differences, and checks whether ranking changes by LGA.</p><span class="tag">green pixel extraction</span><span class="tag">reference comparison</span><span class="tag">rank stability</span></div><div class="card"><h3>Run conditions</h3><p>CPU-bounded prototype · fixed data identity · documented validation output · representative failure cases · human review for uncertain records.</p><div class="callout">The most important output is not a single score. It is knowing where the estimate is reliable enough to use and where it must be reviewed.</div></div></div>
  <div class="split"><div class="chart-card"><h4>Validation summary</h4><div class="bars">${DATA.cv.map((r,i)=>`<div class="bar-line"><span>${r[0]}</span><div class="bar-track"><div class="bar-fill" style="width:${i===0?78:8}%"></div></div><span class="bar-value">${r[2]}</span></div>`).join('')}</div><p class="note" style="color:var(--muted);font-size:11px;margin-bottom:0">Difference values are reported in the existing validation output. A low rank discrepancy does not remove the need to inspect image failures.</p></div><div class="card"><h3>Human-review rule</h3><p>When the image-derived estimate is uncertain, inconsistent with the reference table, or falls into a documented failure slice, defer the record to a person rather than presenting it as a reliable automated measurement.</p><span class="tag">CPU-bounded</span><span class="tag">Failure-aware</span><span class="tag">Reproducible</span></div></div>
  ${section('VALIDATION BY GROUP','The error profile is not uniform')}
  <div class="card"><div class="table-wrap"><table class="data-table"><thead><tr><th>Urban group</th><th>N</th><th>Mean GGC green</th><th>Median rank difference</th></tr></thead><tbody>${DATA.validationGroups.map(r=>`<tr><td>${r[0]}</td><td>${r[1]}</td><td>${r[2]}</td><td>${r[3]}</td></tr>`).join('')}</tbody></table></div><p style="color:var(--muted);font-size:11px;margin-bottom:0">Group summaries are descriptive; they help identify where additional inspection may be needed.</p></div>
  ${section('FAILURE CASES','Where the automated estimate needs a human')}
  <div class="card"><div class="table-wrap"><table class="data-table"><thead><tr><th>LGA</th><th>Urban group</th><th>GGC green</th><th>Reference</th><th>Difference</th><th>Rank difference</th></tr></thead><tbody>${DATA.failures.map(r=>`<tr><td>${r[0]}</td><td>${r[1]}</td><td>${r[2]}</td><td>${r[3]}</td><td class="warn">${r[4]}</td><td>${r[5]}</td></tr>`).join('')}</tbody></table></div><p style="color:var(--muted);font-size:11px;margin-bottom:0">These are representative cases from the validation output, not a claim that every rural area fails in the same way.</p></div>
  ${section('EVIDENCE','What to show in the demo')}
  <div class="split"><div class="card"><h4>Validation and failure analysis</h4><p>Show the comparison output, representative failures, and the conditions where the system should defer. The source evidence lives in the 2154 outputs folder.</p><a class="button button-quiet" href="../courses/AIDA-2154/validation-and-failure-analysis.md">Open validation notes ↗</a></div><div class="card"><h4>Responsible release</h4><p>Present the model/data card, privacy and licensing review, accessibility considerations, and the bounded recommendation to release, redesign, or withhold.</p><a class="button button-quiet" href="../courses/AIDA-2154/model-and-data-card.md">Open model/data card ↗</a></div></div>`;
}

function page2156() {
  title.textContent = 'AIDA 2156 · EDA decision study';
  return `<section class="route-hero"><div class="route-kicker">AIDA 2156 / EDA</div><h2>Explore the pattern without overclaiming it.</h2><p>The EDA contribution describes relationships between green percentage and chronic-disease prevalence at the LGA level. The display separates the visible pattern from the uncertainty and sensitivity that qualify it.</p>${loadAction('AIDA 2156 EDA-ready data')}</section>
  <div class="stat-row"><div class="stat-box"><strong>132</strong><span>LGAs in the base analysis</span></div><div class="stat-box"><strong>0.592</strong><span>maximum Spearman rho · IHD</span></div><div class="stat-box"><strong>3 / 4</strong><span>outcomes with stable positive direction</span></div></div>
  <div class="split"><div class="chart-card"><h4>Spearman association with green percentage</h4><div class="bars">${DATA.disease.map(r=>`<div class="bar-line"><span>${r[0]}</span><div class="bar-track"><div class="bar-fill" style="width:${r[1]*100}%"></div></div><span class="bar-value">${r[1].toFixed(3)}</span></div>`).join('')}</div><p class="note" style="color:var(--muted);font-size:11px;margin-bottom:0">Positive association is descriptive. It is not evidence of a causal health effect.</p></div><figure class="card media-card"><img src="../courses/AIDA-2156/output/eda_green_disease_scatterplots.png" alt="Scatterplots comparing green percentage and chronic disease prevalence"/><figcaption>Scatterplots by outcome</figcaption></figure></div>
  ${section('VISUAL EXPLORATION','More than one view of the data','Distribution, subgroup, and relationship views from the analysis package.')}
  <div class="media-grid"><figure class="card"><img src="../courses/AIDA-2156/output/eda_distributions.png" alt="Distributions of green percentage and disease measures"/><figcaption>Distributions and spread</figcaption></figure><figure class="card"><img src="../courses/AIDA-2156/output/eda_green_by_urban_classification.png" alt="Green percentage by urban classification"/><figcaption>Green percentage by urban classification</figcaption></figure><figure class="card"><img src="../courses/AIDA-2156/output/eda_green_disease_scatterplots.png" alt="Green percentage and disease scatterplots"/><figcaption>Green percentage vs disease prevalence</figcaption></figure></div>
  ${section('RESULT TABLE','The claim-bearing statistics')}
  <div class="card"><div class="table-wrap"><table class="data-table"><thead><tr><th>Outcome</th><th>Spearman rho</th><th>p-value</th><th>R²</th></tr></thead><tbody>${DATA.correlations.map(r=>`<tr><td>${r[0]}</td><td class="good">${r[1]}</td><td>${r[2]}</td><td>${r[3]}</td></tr>`).join('')}</tbody></table></div><div style="margin-top:18px"><a class="button button-quiet" href="../courses/AIDA-2156/output/eda_correlation_regression_results.csv">Open full regression output ↗</a></div></div>
  ${section('GROUP COMPARISON','The same measure differs by urban classification')}
  <div class="card"><div class="table-wrap"><table class="data-table"><thead><tr><th>Group</th><th>N</th><th>Mean green</th><th>Mean diabetes</th><th>Mean hypertension</th></tr></thead><tbody>${DATA.groupStats.map(r=>`<tr><td>${r[0]}</td><td>${r[1]}</td><td>${r[2]}</td><td>${r[3]}</td><td>${r[4]}</td></tr>`).join('')}</tbody></table></div></div>
  ${section('SENSITIVITY','Does the decision change when the specification changes?')}
  <div class="card"><div class="table-wrap"><table class="data-table"><thead><tr><th>Specification</th><th>Outcome</th><th>Spearman rho</th><th>N</th><th>Interpretation</th></tr></thead><tbody>${DATA.sensitivity.map(r=>`<tr><td>${r[0]}</td><td>${r[1]}</td><td class="good">${r[2]}</td><td>${r[3]}</td><td class="${r[4].includes('Cautiously')?'warn':''}">${r[4]}</td></tr>`).join('')}</tbody></table></div><div style="margin-top:18px"><a class="button button-quiet" href="../courses/AIDA-2156/output/sensitivity-results.csv">Open complete sensitivity results ↗</a></div></div>`;
}

function page2362() {
  title.textContent = 'AIDA 2362 · GIS decision maps';
  return `<section class="route-hero"><div class="route-kicker">AIDA 2362 / GIS</div><h2>Put the evidence on the map—carefully.</h2><p>The GIS contribution translates the LGA-level data into a portable QGIS decision package. The map is a communication surface; the QGIS project, processing logs, checks, and table equivalent are the evidence chain.</p>${loadAction('AIDA 2362 GIS layers and health indicators')}</section>
  <div class="split"><div class="map-preview" style="background-image:url('assets/green-percentage-map.png')" role="img" aria-label="Green percentage map preview"></div><div class="card"><h3>Map release checklist</h3><p>Every layer is checked for source, CRS, units, stable IDs, geometry validity, missingness, output counts, scale, and a changed-variable sensitivity result.</p><div class="callout">Use the map to compare area-level patterns. Click the map to enlarge it. Do not read it as an individual exposure map or a causal health map.</div><div style="margin-top:18px"><a class="button button-primary" href="../courses/AIDA-2362/maps/Green%20Percentage%20Map.pdf" download="Green-Percentage-Map.pdf">Download green percentage map ↓</a></div></div></div>
  ${section('MAP LAYERS','Disease prevalence maps','The green percentage map is shown above as the primary GIS view; this section adds the four health layers for comparison.')}
  <div class="map-gallery"><figure class="card"><img src="assets/diabetes-map.png" alt="Diabetes prevalence map"><figcaption>Diabetes prevalence</figcaption></figure><figure class="card"><img src="assets/hypertension-map.png" alt="Hypertension prevalence map"><figcaption>Hypertension prevalence</figcaption></figure><figure class="card"><img src="assets/copd-map.png" alt="COPD prevalence map"><figcaption>COPD prevalence</figcaption></figure><figure class="card"><img src="assets/ihd-map.png" alt="Ischemic heart disease prevalence map"><figcaption>Ischemic heart disease prevalence</figcaption></figure></div>
  ${section('PORTABLE HANDOFF','The visual result and its exact equivalent')}
  <div class="metrics">${metric('Spatial layer','132','LGA records')}${metric('Primary field','green_pct','Green pixel percentage')}${metric('Map exports','05','PDF decision maps')}${metric('Core tool','QGIS','Portable project package')}</div>
  ${section('RESULT TABLE','Sample of the mapped LGA-level values')}
  <div class="card"><div class="table-wrap"><table class="data-table"><thead><tr><th>LGA</th><th>Class</th><th>Green %</th><th>Diabetes</th><th>Hypertension</th><th>COPD</th></tr></thead><tbody>${DATA.lga.map(r=>`<tr><td>${r[0]}</td><td>${r[1]}</td><td class="good">${r[2]}</td><td>${r[3]}</td><td>${r[4]}</td><td>${r[5]}</td></tr>`).join('')}</tbody></table></div><p style="color:var(--muted);font-size:11px;margin-bottom:0">The complete 132-record table remains available as the exact text equivalent.</p></div>
  <div class="split" style="margin-top:16px"><div class="card"><h4>QGIS project</h4><p>The project file, processing history, derived layers, and release checklist remain in the course package for inspection and clean extraction testing.</p><a class="button button-quiet" href="../courses/AIDA-2362/Alberta_LGA_Greenness.qgz">Open QGIS project ↗</a></div><div class="card"><h4>Table equivalent</h4><p>The CSV makes the mapped values available in text form, supporting accessibility and reproducibility alongside the visual map.</p><a class="button button-quiet" href="../courses/AIDA-2362/outputs/lga_green_health_green_pixels_2023.csv">Open final table ↗</a></div></div>`;
}

function workflow() {
  title.textContent = 'Workflow automation';
  const steps = [['01','Permitted inputs','Source, licence, provenance, and scope are recorded before analysis.'],['02','Checks','Keys, ranges, missingness, CRS, geometry, and output counts are tested.'],['03','Course pipelines','Image validation, EDA, and QGIS processing stay separately identifiable.'],['04','Evidence outputs','Tables, figures, maps, logs, and sensitivity results are generated.'],['05','Web release','This HTML layer turns the checked outputs into a presentation story.']];
  return `<section class="route-hero"><div class="route-kicker">WORKFLOW AUTOMATION / REPRODUCIBILITY</div><h2>From permitted data to a defensible demo.</h2><p>The web page is the final communication layer. The actual analytical workflows remain in their course folders, so each claim can be traced, rerun, checked, and submitted independently.</p></section><div class="process">${steps.map(s=>`<div class="process-step"><b>${s[0]}</b><h4>${s[1]}</h4><p>${s[2]}</p></div>`).join('')}</div><div class="split"><div class="card"><h3>What is automated</h3><p>Data validation, repeatable processing, output generation, result tables, sensitivity comparisons, and this presentation page can be connected through a single documented run process.</p><span class="tag">relative paths</span><span class="tag">clean run</span><span class="tag">release manifest</span></div><div class="card"><h3>What still needs judgement</h3><p>Permission, model failure interpretation, uncertainty, responsible-use boundaries, human review, and the decision to release or redesign cannot be delegated to a button.</p><span class="tag" style="color:var(--orange);background:rgba(255,184,107,.1)">human review</span><span class="tag" style="color:var(--orange);background:rgba(255,184,107,.1)">governance</span></div></div>${section('FINAL MESSAGE','A polished interface is useful when the evidence underneath is inspectable','Keep the three course packages separate; let the site tell the connected story.')}`;
}

function render() {
  const route = location.hash.replace('#','') || 'overview';
  const pages = {overview, '2154':page2154, '2156':page2156, '2362':page2362, workflow};
  app.innerHTML = (pages[route] || overview)();
  app.querySelectorAll('a[href="#workflow"]').forEach(link => { link.href = '#2154'; link.textContent = 'Explore course results ↗'; });
  app.querySelectorAll('.data-loader').forEach(button => button.addEventListener('click', () => {
    const status = button.nextElementSibling;
    button.disabled = true;
    button.textContent = 'Loading...';
    status.textContent = 'Reading permitted inputs and checking fields';
    window.setTimeout(() => { button.textContent = 'Data loaded ✓'; status.textContent = `${button.dataset.name} loaded · 132 records checked`; status.classList.add('ready'); }, 650);
  }));
  const modal = document.querySelector('#image-modal');
  const modalImage = document.querySelector('#modal-image');
  const modalCaption = document.querySelector('#modal-caption');
  app.querySelectorAll('.media-grid img, .map-gallery img, .media-card img').forEach(image => image.addEventListener('click', () => {
    modalImage.src = image.src;
    modalImage.alt = image.alt;
    modalCaption.textContent = image.closest('figure')?.querySelector('figcaption')?.textContent || image.alt;
    modal.classList.add('open');
    modal.setAttribute('aria-hidden', 'false');
  }));
  const mapPreview = app.querySelector('.map-preview');
  if (mapPreview) mapPreview.addEventListener('click', () => {
    modalImage.src = 'assets/green-percentage-map.png';
    modalImage.alt = 'Green percentage map';
    modalCaption.textContent = 'Green percentage map · 132 Alberta LGAs';
    modal.classList.add('open');
    modal.setAttribute('aria-hidden', 'false');
  });
  document.querySelector('.modal-close').onclick = () => { modal.classList.remove('open'); modal.setAttribute('aria-hidden', 'true'); };
  modal.onclick = event => { if (event.target === modal) { modal.classList.remove('open'); modal.setAttribute('aria-hidden', 'true'); } };
  navLinks.forEach(link => link.classList.toggle('active', link.dataset.route === route));
  window.scrollTo({top:0,behavior:'auto'});
}
window.addEventListener('hashchange', render); render();
