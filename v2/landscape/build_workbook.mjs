import fs from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";
import {
  SpreadsheetFile,
  Workbook,
} from "/Users/lynakim/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const DATA = path.join(HERE, "data");
const OUTPUT = path.join(HERE, "robotics_benchmark_landscape_2026-09-05.xlsx");
const PREVIEWS = path.join(HERE, "previews");

const colors = {
  navy: "#16324F",
  teal: "#0F766E",
  blue: "#2D6CDF",
  paleBlue: "#EAF1FB",
  paleTeal: "#E8F5F2",
  amber: "#E9C46A",
  paleAmber: "#FFF5D6",
  red: "#B42318",
  paleRed: "#FDECEC",
  green: "#287A4D",
  paleGreen: "#E8F4EC",
  ink: "#17212B",
  muted: "#5C6773",
  line: "#D8E0E8",
  white: "#FFFFFF",
};

function parseCsv(text) {
  const rows = [];
  let row = [];
  let cell = "";
  let quoted = false;
  for (let i = 0; i < text.length; i += 1) {
    const ch = text[i];
    if (ch === '"') {
      if (quoted && text[i + 1] === '"') {
        cell += '"';
        i += 1;
      } else {
        quoted = !quoted;
      }
    } else if (ch === "," && !quoted) {
      row.push(cell);
      cell = "";
    } else if (ch === "\n" && !quoted) {
      row.push(cell.endsWith("\r") ? cell.slice(0, -1) : cell);
      rows.push(row);
      row = [];
      cell = "";
    } else {
      cell += ch;
    }
  }
  if (cell.length || row.length) {
    row.push(cell);
    rows.push(row);
  }
  return rows;
}

function columnName(indexOneBased) {
  let value = indexOneBased;
  let out = "";
  while (value > 0) {
    value -= 1;
    out = String.fromCharCode(65 + (value % 26)) + out;
    value = Math.floor(value / 26);
  }
  return out;
}

function coerceRows(rows) {
  const numericHeaders = new Set([
    "family_count",
    "family_share_pct",
    "promising_family_count",
    "share_of_promising_pct",
  ]);
  const headers = rows[0];
  return rows.map((row, rowIndex) => row.map((value, colIndex) => {
    if (rowIndex > 0 && numericHeaders.has(headers[colIndex]) && value !== "") {
      return Number(value);
    }
    return value;
  }));
}

const sheetSpecs = [
  ["Resources", "resources.csv", "ResourcesTable"],
  ["Versions", "versions.csv", "VersionsTable"],
  ["Eval Designs", "evaluation_designs.csv", "EvalDesignsTable"],
  ["Deep Audit", "deep_audit_shortlist.csv", "DeepAuditTable"],
  ["Coverage", "coverage_matrix.csv", "CoverageTable"],
  ["Coverage Gaps", "coverage_gaps.csv", "CoverageGapsTable"],
  ["Lane A Gaps", "lane_a_gap_counts.csv", "LaneAGapsTable"],
  ["Relationships", "relationships.csv", "RelationshipsTable"],
  ["Screening", "screening_log.csv", "ScreeningTable"],
  ["Search Log", "search_log.csv", "SearchLogTable"],
  ["Evidence", "evidence_facts.csv", "EvidenceTable"],
  ["Sentinels", "sentinels.csv", "SentinelsTable"],
  ["Exclusion QC", "exclusion_review_log.csv", "ExclusionQCTable"],
  ["Unresolved", "unresolved_resolution_log.csv", "UnresolvedTable"],
  ["Closure Passes", "closure_pass_screening.csv", "ClosurePassesTable"],
  ["Version Recon", "version_reconciliation.csv", "VersionReconTable"],
];

const loaded = new Map();
for (const [sheetName, fileName] of sheetSpecs) {
  const text = await fs.readFile(path.join(DATA, fileName), "utf8");
  loaded.set(sheetName, coerceRows(parseCsv(text)));
}

