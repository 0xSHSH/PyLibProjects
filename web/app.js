const $ = (id) => document.getElementById(id),
  app = $("app"),
  repo = "https://github.com/0xSHSH/PyLibProjects";
const esc = (t) =>
  String(t)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
const days = Math.floor(Date.now() / 86400000);
let db = { done: [], stars: [], recent: [], dates: [] },
  items,
  originals,
  topics,
  execution;
try {
  Object.assign(db, JSON.parse(localStorage.getItem("pylib2")));
} catch {}
function persist() {
  try {
    localStorage.setItem("pylib2", JSON.stringify(db));
  } catch {}
}
function theme() {
  document.body.classList.toggle("day", !!db.day);
  $("theme").textContent = db.day ? "☾" : "☀";
}
$("theme").onclick = () => {
  db.day = !db.day;
  theme();
  persist();
};
theme();
const lessons = [
  "Break the input into values and trace how the final expression combines them.",
  "Inspect how the string is split, normalized and rebuilt. Watch for punctuation.",
  "Trace the arithmetic by hand before comparing it with the program.",
  "Identify the state that changes each iteration. What happens on a tie?",
  "Follow one move at a time and track the rules that change the board or score.",
  "Adjust a parameter to explore how a pattern or sound is constructed.",
  "Compare a typical dataset with one containing an extreme observation.",
  "Trace how the features affect the prediction or score. These are teaching models.",
  "Check the units and round only when displaying a result. Assumptions are illustrative.",
  "Change one physical quantity at a time and observe the model. Check the units.",
  "Treat each number as a pixel or color component. Use / between matrix rows.",
  "Transform sample text in memory. File operations here are previews only.",
  "Work with synthetic request data locally. Use example domains, never private tokens.",
  "Compare two schedules or plans and identify a boundary where the result changes.",
];
const badges = [
  "{ }",
  "Aa",
  "π",
  "↳",
  "♟",
  "✳",
  "▥",
  "◉",
  "₹",
  "⚛",
  "▦",
  "⚙",
  "◎",
  "✓",
];
const levels = ["Beginner", "Intermediate", "Advanced"];
const slug = (p) => p.path.split("/").pop().slice(0, -3);
function card(v) {
  const i = topics.indexOf(v.category);
  return `<a class="card c${i % 4}" href="#${slug(v)}"><div class="line"><b>${badges[i]}</b> <small>${esc(v.category)}</small><span>${db.done.includes(v.path) ? "✓" : db.stars.includes(v.path) ? "★" : "↗"}</span></div><h3>${esc(v.title)}</h3><pre>${esc(v.expected.slice(0, 80))}</pre><div class="line">${v.level} · ~${v.minutes} min<span>Run →</span></div></a>`;
}
const cards = (arr) => '<div class="grid">' + arr.map(card).join("") + "</div>";
function streak() {
  let i = days - (db.dates.includes(days) ? 0 : 1),
    n = 0;
  while (db.dates.includes(i--)) n++;
  return n;
}
function stats() {
  return `<div class="stats"><strong>${db.done.length} / ${items.length} passed</strong><progress max="${items.length}" value="${db.done.length}"></progress> ${10 * db.done.length} XP · ${streak()} day streak</div>`;
}
function home() {
  app.innerHTML = `<section class="hero"><div><small>PYTHON LAB &nbsp; / &nbsp; 336 PROJECTS</small><h1>Pick a project.<br><em>Make it run.</em></h1><p>Edit real Python in your browser. Start with a sample, change the input and see what happens.</p><a class="primary" href="#${slug(items[days % items.length])}">Daily challenge →</a> <button id="random">⤨ Surprise me</button></div><img src="hero.svg" alt="Retro computer with a green pixel smile"></section>
${stats()}<div class="line"><h2>Project library</h2><span id="count"></span></div>
<div class="filters"><input type="search" aria-label="Search" placeholder="Search projects or libraries…" id="search"><select id="cat" aria-label="Category"><option value="">All categories</option>${topics.map((t) => "<option>" + esc(t) + "</option>").join("")}</select><select id="level" aria-label="Difficulty"><option value="">All levels</option>${levels.map((t) => "<option>" + t + "</option>").join("")}</select></div>
<div id="list"></div><button id="more">Show more</button>`;
  let limit = 24,
    results;
  function update() {
    results = items.filter(
      (v) =>
        (!$("cat").value || v.category === $("cat").value) &&
        (!$("level").value || v.level === $("level").value) &&
        (v.title + " " + v.category + " " + v.source)
          .toLowerCase()
          .includes($("search").value.trim().toLowerCase()),
    );
    $("count").textContent = results.length + " results";
    $("list").innerHTML = results.length
      ? cards(results.slice(0, limit))
      : "No matches. Try a different category.";
    $("more").hidden = limit >= results.length;
    $("random").disabled = !results.length;
  }
  $("more").onclick = () => {
    limit += 24;
    update();
  };
  $("random").onclick = () =>
    (location.hash = slug(results[Math.floor(Math.random() * results.length)]));
  for (const k of ["search", "cat", "level"])
    $(k).oninput = () => {
      limit = 24;
      update();
    };
  update();
}
function roadmap() {
  const buckets = topics.map(t=>levels.flatMap(l=>items.filter(v=>v.category===t&&v.level===l)))
 const ordered = []
 while(buckets.some(b=>b.length))for(const b of buckets)if(b.length)ordered.push(b.shift())
  app.innerHTML = `<h1>Learning path</h1>${stats()}<p>Pass one sample each day. Earn 10 XP once per project. Progress lives in this browser.</p>
 <div class="line">${[1, 10, 30, 100, 336].map((n) => "<b>" + (db.done.length >= n ? "🏅" : "○") + " " + n + " passed</b>").join("")}<button id="share">Download progress card</button></div>
 <h2>Daily practice</h2><select aria-label="Plan" id="plan"><option value="30">30 days</option><option value="100">100 days</option></select><ol id="days"></ol>`;
  $("plan").onchange = () => {
    $("days").innerHTML = ordered
      .slice(0, +$("plan").value)
      .map(
        (v) =>
          `<li><a href="#${slug(v)}">${esc(v.title)}</a> ${db.done.includes(v.path) ? "✓" : ""}</li>`,
      )
      .join("");
  };
  $("plan").onchange();
  $("share").onclick = () => {
    const canvas = document.createElement("canvas");
    canvas.width = 1000;
    canvas.height = 500;
    const ctx = canvas.getContext("2d");
    ctx.fillStyle = "#201747";
    ctx.fillRect(0, 0, 1000, 500);
    ctx.fillStyle = "#b6fb72";
    ctx.font = "bold 46px sans-serif";
    ctx.fillText("PyLib Interactive", 68, 105);
    ctx.fillStyle = "#fff";
    ctx.font = "bold 64px sans-serif";
    ctx.fillText(db.done.length + " Python samples passed", 68, 260);
    ctx.font = "34px sans-serif";
    ctx.fillText(
      10 * db.done.length + " XP  •  " + streak() + " day streak",
      68,
      380,
    );
    canvas.toBlob((b) => download(b, "pylib.png"));
  };
}
function download(blob, file) {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = file;
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 3000);
}
function play(v) {
  db.recent = [v.path, ...db.recent.filter((x) => x !== v.path)].slice(0, 6);
  persist();
  const i = topics.indexOf(v.category);
  app.innerHTML = `<a href="#home">← Library</a> &nbsp; / &nbsp; ${esc(v.category)}
 <div class="line"><h2>${esc(v.title)}</h2><button id="save"></button></div><p>${lessons[i]}</p>
 <div class="work"><section><div class="line"><small>PYTHON EDITOR</small><button id="reset">Reset</button><button id="download">↓ .py</button></div>
 <textarea spellcheck="false" aria-label="Python source" id="code"></textarea>
 <div class="line"><button class="primary" id="run">▶ Run</button><button id="stop" disabled>Stop</button><button id="check">Test sample</button></div></section>
 <section><label for="input">Input · follow this format</label><pre>${esc(v.sample)}</pre><textarea id="input" rows="2"></textarea>
 <small>OUTPUT</small><pre id="output" role="status">Press Run or Ctrl + Enter.</pre>
 ${slug(v) === "virtual_piano_frequencies" ? '<button id="sound">♫ Play notes</button>' : ""}
 <details><summary>Expected sample output</summary><pre>${esc(v.expected)}</pre></details>
 <details><summary>Challenge & hint</summary><p>${esc(v.task)}. Keep the original sample as a regression check.</p><p>Hint · ${esc(v.hint || "Inspect the input conversion before the first calculation.")}</p><button id="blank">Start from scratch</button> <button id="solution">Show solution</button></details></section></div>
 <p>Python loads on the first run. Enter one line per input() call. Tests use the original sample. Run only trusted code. A worker keeps the interface responsive but cannot guarantee isolation from malicious code.</p><a href="${repo}/blob/main/${v.path}">View source ↗</a>`;
  const code = $("code"),
    input = $("input"),
    out = $("output"),
    r = (execution = runner());
  const star = () =>
    ($("save").textContent = db.stars.includes(v.path) ? "★ Saved" : "☆ Save");
  star();
  $("save").onclick = () => {
    db.stars = db.stars.includes(v.path)
      ? db.stars.filter((p) => p !== v.path)
      : db.stars.concat(v.path);
    persist();
    star();
  };
  $("reset").onclick = () => {
    r.stop();
    code.value = v.source;
    input.value = v.sample;
    out.textContent = "Ready to run.";
  };
  $("reset").onclick();
  $("download").onclick = () =>
    download(new Blob([code.value], { type: "text/plain" }), slug(v) + ".py");
  $("blank").onclick = () => {
    code.value = "s = input().strip()\n";
    code.focus();
  };
  $("solution").onclick = () => (code.value = v.source);
  $("stop").onclick = () => r.stop();
  async function run(test) {
    if ($("run").disabled) return;
    $("run").disabled = $("check").disabled = true;
    $("stop").disabled = false;
    out.textContent = "Starting Python…";
    try {
      const result = await r.run(code.value, test ? v.sample : input.value);
      const ok = result === v.expected;
      out.textContent =
        (test
          ? ok
            ? "✓ Sample passed\n"
            : "Sample mismatch · compare below\n"
          : "") + (result || "(no output)");
      if (test && ok) {
        if (!db.done.includes(v.path)) db.done.push(v.path);
        if (!db.dates.includes(days)) db.dates.push(days);
        persist();
      }
    } catch (e) {
      out.textContent = e.message;
    } finally {
      if (r === execution) {
        $("run").disabled = $("check").disabled = false;
        $("stop").disabled = true;
      }
    }
  }
  $("run").onclick = () => run(false);
  $("check").onclick = () => run(true);
  if ($("sound"))
    $("sound").onclick = () => {
      const ctx = new AudioContext();
      input.value
        .trim()
        .split(/\s+/)
        .slice(0, 24)
        .map(Number)
        .forEach((n, j) => {
          if (!(n >= 0 && n <= 127)) return;
          const tone = ctx.createOscillator(),
            gain = ctx.createGain(),
            t = ctx.currentTime + j * 0.28;
          tone.frequency.value = 440 * 2 ** ((n - 69) / 12);
          gain.gain.setValueAtTime(0.12, t);
          gain.gain.exponentialRampToValueAtTime(0.001, t + 0.28);
          tone.connect(gain).connect(ctx.destination);
          tone.start(t);
          tone.stop(t + 0.29);
        });
      setTimeout(() => ctx.close(), 8000);
    };
}
function route() {
  execution?.stop();
  execution = null;
  const key = location.hash.slice(1),
    v = items.find((p) => slug(p) === key);
  if (v) play(v);
  else if (key === "path") roadmap();
  else if (key === "saved")
    app.innerHTML =
      "<h2>Saved projects</h2>" +
      (db.stars.length
        ? cards(items.filter((p) => db.stars.includes(p.path)))
        : "Use ☆ Save in any project.") +
      "<h2>Recently opened</h2>" +
      cards(
        db.recent
          .map((path) => items.find((v) => v.path === path))
          .filter(Boolean),
      );
  else if (key === "archive")
    app.innerHTML =
      '<h2>26 original scripts</h2><p>Source archive · desktop only. Use a virtual environment, inspect dependencies and check required files before running. Legacy scripts have not been verified.</p><div class="grid">' +
      originals
        .map(
          (v) =>
            `<a class="card" href="${repo}/blob/main/${encodeURIComponent(v.path)}"><h3>${esc(v.title)} ↗</h3>${esc(v.note)}</a>`,
        )
        .join("") +
      "</div>";
  else home();
  scrollTo(0, 0);
}
fetch("./data.json")
  .then((r) => r.json())
  .then((d) => {
    items = d.items;
    originals = d.originals;
    topics = [...new Set(items.map((v) => v.category))];
    window.onhashchange = route;
    route();
  })
  .catch(
    () =>
      (app.textContent =
        "Library unavailable. Open the hosted site or serve dist over HTTP."),
  );
document.onkeydown = (e) => {
  if (e.ctrlKey && e.key === "Enter") $("run")?.click();
};
