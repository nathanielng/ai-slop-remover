const fs = require("fs");
const text = fs.readFileSync("docs/setup.md", "utf8");
if (!text.includes("Setup finished without errors.")) throw new Error("setup.md must show the success line");
