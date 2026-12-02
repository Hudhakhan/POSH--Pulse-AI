const fs = require("fs");
const { JSDOM } = require("jsdom");

const html = fs.readFileSync("files/Telangana_LC_Finder.html", "utf8");
const dom = new JSDOM(html, {
  runScripts: "dangerously",
  url: "https://example.org/?d=Khammam",
  pretendToBeVisual: true,
  beforeParse(w) {
    w.HTMLElement.prototype.scrollIntoView = function () {};
    w.print = function () {};
    w.__blobs = [];
    const RealBlob = w.Blob;
    w.URL.createObjectURL = (b) => { w.__blobs.push(b); return "blob:test"; };
    w.URL.revokeObjectURL = () => {};
    w.HTMLAnchorElement.prototype.click = function () { w.__lastDownload = this.download; };
  }
});
const w = dom.window, doc = w.document;
const errs = [];
w.addEventListener("error", e => errs.push(String(e.message)));
const results = [];
function check(name, cond, extra) { results.push([cond ? "PASS" : "FAIL", name, extra || ""]); }
function txt(id) { const e = doc.getElementById(id); return e ? e.textContent.trim() : "<missing " + id + ">"; }
function cardFor(name) {
  return Array.from(doc.querySelectorAll("#list .card")).find(c => c.getAttribute("data-d") === name);
}

// 1. deep link
const kh = cardFor("Khammam");
check("deep link ?d=Khammam opens the Khammam card", !!kh && kh.classList.contains("open"));
check("deep link sets the page title", doc.title.startsWith("Khammam —"), doc.title);
check("deep link highlights the map path", !!doc.querySelector('#mapsvg path.sel[data-d="Khammam"]'));
check("deep link keeps all 33 cards visible", doc.querySelectorAll("#list .card").length === 33, String(doc.querySelectorAll("#list .card").length));
check("deep link leaves the search box empty", doc.getElementById("q").value === "", doc.getElementById("q").value);
check("history keeps a shareable query", w.location.search === "?d=Khammam", w.location.search);

// 2. tracker present
const card = cardFor("Khammam");
check("tracker panel exists on the card", !!card.querySelector(".logbox .addlog"));
check("copy-link button exists on the card", !!card.querySelector(".copylink"));
check("tracker starts empty", /No contact test recorded/.test(card.querySelector(".entries").textContent));

// 3. add an entry
card.querySelector(".lm").value = "call";
card.querySelector(".ld").value = "2026-11-28";
card.querySelector(".lo").value = "answered";
card.querySelector(".ln").value = "Junior Assistant confirmed the committee";
card.querySelector(".addlog").click();

const c2 = cardFor("Khammam");
check("entry is listed with its date", /2026-11-28/.test(c2.querySelector(".entries").textContent));
check("entry shows the outcome label", /Reached/.test(c2.querySelector(".entries").textContent));
check("card badge shows reached + date", /reached: 2026-11-28/.test(c2.querySelector(".badge").textContent));
check("contact-checked row shows the verified date", /2026-11-28/.test(c2.querySelectorAll("dd")[7].textContent));
check("card stays open after logging", c2.classList.contains("open"));
check("log is written to browser storage", (w.localStorage.getItem("lc_test_log_v1") || "").includes("Khammam"));
check("hero pill counts the test", /1 of 33 reached/.test(txt("stat-attempts")), txt("stat-attempts"));

// second entry, non-reached
c2.querySelector(".lm").value = "email";
c2.querySelector(".ld").value = "2026-11-29";
c2.querySelector(".lo").value = "bounced";
c2.querySelector(".addlog").click();
const c3 = cardFor("Khammam");
check("two entries listed", c3.querySelectorAll(".entries .entry").length === 2, String(c3.querySelectorAll(".entries .entry").length));
check("newest entry sorts first", /2026-11-29/.test(c3.querySelector(".entries .entry").textContent));
check("reached count still 1 of 33", /1 of 33 reached/.test(txt("stat-attempts")), txt("stat-attempts"));
check("test count shows 2", /2 tests logged/.test(txt("stat-attempts")), txt("stat-attempts"));

