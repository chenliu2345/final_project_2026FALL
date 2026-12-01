import fs from "node:fs/promises";
import path from "node:path";
import { pathToFileURL } from "node:url";

const TOOL = "C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1123-915-0_26.1123.915.0_x64__3k8sg7r9htsxt/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs";
const { Presentation, PresentationFile } = await import(pathToFileURL(TOOL).href);

const root = "C:/Users/chenl/RDP-Fall-2026/aida-final-project-chen-liu";
const out = path.join(root, "presentation", "pptx");
await fs.mkdir(out, { recursive: true });

const W = 1280, H = 720;
const colors = {
  ink: "#17302B", muted: "#52645F", paper: "#F7F4EE", white: "#FFFFFF",
  green: "#1E6B5C", greenLight: "#E8F1ED", greenLine: "#B8D1C6",
  blue: "#365C7D", blueLight: "#E9F0F5", blueLine: "#BDD0DE",
  ochre: "#9A6A2F", ochreLight: "#F4EBDD", ochreLine: "#D8BE99",
  line: "#D7DED9", gray: "#738087"
};

function addText(slide, text, left, top, width, height, fontSize, color=colors.ink, bold=false) {
  const s = slide.shapes.add({ geometry: "textbox", position: { left, top, width, height }, text: { text }, fill: "none", line: { style: "solid", fill: "none", width: 0 } });
  s.text.style = { fontSize, color, bold };
  return s;
}
function addBox(slide, left, top, width, height, fill=colors.white, line=colors.line) {
  return slide.shapes.add({ geometry: "roundRect", position: { left, top, width, height }, fill, line: { style: "solid", fill: line, width: 1 }, borderRadius: "rounded-xl" });
}
function addArrow(slide, left, top, width, color=colors.muted) {
  return slide.shapes.add({ geometry: "line", position: { left, top, width, height: 0 }, line: { style: "solid", fill: color, width: 3, beginArrowType: "none", endArrowType: "triangle" } });
}
function addFooter(slide, text) { addText(slide, text, 76, 674, 1130, 20, "11pt", colors.gray); }
function addKicker(slide, text, color) { addText(slide, text, 72, 56, 800, 30, "16pt", color, true); }
function addTitle(slide, text, color=colors.ink) { addText(slide, text, 72, 108, 1120, 72, "29pt", color, true); }
function addStep(slide, x, num, title, body, fill, line, accent) {
  addBox(slide, x, 250, 240, 220, fill, line);
  addText(slide, num, x+22, 274, 50, 30, "17pt", accent, true);
  addText(slide, title, x+22, 318, 195, 34, "20pt", colors.ink, true);
  addText(slide, body, x+22, 370, 196, 74, "15pt", colors.muted);
}
async function addImage(slide, file, left, top, width, height) {
  const bytes = await fs.readFile(file);
  slide.images.add({ blob: bytes.buffer.slice(bytes.byteOffset, bytes.byteOffset + bytes.byteLength), contentType: "image/png", fit: "cover", position: { left, top, width, height }, geometry: "roundRect", borderRadius: "rounded-xl" });
}