const lastDataRow = Object.fromEntries(
  [...loaded.entries()].map(([sheetName, rows]) => [sheetName, rows.length]),
);
const familyCount = loaded.get("Resources").length - 1;
// build_registry.mjs writes exactly one base design per family before any
// additional version-specific designs, so rows 2..familyCount+1 are the
// family-level evidence census used by the summary cards.
const lastFamilyDesignRow = familyCount + 1;
const promisingRow = loaded.get("Coverage").find(
  (row) => row[0] === "lane_a_class" && row[1] === "A_promising_missing_data",
);
const promisingFamilyCount = Number(promisingRow?.[2] ?? 0);
const closureRecords = loaded.get("Closure Passes").slice(1);
const closureCellCount = new Set(
  closureRecords.map((row) => `${row[0]}|${row[1]}|${row[2]}`),
).size;
const closureExposedCount = closureRecords.filter((row) => row[6] !== "no_results_exposed").length;
const p11ExposedCount = closureRecords.filter(
  (row) => row[0] === "P11" && row[6] !== "no_results_exposed",
).length;
const p12ExposedCount = closureRecords.filter(
  (row) => row[0] === "P12" && row[6] !== "no_results_exposed",
).length;
const versionReconciliationCount = loaded.get("Version Recon").length - 1;
const exclusionReviewCount = loaded.get("Exclusion QC").length - 1;
const residualUnresolvedCount = loaded.get("Unresolved").slice(1)
  .filter((row) => row[3] === "retain_unresolved").length;

const workbook = Workbook.create();
workbook.setColorScheme({
  name: "Research Landscape",
  themeColors: {
    accent1: colors.teal,
    accent2: colors.blue,
    bg1: colors.white,
    tx1: colors.ink,
  },
});

const summary = workbook.worksheets.add("Executive Summary");
const guide = workbook.worksheets.add("Guide");
for (const [sheetName] of sheetSpecs) workbook.worksheets.add(sheetName);

function styleDataSheet(sheetName, tableName, rows) {
  const sheet = workbook.worksheets.getItem(sheetName);
  const rowCount = rows.length;
  const colCount = rows[0].length;
  const endColumn = columnName(colCount);
  const fullRange = sheet.getRange(`A1:${endColumn}${rowCount}`);
  fullRange.values = rows;
  fullRange.format = {
    font: { name: "Aptos", size: 9, color: colors.ink },
    verticalAlignment: "top",
    wrapText: true,
  };
  fullRange.format.borders = { preset: "all", style: "thin", color: colors.line };
  sheet.getRange(`A1:${endColumn}1`).format = {
    fill: colors.navy,
    font: { name: "Aptos", size: 10, bold: true, color: colors.white },
    horizontalAlignment: "center",
    verticalAlignment: "center",
    wrapText: true,
    rowHeight: 34,
  };
  if (rowCount > 1) sheet.getRange(`A2:${endColumn}${rowCount}`).format.rowHeight = 54;
  sheet.showGridLines = false;
  sheet.freezePanes.freezeRows(1);
  if (colCount >= 10) sheet.freezePanes.freezeColumns(2);
  sheet.tabColor = sheetName === "Deep Audit" || sheetName === "Lane A Gaps"
    ? colors.amber
    : colors.teal;

  const headers = rows[0];
  for (let index = 0; index < headers.length; index += 1) {
    const header = headers[index];
    const col = columnName(index + 1);
    let width = 18;
    if (header.endsWith("_id") || header === "status" || header === "included") width = 12;
    if (header.includes("date")) width = 14;
    if (header.includes("count") || header.includes("pct")) width = 18;
    if (header.includes("url")) width = 34;
    if (header === "title") width = 36;
    if (header.includes("summary") || header.includes("notes") || header.includes("coverage") || header.includes("changes") || header.includes("scope") || header.includes("rationale") || header.includes("adjudication") || header.includes("trigger") || header.includes("interpretation")) width = 44;
    if (header.includes("task") || header.includes("capability") || header.includes("missing") || header.includes("matrix") || header.includes("readout") || header.includes("evidence") || header.includes("contribution") || header.includes("blocker") || header.includes("use")) width = 34;
    sheet.getRange(`${col}1:${col}${rowCount}`).format.columnWidth = width;
    if (header.includes("url")) {
      sheet.getRange(`${col}2:${col}${rowCount}`).format.font = {
        name: "Aptos", size: 9, color: colors.blue,
      };
    }
  }

  const table = sheet.tables.add(`A1:${endColumn}${rowCount}`, true, tableName);
  table.showBandedColumns = false;
  table.showFilterButton = true;

  const applyTextRule = (headerName, text, fill, fontColor = colors.ink) => {
    const index = headers.indexOf(headerName);
    if (index < 0 || rowCount < 2) return;
    const col = columnName(index + 1);
    sheet.getRange(`${col}2:${col}${rowCount}`).conditionalFormats.add("containsText", {
      text,
      format: { fill, font: { bold: true, color: fontColor } },
    });
  };

  applyTextRule("lane_a_class", "A_promising_missing_data", colors.paleAmber);
  applyTextRule("lane_a_class", "A_sim_only", colors.paleBlue);
  applyTextRule("lane_a_class", "A_enabler_only", "#EEF0F2");
  applyTextRule("lane_a_class", "A_not_fit", colors.paleRed, colors.red);
  applyTextRule("decision", "include", colors.paleGreen, colors.green);
  applyTextRule("decision", "exclude", "#F2F3F5", colors.muted);
  applyTextRule("decision", "awaiting_information", colors.paleAmber, colors.red);
  applyTextRule("status", "retrieved", colors.paleGreen, colors.green);

  const countIndex = headers.indexOf("family_count");
  if (countIndex >= 0 && rowCount > 1) {
    const col = columnName(countIndex + 1);
    sheet.getRange(`${col}2:${col}${rowCount}`).conditionalFormats.add("dataBar", {
      color: colors.teal,
      gradient: true,
    });
  }
  const gapIndex = headers.indexOf("promising_family_count");
  if (gapIndex >= 0 && rowCount > 1) {
    const col = columnName(gapIndex + 1);
    sheet.getRange(`${col}2:${col}${rowCount}`).conditionalFormats.add("dataBar", {
      color: colors.amber,
      gradient: true,
    });
  }
  const pctIndexes = [headers.indexOf("family_share_pct"), headers.indexOf("share_of_promising_pct")]
    .filter((index) => index >= 0);
  for (const index of pctIndexes) {
    const col = columnName(index + 1);
    sheet.getRange(`${col}2:${col}${rowCount}`).format.numberFormat = "0.0\"%\"";
  }
}

