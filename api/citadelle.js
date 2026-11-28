// Fonction serveur Vercel — récupère les chapitres de La Citadelle du Musulman
// (texte arabe + traduction FR + audio mp3) depuis daralathar.fr, côté serveur.
// © 2026 Wassim Seddiki. Source du contenu : Dar Al Athar.

const cheerio = require("cheerio");
const BASE = "https://www.daralathar.fr";
const INDEX = BASE + "/la-citadelle-du-musulman/";

// 28/11 (audit) : le texte vient d'un site tiers et l'app l'insère avec innerHTML.
// On échappe tout ici (protège aussi les anciennes versions de l'app déjà installées)
// et on n'accepte que des mp3 hébergés par daralathar.fr.
const esc = (v) => String(v == null ? "" : v).replace(/[&<>"']/g, (c) =>
  ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const AUDIO_OK = /^https:\/\/(www\.)?daralathar\.fr\/[\w\/.\-%]+\.mp3$/i;
const audioSur = (u) => (AUDIO_OK.test(String(u || "")) ? String(u) : "");

async function getHtml(url) {
  const r = await fetch(url, {
    headers: { "User-Agent": "Mozilla/5.0 (compatible; DeenCompagnon/1.0)" }
  });
  if (!r.ok) throw new Error("HTTP " + r.status);
  return r.text();
}

module.exports = async function handler(req, res) {
  res.setHeader("Access-Control-Allow-Origin", "*");
  try {
    const p = req.query && req.query.p;

    if (p) {
      // --- un chapitre (parse en ordre du document, regroupé par audio) ---
      const safe = String(p).replace(/[^\w-]/g, "");
      const html = await getHtml(`${BASE}/hisnul_muslim/${safe}/`);
      const $ = cheerio.load(html);
      const title = $("h1").first().text().trim();
      let content = $(".post-excerpt").first();
      if (!content.length) content = $(".post-content").first();
      if (!content.length) content = $("body");

      const isArabic = (t) => {
        const ar = (t.match(/[؀-ۿ]/g) || []).length;
        const lat = (t.match(/[A-Za-zÀ-ÿ]/g) || []).length;
        return ar > 0 && ar >= lat; // majoritairement arabe (ignore le ﷺ dans une phrase FR)
      };
      // référence de hadith (à exclure du FR) : contient (123) + nom de recueil, et court
      const isRef = (t) =>
        /\(\d+\)/.test(t) && t.length < 120 &&
        /(boukh|bukh|muslim|mouslim|d[aâ]w[ouû]d|daoud|tirmidh|ibn\s*m[aâ]ja|ahmad|nas[aâ]|m[aâ]lik|h[aâ]kim|d[aâ]rim|bayhaq|tabar|sahih|hadith|recueil|rapport|authent|n[°o]\s*\d)/i.test(t);

      const items = [];
      let cur = { ar: "", fr: "", audio: "" };
      let started = false;
      let titleSkipped = false;
      content.find("h2,h3,h4,h5,h6,p,li,audio").each((i, el) => {
        const tag = el.tagName.toLowerCase();
        if (tag === "audio") {
          const s = ($(el).attr("src") || $(el).find("source").attr("src") || "").split("?")[0];
          if (!cur.ar && !cur.fr && items.length) {
            // audio orphelin -> rattacher à l'invocation précédente
            if (!items[items.length - 1].audio) items[items.length - 1].audio = s;
          } else {
            cur.audio = s;
            items.push(cur);
          }
          cur = { ar: "", fr: "", audio: "" };
          started = false;
          return;
        }
        const t = $(el).text().trim().replace(/\s+/g, " ");
        if (!t) return;
        if (isArabic(t)) {
          // ignorer UNIQUEMENT la 1re ligne arabe = titre du chapitre
          if (!titleSkipped && !items.length && !cur.fr && /^h[2-6]$/.test(tag)) { titleSkipped = true; return; }
          cur.ar = cur.ar ? cur.ar + " " + t : t;
          started = true;
        } else {
          if (isRef(t)) return;
          const clean = t.replace(/^\d+\s*[.)\-–]?\s*/, "");
          if (/[a-zà-ÿ]/i.test(clean) && clean.length > 1) {
            cur.fr = cur.fr ? cur.fr + " " + clean : clean;
            started = true;
          }
        }
      });
      if (started && (cur.ar || cur.fr)) items.push(cur);

      res.setHeader("Cache-Control", "s-maxage=86400, stale-while-revalidate=604800");
      const propres = items.map((it) => ({ ar: esc(it.ar), fr: esc(it.fr), audio: audioSur(it.audio) }));
      return res.status(200).json({ title: esc(title), items: propres });
    }

    // --- liste des chapitres ---
    const html = await getHtml(INDEX);
    const $ = cheerio.load(html);
    const seen = new Set();
    const chapters = [];
    $("a").each((i, el) => {
      const href = $(el).attr("href") || "";
      const t = $(el).text().trim();
      const m = href.match(/\/hisnul_muslim\/(p[\w-]+)\/?$/);
      if (m && /chapitre/i.test(t) && !seen.has(m[1])) {
        seen.add(m[1]);
        chapters.push({ id: m[1], title: esc(t) });
      }
    });

    res.setHeader("Cache-Control", "s-maxage=86400, stale-while-revalidate=604800");
    return res.status(200).json({ chapters });
  } catch (e) {
    console.error("citadelle :", e && e.message);
    res.setHeader("Cache-Control", "s-maxage=300");
    res.status(502).json({ error: "Citadelle indisponible pour le moment" });
  }
};
