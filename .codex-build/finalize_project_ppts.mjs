import fs from "node:fs/promises";
import path from "node:path";
import { pathToFileURL } from "node:url";
const TOOL = "C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1123-915-0_26.1123.915.0_x64__3k8sg7r9htsxt/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs";
const { FileBlob, PresentationFile } = await import(pathToFileURL(TOOL).href);
const skill = "C:/Users/chenl/.codex/plugins/cache/openai-primary-runtime/presentations/26.1123.11515/skills/presentations";
const { finalizePresentation } = await import(pathToFileURL(path.join(skill, "container_tools/artifact_tool_utils.mjs")).href);
const root = "C:/Users/chenl/RDP-Fall-2026/aida-final-project-chen-liu";
const srcDir = path.join(root, "presentation", "pptx");
const finalDir = path.join(root, "presentation", "final-ppts");
const staging = path.join(root, ".codex-build", "finalizer");
await fs.mkdir(finalDir, { recursive: true }); await fs.mkdir(staging, { recursive: true });
const names = ["AIDA-2154-image-analysis.pptx", "AIDA-2156-exploratory-data-analysis.pptx", "AIDA-2362-gis-decision-package.pptx"];
for (const name of names) {
  const src = path.join(srcDir, name);
  const p = await PresentationFile.importPptx(await FileBlob.load(src));
  const candidate = path.join(staging, `candidate-${name}`);
  await (await PresentationFile.exportPptx(p)).save(candidate);
  const finalPath = path.join(finalDir, name);
  const result = await finalizePresentation({
    explicitTotalSlideCount: 4,
    requiredNativeTableOwnerSlides: [],
    requiredNativeChartOwnerSlides: [],
    workspaceDir: root,
    candidatePath: candidate,
    finalPath,
    pythonExecutable: "C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1123-915-0_26.1123.915.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe",
    integrityValidatorPath: path.join(skill, "container_tools/inspect_presentation_package_integrity.py"),
    layoutValidatorPath: path.join(skill, "container_tools/inspect_presentation_layout_geometry.py"),
    layoutArgs: ["--expected-slide-size-emu", "12192000,6858000", "--validate-bullet-geometry", "--validate-heading-fit"],
    fontPolicy: { basis: "design", families: ["Arial"] },
    verifyArtifactToolImport: true,
    receiptPath: path.join(staging, `${name}.validation.json`),
  });
  console.log(name, result?.status ?? "validated");
}