for (const [sheetName, , tableName] of sheetSpecs) {
  styleDataSheet(sheetName, tableName, loaded.get(sheetName));
}

guide.getRange("A1:H2").merge();
guide.getRange("A1").values = [["Workbook guide"]];
guide.getRange("A1:H2").format = {
  fill: colors.navy,
  font: { name: "Aptos Display", size: 22, bold: true, color: colors.white },
  verticalAlignment: "center",
};
guide.getRange("A4:B22").values = [
  ["Field", "Meaning"],
  ["Release status", "Gate 3 frozen; bounded systematic high-recall landscape, not an exhaustive census."],
  ["Evidence cutoff", "2026-09-05"],
  ["Freeze date", "2026-09-06"],
  ["Primary unit", "Reusable benchmark or evaluation-resource family. Versions are separate records."],
  ["Lane A", "METR-compatible system success-versus-competent-human-duration horizon. All hard gates must pass."],
  ["Lane B", "Descriptive reported-capability frontier at the exact system/checkpoint × task × condition level."],
  ["Track P", "Prospective measurement design. It is not a third historical analytical lane."],
  ["Human time", "A person directly performs the matched physical task; teleoperation, demo length, robot runtime, and timeout are separate."],
  ["A_promising_missing_data", "Physical or hybrid resource with useful ingredients, but at least one hard Lane A gate fails or is unknown."],
  ["A_enabler_only", "Contributes metrology, timing, hardware, or protocol components but cannot support a system horizon itself."],
  ["A_sim_only", "Simulation evidence; excluded from primary physical Lane A."],
  ["A_not_fit", "Reusable manipulation resource whose outcome/protocol structure is not compatible with Lane A."],
  ["Unknown", "Not established from a primary source; never interpreted as a negative value."],
  ["Multi-label counts", "Settings, embodiments, resource types, and outcomes may sum above 100%."],
  ["Closure evidence", `${closureCellCount}/48 P11/P12 cells logged; ${closureExposedCount} exposed results screened (${p11ExposedCount} P11; ${p12ExposedCount} P12).`],
  ["Residual unresolved", `${residualUnresolvedCount} records retained with missing evidence and explicit recheck triggers.`],
  ["Coverage gaps", "Inaccessible or unpublished official indexes remain documented limitations; they are not interpreted as zero-yield."],
  ["Source of truth", "CSV tables in v2/landscape/data, generated by build_registry.mjs."],
];
guide.getRange("A4:B4").format = {
  fill: colors.teal,
  font: { name: "Aptos", size: 10, bold: true, color: colors.white },
};
guide.getRange("A4:B22").format.borders = { preset: "all", style: "thin", color: colors.line };
guide.getRange("A5:A22").format = { font: { name: "Aptos", bold: true, color: colors.navy }, verticalAlignment: "top" };
guide.getRange("B5:B22").format = { font: { name: "Aptos", color: colors.ink }, wrapText: true, verticalAlignment: "top" };
guide.getRange("A1:A22").format.columnWidth = 24;
guide.getRange("B1:B22").format.columnWidth = 86;
guide.getRange("A4:B22").format.rowHeight = 34;
guide.showGridLines = false;
guide.freezePanes.freezeRows(4);
guide.tabColor = colors.navy;

