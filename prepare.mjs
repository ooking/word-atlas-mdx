import { readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";
import { execFileSync } from "node:child_process";
import ts from "typescript";

const [source, out] = process.argv.slice(2);
const read = (path) => readFileSync(path, "utf8");
const words = JSON.parse(read(join(source, "data/word-atlas.json")));
const code = ts.transpileModule(read("highlight.ts"), {
  compilerOptions: {
    target: ts.ScriptTarget.ES2022,
    module: ts.ModuleKind.ESNext,
  },
}).outputText;
writeFileSync(join(out, "highlight.mjs"), code);
const { splitHighlight, tokenizeSegment } = await import(
  join(out, "highlight.mjs")
);
const atlas = {
  byWord: new Map(words.map(({ w, id }) => [w.toLowerCase(), { w, id }])),
};
const parts = Object.create(null);
for (const row of words) {
  if (!/^[a-zA-Z0-9_-]+$/.test(row.id))
    throw Error("Unsafe atlas ID: " + row.id);
  const tokens = (text) => tokenizeSegment(text, atlas, row.id, "");
  parts[row.id] = row.ex.map(({ en }) => {
    const match = splitHighlight(en, row.w);
    const segments = match
      ? [
          ...tokens(match[0]),
          { kind: "mark", text: match[1] },
          ...tokens(match[2]),
        ]
      : tokens(en);
    return segments.map((s) => [s.kind, s.text, s.ref?.w]);
  });
}
writeFileSync(join(out, "parts.json"), JSON.stringify(parts));
for (const [name, color] of [
  ["volume-2", "#1a2035"],
  ["lightbulb", "#cb922c"],
]) {
  const nodes = JSON.parse(read("node_modules/lucide-static/icon-nodes.json"))[
    name
  ];
  const shapes = nodes
    .map(
      ([tag, attrs]) =>
        `<${tag} ${Object.entries(attrs)
          .map(([k, v]) => `${k}="${v}"`)
          .join(" ")}/>`,
    )
    .join("");
  const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="60" height="60" fill="none" stroke="${color}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">${shapes}</svg>`;
  execFileSync(
    "magick",
    ["-background", "none", "svg:-", join(out, name + ".png")],
    { input: svg },
  );
}
