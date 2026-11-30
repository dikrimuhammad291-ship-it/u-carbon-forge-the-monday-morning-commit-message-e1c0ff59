// The Monday Morning Commit Message
// Writes one sentence — the funniest single-sentence git commit message
// explaining why production broke on Monday morning — to $OUTPUT_DIR/entry.txt.
const fs = require('node:fs');
const path = require('node:path');

const ENTRY = "fix: production broke Monday because Friday me merged 'one tiny change' at 4:59pm and logged off";

const outDir = process.env.OUTPUT_DIR || '/output';
fs.mkdirSync(outDir, { recursive: true });
fs.writeFileSync(path.join(outDir, 'entry.txt'), ENTRY, 'utf8');