// 4. CSV exports
w.download = function (name, text) { w.__csv = { name, text }; };
w.downloadAllCSV();
check("33-district CSV file name", w.__csv.name === "POSH-Pulse_Telangana_LC_33_Districts.csv", w.__csv.name);
const lines = w.__csv.text.trim().split("\r\n");
check("CSV has a header and 33 rows", lines.length === 34, String(lines.length));
check("CSV carries Khammam and its phone", /Khammam/.test(w.__csv.text) && /08742-224641/.test(w.__csv.text));
check("CSV records the contact test", /Reached 2026-11-28/.test(w.__csv.text));
check("CSV has a BOM for Excel", w.__csv.text.charCodeAt(0) === 0xfeff);

w.downloadLogCSV();
check("log CSV file name", w.__csv.name === "POSH-Pulse_Contact_Test_Log.csv", w.__csv.name);
check("log CSV has header + 2 rows", w.__csv.text.trim().split("\r\n").length === 3, w.__csv.text);
check("log CSV carries the note", /Junior Assistant confirmed/.test(w.__csv.text));

// 5. remove an entry
c3.querySelector(".entries .entry .del").click();
check("removing an entry leaves one", cardFor("Khammam").querySelectorAll(".entries .entry").length === 1);

// 6. language switch keeps the card and translates the tracker
doc.getElementById("lang").click(); // Telugu
const cte = cardFor("Khammam");
check("Telugu: card still open", !!cte && cte.classList.contains("open"));
check("Telugu: tracker heading translated", /సంప్రదింపు/.test(cte.querySelector(".logbox h3").textContent), cte.querySelector(".logbox h3").textContent);
check("html lang attribute follows the language", doc.documentElement.lang === "te", doc.documentElement.lang);
doc.getElementById("lang").click(); // Hindi
const chi = cardFor("Khammam");
check("Hindi: tracker heading translated", /संपर्क/.test(chi.querySelector(".logbox h3").textContent), chi.querySelector(".logbox h3").textContent);
check("Hindi: html lang", doc.documentElement.lang === "hi", doc.documentElement.lang);
doc.getElementById("lang").click(); // English
check("English restored", doc.documentElement.lang === "en");

// 7. the official call record, 1 December 2026
check("Adilabad shows the call outcome, not 'not telephoned'",
  /1\.12\.2026/.test(cardFor("Adilabad").querySelectorAll("dd")[7].textContent) &&
  /no connection/.test(cardFor("Adilabad").querySelectorAll("dd")[7].textContent),
  cardFor("Adilabad").querySelectorAll("dd")[7].textContent);
check("Bhadradri Kothagudem shows the confirmed call",
  /confirmed the committee/.test(cardFor("Bhadradri Kothagudem").querySelectorAll("dd")[7].textContent),
  cardFor("Bhadradri Kothagudem").querySelectorAll("dd")[7].textContent);
check("Khammam shows the office did not know the committee",
  /never heard of the committee/.test(cardFor("Khammam").querySelectorAll("dd")[7].textContent),
  cardFor("Khammam").querySelectorAll("dd")[7].textContent);
check("Rajanna Sircilla, never called, says so",
  /not called yet/.test(cardFor("Rajanna Sircilla").querySelectorAll("dd")[7].textContent),
  cardFor("Rajanna Sircilla").querySelectorAll("dd")[7].textContent);
check("start-here block sits above the district list",
  !!doc.getElementById("starthere") &&
  doc.getElementById("starthere").compareDocumentPosition(doc.getElementById("list")) & 4);

// 8. tested panel
check("tested panel present", !!doc.getElementById("tested"));
check("tested panel is collapsed by default", !doc.getElementById("tested").hasAttribute("open"));

// 9. clutter/regressions
check("no console errors", errs.length === 0, errs.join(" | "));
check("all 33 cards render", doc.querySelectorAll("#list .card").length === 33, String(doc.querySelectorAll("#list .card").length));

const fails = results.filter(r => r[0] === "FAIL");
results.forEach(r => console.log(r[0] + "  " + r[1] + (r[2] && r[0] === "FAIL" ? "  -> " + r[2] : "")));
console.log("\n" + (results.length - fails.length) + "/" + results.length + " passed");
process.exit(fails.length ? 1 : 0);