function make2154() {
  const p = Presentation.create({ slideSize: { width: W, height: H } });
  let s = p.slides.add(); s.background.fill = colors.paper;
  s.shapes.add({ geometry: "rect", position: { left: 0, top: 0, width: 24, height: H }, fill: colors.green, line: { style: "solid", fill: colors.green, width: 0 } });
  addKicker(s, "AIDA 2154 · IMAGE ANALYSIS", colors.green);
  addText(s, "Can the greenness measure be trusted?", 72, 150, 1000, 80, "42pt");
  addText(s, "Start with image-derived Green % and test whether the measure is reproducible, comparable, and interpretable.", 76, 270, 980, 80, "22pt", colors.muted);
  addText(s, "Greenness and Chronic Disease Prevalence across Alberta LGAs", 76, 612, 900, 32, "14pt", colors.gray);

  s = p.slides.add(); s.background.fill = colors.paper; addKicker(s, "PROJECT ROLE", colors.green); addTitle(s, "2154 checks the input measure before it enters the downstream analysis");
  addBox(s, 88, 250, 320, 190, colors.greenLight, colors.greenLine); addText(s, "INPUTS", 116, 282, 220, 32, "17pt", colors.green, true); addText(s, "2023 Green/grey raster\nIndependent vegetation-index raster\nOfficial LGA boundaries", 116, 328, 260, 100, "16pt");
  addArrow(s, 430, 345, 100); addBox(s, 540, 250, 320, 190); addText(s, "VALIDATION", 570, 282, 220, 32, "17pt", colors.green, true); addText(s, "Pixel summaries\nRank comparison\nSubgroups and failures", 570, 328, 260, 100, "17pt");
  addArrow(s, 882, 345, 100); addBox(s, 992, 250, 220, 190, colors.greenLight, colors.greenLine); addText(s, "OUTPUTS", 1022, 282, 160, 32, "17pt", colors.green, true); addText(s, "Metrics\nLimits\nDecision", 1022, 328, 170, 100, "16pt");
  addText(s, "Relationship: 2154 checks measure quality, 2156 studies area-level patterns, and 2362 packages the work for GIS use.", 88, 548, 1100, 60, "20pt", colors.muted); addFooter(s, "Based on the AIDA 2154 course brief and shared project materials");

  s = p.slides.add(); s.background.fill = colors.paper; addKicker(s, "WORKFLOW", colors.green); addTitle(s, "Each step leaves evidence that someone else can trace");
  addStep(s, 78, "01", "Read and check", "CRS, dimensions, valid pixels, 132 LGAs", colors.white, colors.line, colors.green); addArrow(s, 326, 355, 34);
  addStep(s, 368, "02", "Compute measure", "Keep the same spatial boundary and generate Green %", colors.white, colors.line, colors.green); addArrow(s, 616, 355, 34);
  addStep(s, 658, "03", "Compare consistency", "Ranks, groups, differences, and failure cases", colors.white, colors.line, colors.green); addArrow(s, 906, 355, 34);
  addStep(s, 948, "04", "Make a bounded judgment", "State what the evidence can and cannot support", colors.greenLight, colors.greenLine, colors.green);
  addText(s, "Boundary: the independent raster is a reference, not ground truth; the result supports exploratory use only.", 78, 548, 1100, 60, "20pt", colors.muted); addFooter(s, "Code and notebooks support reproducibility and follow-up questions");

  s = p.slides.add(); s.background.fill = colors.paper; addKicker(s, "PRESENTATION FOCUS", colors.green); addTitle(s, "The 2154 conclusion is about when the measure is trustworthy");
  addBox(s, 78, 248, 520, 250); addText(s, "SHOW", 108, 282, 200, 32, "19pt", colors.green, true); addText(s, "• Validation workflow\n• Consistency or rank result\n• One failure case\n• One human-review rule", 108, 334, 420, 130, "20pt");
  addBox(s, 648, 248, 520, 250, colors.greenLight, colors.greenLine); addText(s, "SAY EXPLICITLY", 678, 282, 260, 32, "19pt", colors.green, true); addText(s, "• The reference raster is not ground truth\n• Mixed pixels affect Green %\n• Results do not describe individuals\n• Next step: add independent validation evidence", 678, 334, 430, 130, "18pt");
  addText(s, "Backup files: AIDA2154_Image_Analysis.ipynb, validation-and-failure-analysis.md, claim-evidence-index.csv", 78, 570, 1090, 50, "16pt", colors.gray); addFooter(s, "Align the final presentation with the D2L presentation/demo requirements");
  return p;
}

