import fs from "node:fs/promises";
import path from "node:path";
import { pathToFileURL } from "node:url";
const TOOL = "C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1123-915-0_26.1123.915.0_x64__3k8sg7r9htsxt/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs";
const { FileBlob, PresentationFile } = await import(pathToFileURL(TOOL).href);
const root = "C:/Users/chenl/RDP-Fall-2026/aida-final-project-chen-liu";
const dir = path.join(root, "presentation", "pptx");
const renderDir = path.join(root, ".codex-build", "renders");
await fs.mkdir(renderDir, { recursive: true });
for (const name of ["AIDA-2154-image-analysis.pptx", "AIDA-2156-exploratory-data-analysis.pptx", "AIDA-2362-gis-decision-package.pptx"]) {
  const p = await PresentationFile.importPptx(await FileBlob.load(path.join(dir, name)));
  for (let i = 0; i < p.slides.items.length; i++) {
    const png = await p.export({ slide: p.slides.items[i], format: "png", scale: 1 });
    await fs.writeFile(path.join(renderDir, `${name.replace(".pptx", "")}-${i+1}.png`), new Uint8Array(await png.arrayBuffer()));
  }
  console.log(`${name}: ${p.slides.items.length} slides`);
}