summary.getRange("A1:J2").merge();
summary.getRange("A1").values = [["Robot-Manipulation Benchmark & Evaluation Landscape"]];
summary.getRange("A1:J2").format = {
  fill: colors.navy,
  font: { name: "Aptos Display", size: 22, bold: true, color: colors.white },
  verticalAlignment: "center",
};
summary.getRange("A3:J3").merge();
summary.getRange("A3").values = [["Gate 3 frozen • bounded systematic high-recall landscape as of 2026-09-05 • not a historical frontier"]];
summary.getRange("A3:J3").format = {
  fill: colors.paleBlue,
  font: { name: "Aptos", size: 10, bold: true, color: colors.navy },
  verticalAlignment: "center",
};

summary.getRange("A5:B9").values = [
  ["Registry", "Count"],
  ["Included families", ""],
  ["Version records", ""],
  ["Deep-audited resources", ""],
  ["Sentinels retrieved", ""],
];
summary.getRange("B6:B9").formulas = [
  [`=COUNTA(Resources!$A$2:$A$${lastDataRow.Resources})`],
  [`=COUNTA(Versions!$A$2:$A$${lastDataRow.Versions})`],
  [`=COUNTA('Deep Audit'!$A$2:$A$${lastDataRow["Deep Audit"]})`],
  [`=COUNTIF(Sentinels!$E$2:$E$${lastDataRow.Sentinels},\"retrieved\")`],
];
summary.getRange("D5:E9").values = [
  ["Lane A class", "Families"],
  ["A-ready", ""],
  ["Promising, missing data", ""],
  ["Enabler only", ""],
  ["Simulation only", ""],
];
summary.getRange("E6:E9").formulas = [
  [`=SUMIFS(Coverage!$C$2:$C$${lastDataRow.Coverage},Coverage!$A$2:$A$${lastDataRow.Coverage},\"lane_a_class\",Coverage!$B$2:$B$${lastDataRow.Coverage},\"A_ready\")`],
  [`=SUMIFS(Coverage!$C$2:$C$${lastDataRow.Coverage},Coverage!$A$2:$A$${lastDataRow.Coverage},\"lane_a_class\",Coverage!$B$2:$B$${lastDataRow.Coverage},\"A_promising_missing_data\")`],
  [`=SUMIFS(Coverage!$C$2:$C$${lastDataRow.Coverage},Coverage!$A$2:$A$${lastDataRow.Coverage},\"lane_a_class\",Coverage!$B$2:$B$${lastDataRow.Coverage},\"A_enabler_only\")`],
  [`=SUMIFS(Coverage!$C$2:$C$${lastDataRow.Coverage},Coverage!$A$2:$A$${lastDataRow.Coverage},\"lane_a_class\",Coverage!$B$2:$B$${lastDataRow.Coverage},\"A_sim_only\")`],
];
summary.getRange("G5:H9").values = [
  ["Evidence availability", "Families"],
  ["Exact trial denominators", ""],
  ["Raw trials available", ""],
  ["Matched direct-human trials", ""],
  ["Unresolved candidates", ""],
];
summary.getRange("H6:H9").formulas = [
  [`=COUNTIF('Eval Designs'!$N$2:$N$${lastFamilyDesignRow},\"yes\")`],
  [`=COUNTIF('Eval Designs'!$O$2:$O$${lastFamilyDesignRow},\"yes\")`],
  [`=COUNTIF('Eval Designs'!$P$2:$P$${lastFamilyDesignRow},\"matched_human_trials\")`],
  [`=COUNTIF(Unresolved!$D$2:$D$${lastDataRow.Unresolved},\"retain_unresolved\")`],
];