function make2156() {
  const p = Presentation.create({ slideSize: { width: W, height: H } });
  let s = p.slides.add(); s.background.fill = "#F4F6F2"; s.shapes.add({ geometry: "rect", position: { left: 0, top: 0, width: 24, height: H }, fill: colors.blue, line: { style: "solid", fill: colors.blue, width: 0 } });
  addKicker(s, "AIDA 2156 · EXPLORATORY DATA ANALYSIS", colors.blue); addText(s, "What patterns appear between\ngreenness and chronic disease?", 72, 150, 1000, 150, "42pt"); addText(s, "Use 2023 area-level data for descriptive analysis, sensitivity analysis, and careful interpretation.", 76, 350, 900, 80, "22pt", colors.muted); addText(s, "Greenness and Chronic Disease Prevalence across Alberta LGAs", 76, 612, 900, 32, "14pt", colors.gray);

  s = p.slides.add(); s.background.fill = "#F4F6F2"; addKicker(s, "PROJECT ROLE", colors.blue); addTitle(s, "2156 uses the checked Green % to study area-level health patterns");
  addBox(s, 78, 248, 500, 240, colors.blueLight, colors.blueLine); addText(s, "QUESTION", 108, 282, 220, 32, "19pt", colors.blue, true); addText(s, "Across the 2023 LGAs, what patterns appear between Green % and diabetes, hypertension, COPD, and IHD prevalence?", 108, 334, 420, 100, "20pt");
  addBox(s, 650, 248, 500, 240, colors.white, colors.line); addText(s, "RELATIONSHIP", 680, 282, 320, 32, "19pt", colors.blue, true); addText(s, "2154 validates the measure\n2156 explains statistical patterns and uncertainty\n2362 delivers maps and the portable spatial package", 680, 334, 420, 100, "19pt");
  addText(s, "Boundary: this is an area-level ecological analysis. It does not describe individuals or establish causation.", 78, 548, 1100, 60, "20pt", colors.muted); addFooter(s, "Based on the AIDA 2156 course brief and analysis plan");

  s = p.slides.add(); s.background.fill = "#F4F6F2"; addKicker(s, "WORKFLOW", colors.blue); addTitle(s, "Check the data before interpreting the pattern");
  addStep(s, 78, "01", "Define the unit", "132 LGAs, 2023, and clear denominators", colors.white, colors.line, colors.blue); addArrow(s, 326, 355, 34);
  addStep(s, 368, "02", "Check the data", "Fields, ranges, missingness, and join counts", colors.white, colors.line, colors.blue); addArrow(s, 616, 355, 34);
  addStep(s, 658, "03", "Run the analysis", "Distributions, associations, groups, bootstrap intervals", colors.white, colors.line, colors.blue); addArrow(s, 906, 355, 34);
  addStep(s, 948, "04", "Test robustness", "Change a consequential setting and check the takeaway", colors.blueLight, colors.blueLine, colors.blue);
  addText(s, "Outputs: report/app, figures, tables, claim-evidence index, and sensitivity results.", 78, 548, 1100, 60, "20pt", colors.muted); addFooter(s, "Show one figure, one sensitivity result, and one bounded conclusion");

  s = p.slides.add(); s.background.fill = "#F4F6F2"; addKicker(s, "PRESENTATION FOCUS", colors.blue); addTitle(s, "2156 turns “looks related” into a cautious, evidence-linked description");
  addBox(s, 78, 248, 520, 250); addText(s, "EVIDENCE TO SHOW", 108, 282, 300, 32, "19pt", colors.blue, true); addText(s, "• One relationship or subgroup figure\n• One uncertainty result\n• One sensitivity analysis\n• One claim-to-evidence link", 108, 334, 420, 130, "20pt");
  addBox(s, 648, 248, 520, 250, colors.blueLight, colors.blueLine); addText(s, "SAY EXPLICITLY", 678, 282, 260, 32, "19pt", colors.blue, true); addText(s, "• Association is not causation\n• One year limits interpretation\n• Denominators affect comparisons\n• Spatial dependence and confounding remain", 678, 334, 430, 130, "19pt");
  addText(s, "Backup files: AIDA2156_EDA.ipynb, analysis-plan.md, claim-evidence-index.csv, sensitivity-results.csv", 78, 570, 1110, 50, "16pt", colors.gray); addFooter(s, "Show the conclusion together with uncertainty, sensitivity, and limitations");
  return p;
}

