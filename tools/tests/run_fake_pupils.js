// Runs the LIVE marker code from index.html on the fake pupil answers and lists every disagreement.
const fs = require("fs"), path = require("path"), ROOT = path.join(__dirname, "..", "..");
const html = fs.readFileSync(path.join(ROOT, "index.html"), "utf8");
const code = html.slice(html.indexOf("// Short answer marker"), html.indexOf("function signIn"));
global.window = {}; require(path.join(ROOT, "data.js"));
const M = new Function(code + "; return { pointMet, sixMet };")();
const FAKE = require(process.argv[2] ? path.resolve(process.argv[2]) : "./fake_pupils.js"), qs = {};
for (const u of window.APP_DATA.units) { u.saq.forEach(q => qs[q.id] = ["saq", q]); u.six.forEach(q => qs[q.id] = ["six", q]) }
let n = 0, bad = 0, over = 0, under = 0;
for (const [id, answers] of Object.entries(FAKE)) {
  const [kind, q] = qs[id];
  for (const [ans, want] of answers) {
    n++;
    const got = kind === "saq" ? q.points.filter(p => M.pointMet(ans, p.k, p.x)).length
                               : Math.min(6, q.points.filter((p, i) => q.rules ? M.pointMet(ans, q.rules[i].k, q.rules[i].x) : M.sixMet(ans, p)).length);
    if (got !== want) { bad++; got > want ? over++ : under++; console.log(`${got > want ? "TOO HIGH" : "TOO LOW "} ${id} app ${got}, should be ${want}: ${ans}`) }
  }
}
console.log(`\n${n} fake answers, ${n - bad} marked right, ${over} too high, ${under} too low`);
process.exit(bad ? 1 : 0);