for (const range of ["A5:B9", "D5:E9", "G5:H9"]) {
  summary.getRange(range).format.borders = { preset: "all", style: "thin", color: colors.line };
}
for (const range of ["A5:B5", "D5:E5", "G5:H5"]) {
  summary.getRange(range).format = {
    fill: colors.teal,
    font: { name: "Aptos", size: 10, bold: true, color: colors.white },
    horizontalAlignment: "center",
  };
}
summary.getRange("A6:H9").format = {
  font: { name: "Aptos", size: 10, color: colors.ink },
  verticalAlignment: "center",
};
for (const range of ["B6:B9", "E6:E9", "H6:H9"]) {
  summary.getRange(range).format = {
    fill: colors.paleTeal,
    font: { name: "Aptos Display", size: 15, bold: true, color: colors.teal },
    horizontalAlignment: "center",
    verticalAlignment: "center",
  };
}

summary.getRange("A12:B17").values = [
  ["Lane A family class", "Count"],
  ["A-ready", ""],
  ["Promising, missing data", ""],
  ["Enabler only", ""],
  ["Simulation only", ""],
  ["Not fit", ""],
];
summary.getRange("B13:B17").formulas = [
  ["=E6"], ["=E7"], ["=E8"], ["=E9"],
  [`=SUMIFS(Coverage!$C$2:$C$${lastDataRow.Coverage},Coverage!$A$2:$A$${lastDataRow.Coverage},\"lane_a_class\",Coverage!$B$2:$B$${lastDataRow.Coverage},\"A_not_fit\")`],
];
summary.getRange("A12:B12").format = {
  fill: colors.navy,
  font: { name: "Aptos", bold: true, color: colors.white },
};
summary.getRange("A12:B17").format.borders = { preset: "all", style: "thin", color: colors.line };
const laneChart = summary.charts.add("bar", summary.getRange("A12:B17"));
laneChart.title = `Lane A readiness across ${familyCount} families`;
laneChart.hasLegend = false;
laneChart.setPosition("D11", "J23");

summary.getRange("A20:C30").values = [
  ["Missing hard gate", "Families", "Share"],
  ...Array.from({ length: 10 }, (_, index) => ["", "", ""]),
];
for (let row = 21; row <= 30; row += 1) {
  const sourceRow = row - 19;
  summary.getRange(`A${row}:C${row}`).formulas = [[
    `='Lane A Gaps'!A${sourceRow}`,
    `='Lane A Gaps'!B${sourceRow}`,
    `='Lane A Gaps'!C${sourceRow}/100`,
  ]];
}
summary.getRange("A20:C20").format = {
  fill: colors.navy,
  font: { name: "Aptos", bold: true, color: colors.white },
};
summary.getRange("A20:C30").format.borders = { preset: "all", style: "thin", color: colors.line };
summary.getRange("C21:C30").format.numberFormat = "0.0%";
const gapChart = summary.charts.add("bar", summary.getRange("A20:B30"));
gapChart.title = `Missing gates among ${promisingFamilyCount} promising families`;
gapChart.hasLegend = false;
gapChart.setPosition("E24", "J39");