async function make2362() {
  const p = Presentation.create({ slideSize: { width: W, height: H } });
  let s = p.slides.add(); s.background.fill = "#FBF6EF"; s.shapes.add({ geometry: "rect", position: { left: 0, top: 0, width: 24, height: H }, fill: colors.ochre, line: { style: "solid", fill: colors.ochre, width: 0 } });
  addKicker(s, "AIDA 2362 · GIS DECISION PACKAGE", colors.ochre); addText(s, "Turn the analysis into\na reproducible GIS package", 72, 150, 900, 150, "42pt"); addText(s, "Use QGIS to organize data, spatial processing, maps, validation, and limitations into a package others can open and inspect.", 76, 350, 900, 90, "22pt", colors.muted); addText(s, "Greenness and Chronic Disease Prevalence across Alberta LGAs", 76, 612, 900, 32, "14pt", colors.gray);

  s = p.slides.add(); s.background.fill = "#FBF6EF"; addKicker(s, "PROJECT ROLE", colors.ochre); addTitle(s, "2362 turns the 2154 and 2156 evidence into a usable spatial product");
  addBox(s, 78, 248, 300, 220, colors.ochreLight, colors.ochreLine); addText(s, "FROM 2154", 108, 282, 180, 32, "19pt", colors.ochre, true); addText(s, "Checked Green %\nMeasure limits and validation notes", 108, 334, 220, 90, "20pt");
  addArrow(s, 400, 350, 80, colors.ochre);
  addBox(s, 500, 248, 300, 220, colors.white, colors.line); addText(s, "QGIS WORKFLOW", 530, 282, 220, 32, "19pt", colors.ochre, true); addText(s, "Relative paths\nProcessing history\nSpatial joins and checks", 530, 334, 220, 90, "20pt");
  addArrow(s, 822, 350, 80, colors.ochre);
  addBox(s, 922, 248, 280, 220, colors.ochreLight, colors.ochreLine); addText(s, "FROM 2156", 952, 282, 180, 32, "19pt", colors.ochre, true); addText(s, "Health measures and interpretation limits\nMaps and table equivalents", 952, 334, 210, 90, "18pt");
  addText(s, "Relationship: 2362 is the delivery layer. It does not replace 2154 validation or 2156 statistical interpretation.", 78, 548, 1100, 60, "20pt", colors.muted); addFooter(s, "Based on the AIDA 2362 course brief, release checklist, and QGIS project");

  s = p.slides.add(); s.background.fill = "#FBF6EF"; addKicker(s, "WORKFLOW", colors.ochre); addTitle(s, "The spatial handoff starts with input checks and ends with a portable QGIS package");
  addStep(s, 78, "01", "Prepare layers", "Source, permission, CRS, date, fields", colors.white, colors.line, colors.ochre); addArrow(s, 326, 355, 34, colors.ochre);
  addStep(s, 368, "02", "Run processing", "Zonal statistics, joins, and maps", colors.white, colors.line, colors.ochre); addArrow(s, 616, 355, 34, colors.ochre);
  addStep(s, 658, "03", "Validate output", "Geometry, IDs, counts, paths, cross-tool consistency", colors.white, colors.line, colors.ochre); addArrow(s, 906, 355, 34, colors.ochre);
  addStep(s, 948, "04", "Package the handoff", "QGZ, GeoPackage, CSV, manifest", colors.ochreLight, colors.ochreLine, colors.ochre);
  addText(s, "Open the QGIS project or map, then point to its table equivalent and validation record.", 78, 548, 1100, 60, "20pt", colors.muted); addFooter(s, "Code and Processing history support reproducibility rather than the main story");

  s = p.slides.add(); s.background.fill = "#FBF6EF"; addKicker(s, "PRESENTATION FOCUS", colors.ochre); addTitle(s, "The 2362 handoff should be openable, traceable, checkable, and understandable");
  await addImage(s, path.join(root, "web/assets/green-percentage-map.png"), 78, 238, 470, 300);
  addBox(s, 594, 238, 574, 300, colors.ochreLight, colors.ochreLine); addText(s, "SHOW", 628, 272, 220, 32, "19pt", colors.ochre, true); addText(s, "• One decision map\n• One QGIS-to-result walkthrough\n• One check: CRS, IDs, counts, or relative paths\n• One limitation and no-go condition\n• Next evidence needed", 628, 324, 470, 170, "17pt");
  addText(s, "Backup files: Alberta_LGA_Greenness.qgz, maps/, validation/, release-checklist.md", 78, 580, 1100, 42, "16pt", colors.gray); addFooter(s, "The map is the entry point; validation records and the manifest make the handoff reproducible");
  return p;
}

async function saveDeck(p, name) {
  for (let i = 0; i < p.slides.items.length; i++) {
    await p.export({ slide: p.slides.items[i], format: "png", scale: 1 });
  }
  const pptx = await PresentationFile.exportPptx(p);
  const file = path.join(out, name);
  await pptx.save(file);
  return file;
}

const files = [];
files.push(await saveDeck(make2154(), "AIDA-2154-image-analysis.pptx"));
files.push(await saveDeck(make2156(), "AIDA-2156-exploratory-data-analysis.pptx"));
files.push(await saveDeck(await make2362(), "AIDA-2362-gis-decision-package.pptx"));
console.log(JSON.stringify(files, null, 2));
