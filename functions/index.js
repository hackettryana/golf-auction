const functions = require("firebase-functions");
const admin = require("firebase-admin");
const https = require("https");

admin.initializeApp();
const db = admin.firestore();

// Fetches live Masters scores and writes them to Firestore.
// Runs every 5 minutes during tournament week.
exports.fetchMastersScores = functions
  .region("us-east4")
  .pubsub.schedule("every 5 minutes")
  .onRun(async () => {
    const url = "https://www.masters.com/en_US/scores/feeds/2026/scores.json";

    const raw = await new Promise((resolve, reject) => {
      const req = https.get(url, {
        headers: {
          "User-Agent": "Mozilla/5.0",
          "Accept": "application/json",
        },
      }, (res) => {
        let data = "";
        res.on("data", chunk => data += chunk);
        res.on("end", () => resolve(data));
      });
      req.on("error", reject);
      req.setTimeout(10000, () => { req.destroy(); reject(new Error("Timeout")); });
    });

    const json = JSON.parse(raw);
    const players = json?.data?.player || [];

    // Store only the fields the frontend needs — keeps the doc small
    const slim = players.map(p => ({
      id:           p.id           || "",
      full_name:    p.full_name    || "",
      display_name: p.display_name || "",
      pos:          p.pos          || "",
      topar:        p.topar        ?? null,
      today:        p.today        ?? null,
      thru:         p.thru         || "",
      status:       p.status       || "",
      teetime:      p.teetime      || "",
      total:        p.total        ?? null,
    }));

    await db.collection("scores").doc("live").set({
      players: slim,
      updatedAt: Date.now(),
    });

    console.log(`Wrote ${slim.length} players to Firestore`);
    return null;
  });

// Optional: HTTP endpoint so you can trigger a manual refresh
exports.refreshScores = functions.region("us-east4").https.onRequest(async (req, res) => {
  res.set("Access-Control-Allow-Origin", "*");
  try {
    const url = "https://www.masters.com/en_US/scores/feeds/2026/scores.json";
    const raw = await new Promise((resolve, reject) => {
      const r = https.get(url, {headers:{"User-Agent":"Mozilla/5.0","Accept":"application/json"}}, resp => {
        let d = "";
        resp.on("data", c => d += c);
        resp.on("end", () => resolve(d));
      });
      r.on("error", reject);
    });
    const json = JSON.parse(raw);
    const players = (json?.data?.player || []).map(p => ({
      id:           p.id           || "",
      full_name:    p.full_name    || "",
      display_name: p.display_name || "",
      pos:          p.pos          || "",
      topar:        p.topar        ?? null,
      today:        p.today        ?? null,
      thru:         p.thru         || "",
      status:       p.status       || "",
      teetime:      p.teetime      || "",
      total:        p.total        ?? null,
    }));
    await db.collection("scores").doc("live").set({
      players,
      updatedAt: Date.now(),
    });
    res.json({ ok: true, count: players.length });
  } catch(e) {
    res.status(500).json({ error: e.message });
  }
});