summary.getRange("A42:J44").merge();
summary.getRange("A42").values = [["Bottom line: no resource located in the bounded landscape is Lane A-ready. The field supplies complementary components, but not one compatible physical human-time × reliability × history dataset."]];
summary.getRange("A42:J44").format = {
  fill: colors.paleRed,
  font: { name: "Aptos", size: 12, bold: true, color: colors.red },
  verticalAlignment: "center",
  wrapText: true,
  borders: { preset: "outside", style: "medium", color: colors.red },
};
summary.getRange("A46:J48").merge();
summary.getRange("A46").values = [[`Recommended sequence: align on and freeze the Lane A, Lane B, and Track P protocols → audit all ${promisingFamilyCount} promising families → decide Lane A mechanically → execute the independent benchmark-anchored and system-anchored Lane B searches.`]];
summary.getRange("A46:J48").format = {
  fill: colors.paleAmber,
  font: { name: "Aptos", size: 11, bold: true, color: colors.navy },
  verticalAlignment: "center",
  wrapText: true,
  borders: { preset: "outside", style: "medium", color: colors.amber },
};
summary.getRange("A50:J52").merge();
summary.getRange("A50").values = [[`Gate 3 is frozen under amendment v1.1: ${closureCellCount}/48 bounded closure cells logged, ${closureExposedCount} exposed results screened, ${versionReconciliationCount}/${familyCount} family histories reconciled, ${exclusionReviewCount}/13 exclusions independently reviewed, and 18/18 sentinels retrieved. ${residualUnresolvedCount} residual unresolved records and all interface gaps remain published limitations.`]];
summary.getRange("A50:J52").format = {
  fill: colors.paleBlue,
  font: { name: "Aptos", size: 10, color: colors.navy },
  verticalAlignment: "center",
  wrapText: true,
};

summary.getRange("A1:A52").format.columnWidth = 31;
summary.getRange("B1:B52").format.columnWidth = 14;
summary.getRange("C1:C52").format.columnWidth = 12;
summary.getRange("D1:D52").format.columnWidth = 29;
summary.getRange("E1:E52").format.columnWidth = 14;
summary.getRange("F1:F52").format.columnWidth = 4;
summary.getRange("G1:G52").format.columnWidth = 29;
summary.getRange("H1:H52").format.columnWidth = 14;
summary.getRange("I1:J52").format.columnWidth = 14;
summary.getRange("A5:J52").format.rowHeight = 24;
summary.showGridLines = false;
summary.freezePanes.freezeRows(3);
summary.tabColor = colors.navy;

workbook.recalculate();

const sheetInspection = await workbook.inspect({
  kind: "workbook,sheet,table,formula",
  maxChars: 12000,
  tableMaxRows: 3,
  tableMaxCols: 5,
  tableMaxCellChars: 80,
});
console.log(sheetInspection.ndjson ?? sheetInspection);

const formulaErrors = [];
for (const sheet of [summary, guide, ...sheetSpecs.map(([name]) => workbook.worksheets.getItem(name))]) {
  for (const errorValue of [
    "#REF!", "#DIV/0!", "#VALUE!", "#NAME?", "#N/A",
    "#NUM!", "#NULL!", "#SPILL!", "#CALC!",
  ]) {
    const found = workbook.findCells({
      searchTerm: errorValue,
      sheetId: sheet.name,
      options: { maxResults: 25, matchFormulas: false },
    });
    if ((found?.matches?.length ?? found?.items?.length ?? 0) > 0) {
      formulaErrors.push({ sheet: sheet.name, errorValue, found });
    }
  }
}
if (formulaErrors.length) throw new Error(`Formula errors: ${JSON.stringify(formulaErrors)}`);

await fs.mkdir(PREVIEWS, { recursive: true });
const previewSpecs = [
  ["Executive Summary", "A1:J52", 1],
  ["Guide", "A1:H22", 1],
  ...sheetSpecs.map(([name]) => {
    const rows = loaded.get(name);
    const endCol = columnName(rows[0].length);
    return [name, `A1:${endCol}${Math.min(rows.length, 24)}`, 0.75];
  }),
];
for (const [sheetName, range, scale] of previewSpecs) {
  const blob = await workbook.render({ sheetName, range, scale, format: "png" });
  const bytes = new Uint8Array(await blob.arrayBuffer());
  const slug = sheetName.toLowerCase().replaceAll(/[^a-z0-9]+/g, "_").replaceAll(/^_|_$/g, "");
  await fs.writeFile(path.join(PREVIEWS, `${slug}.png`), bytes);
}

const xlsx = await SpreadsheetFile.exportXlsx(workbook);
await xlsx.save(OUTPUT);
console.log(JSON.stringify({ output: OUTPUT, previews: previewSpecs.length, formulaErrors: 0 }, null, 2));
