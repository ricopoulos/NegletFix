#!/usr/bin/env python3
"""Build the November research snapshot and its self-contained monitor."""

import csv
import html
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT / "docs/research"
SOURCE = RESEARCH / "clinical-trials-watchlist-2026-10-05.csv"
SNAPSHOT = RESEARCH / "clinical-trials-watchlist-2026-11-28.csv"
MONITOR = RESEARCH / "research-monitor-2026-11-28.html"

with SOURCE.open(newline="", encoding="utf-8") as source:
    reader = csv.DictReader(source)
    fields = reader.fieldnames
    rows = list(reader)

updates = {
    "CTG-003": (
        "Recruiting",
        "Wake Forest randomized AV versus auditory-only study; recruiting in North Carolina since October 30 update",
        "High-priority direct comparator, not an efficacy result; fixed-gaze 45-degree protocol is not the current Quest task",
        "Watch enrollment, protocol/SAP and results; chronic arm requires stable hemianopia at least 6 months",
    ),
    "CTG-008": (
        "Active not recruiting",
        "Noninvasive stimulation study no longer recruiting after November 6 registry update",
        "Neuromodulation watch only; no home stimulation or Quest protocol change",
        "Watch posted results and linked publications",
    ),
    "CTG-011": (
        "Completed",
        "PAVE field-enhancement device study completed in November; no registry results posted",
        "Device/field-expansion comparator only; completion is not proof of efficacy",
        "Check for posted results and a peer-reviewed paper",
    ),
    "CTG-025": (
        "Active not recruiting",
        "Statistical-learning cortical-blindness study no longer enrolling by invitation after October 20 update",
        "Restoration comparator only; no new result or protocol implication",
        "Watch results and publications",
    ),
    "CTG-035": (
        "Completed",
        "Schepens prism-configuration feasibility study completed after October 6 update; no registry results posted",
        "Prism/accommodation comparator only; no visual-restoration inference",
        "Check for posted field-expansion and mobility results",
    ),
}

for row in rows:
    row["last_checked"] = "2026-11-28"
    if row["id"] in updates:
        row["status"], row["evidence_role"], row["protocol_impact"], row["next_check"] = updates[row["id"]]

rows.append({
    "id": "CTG-038",
    "nct_id": "NCT07959926",
    "priority": "Low",
    "track": "Posture and visual rehabilitation/early stroke",
    "status": "Not yet recruiting",
    "last_checked": "2026-11-28",
    "condition": "Post-stroke hemianopia and/or acquired binocular diplopia",
    "intervention": "Four weeks of individualized visual rehabilitation three times weekly plus usual care",
    "linked_pubmed": "",
    "evidence_role": "New Prague five-person, uncontrolled postural/visual-vertical pilot first posted November 25",
    "protocol_impact": "Function/posture comparator only; stroke within 12 months excludes Eric's 2021 event",
    "next_check": "Recruitment and feasibility results; no efficacy inference from a single group",
})

assert fields is not None
assert len(rows) == 38
assert len({row["id"] for row in rows}) == len(rows)
assert len({row["nct_id"] for row in rows}) == len(rows)
with SNAPSHOT.open("w", newline="", encoding="utf-8") as output:
    writer = csv.DictWriter(output, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)


def card(row):
    esc = html.escape
    state = "recruiting" if row["status"] == "Recruiting" else (
        "completed" if row["status"].startswith("Completed") else "watch"
    )
    search = esc(" ".join(row.values()).lower(), quote=True)
    return f'''<article class="trial" data-search="{search}" data-state="{state}">
      <div class="trial-top"><b>{esc(row['id'])}</b><a href="https://clinicaltrials.gov/study/{esc(row['nct_id'])}">{esc(row['nct_id'])}</a><span class="state {state}">{esc(row['status'])}</span></div>
      <h3>{esc(row['track'])}</h3><p>{esc(row['condition'])}</p><p class="intervention">{esc(row['intervention'])}</p>
      <p class="role">{esc(row['evidence_role'])}</p><p class="impact">{esc(row['protocol_impact'])}</p>
    </article>'''


cards = "\n".join(card(row) for row in rows)
page = '''<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>NegletFix | Veille recherche · 28 novembre 2026</title>
<style>
:root{--bg:#10191d;--band:#19272b;--line:#34474d;--ink:#f5f4ef;--muted:#b8c6c6;--cyan:#80d6db;--amber:#f0bd70;--green:#90d2ae}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;color:var(--ink);background:var(--bg);font:15px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;letter-spacing:0}button,input{font:inherit}a{color:var(--cyan)}:focus-visible{outline:3px solid var(--cyan);outline-offset:2px}.wrap{width:min(100% - 36px,1220px);margin:auto}
header{border-bottom:1px solid var(--line);background:#152228}header .wrap{display:flex;align-items:center;justify-content:space-between;min-height:68px;gap:16px}.brand{font-weight:800;font-size:16px}.brand span{color:var(--cyan)}nav{display:flex;gap:18px;flex-wrap:wrap}nav a{color:var(--muted);text-decoration:none;font-size:13px}nav a:hover{color:var(--ink)}
.hero{padding:38px 0 42px;border-bottom:1px solid var(--line)}.eyebrow{margin:0 0 8px;color:var(--cyan);font-size:12px;font-weight:800;text-transform:uppercase}h1{font-size:42px;line-height:1.1;margin:0;max-width:900px}h2{font-size:26px;line-height:1.2;margin:0 0 18px}h3{font-size:17px;line-height:1.3;margin:0 0 8px}.hero p{max-width:850px;color:var(--muted);font-size:17px}.verdict{border-left:4px solid var(--green);padding:12px 18px;background:#1d3131;max-width:940px;font-weight:700}.summary{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:var(--line);border:1px solid var(--line);margin-top:28px}.metric{background:#18272c;padding:15px 18px}.metric strong{display:block;font-size:29px;line-height:1}.metric span{font-size:12px;color:var(--muted)}
section.band{padding:33px 0;border-bottom:1px solid var(--line)}.band.alt{background:var(--band)}.lead-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:15px 28px}.lead{border-top:2px solid var(--line);padding:14px 0 0}.lead .tag{font-size:12px;font-weight:800;color:var(--amber);text-transform:uppercase}.lead p,.note{color:var(--muted)}.lead p{margin:7px 0}.local{border-left:3px solid var(--amber);padding-left:20px;max-width:950px}.local p{color:var(--muted)}
.filters{display:flex;gap:8px;align-items:center;flex-wrap:wrap;margin:20px 0}.filters input{min-width:260px;max-width:420px;width:100%;background:#213238;border:1px solid #5b7074;color:var(--ink);border-radius:5px;padding:9px 11px}.filters button{background:#213238;color:var(--muted);border:1px solid #52676e;border-radius:5px;padding:9px 12px;cursor:pointer}.filters button[aria-pressed=true]{background:#345259;color:var(--ink);border-color:var(--cyan)}#count{color:var(--muted);font-size:13px;margin-left:auto}.trial-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:11px}.trial{background:#1b292e;border:1px solid #3b5056;border-radius:6px;padding:15px;min-width:0}.trial[hidden]{display:none}.trial-top{display:flex;gap:9px;align-items:center;flex-wrap:wrap;margin-bottom:14px;font-size:12px}.state{margin-left:auto;color:var(--amber)}.state.completed{color:var(--green)}.state.recruiting{color:var(--cyan)}.trial p{margin:0 0 8px;color:var(--muted);font-size:13px}.trial .intervention{color:var(--ink)}.role{border-top:1px solid var(--line);padding-top:10px;margin-top:13px}.trial .impact{margin-top:10px;color:var(--green);font-size:12px}.foot{padding:30px 0 48px;color:var(--muted);font-size:13px}li{margin:7px 0}
@media(max-width:900px){.trial-grid{grid-template-columns:repeat(2,minmax(0,1fr))}.summary{grid-template-columns:repeat(2,1fr)}}@media(max-width:650px){header .wrap{display:block;padding:14px 0}nav{margin-top:7px}h1{font-size:34px}h2{font-size:23px}.lead-grid,.trial-grid{grid-template-columns:1fr}.summary{grid-template-columns:repeat(2,1fr)}.filters input{min-width:100%}#count{margin:0}}
</style></head><body>
<header><div class="wrap"><div class="brand">Neglet<span>Fix</span> / Veille</div><nav><a href="#nouveau">Nouveautés</a><a href="#paris">Paris</a><a href="#essais">38 essais</a><a href="#sources">Sources</a></nav></div></header>
<main><div class="hero"><div class="wrap"><p class="eyebrow">28 novembre 2026 · depuis le 5 octobre</p><h1>Wake Forest recrute. Le protocole Quest reste mesuré.</h1><p>Un essai audiovisuel directement pertinent a ouvert son recrutement. Deux articles éclairent la mesure et la comparaison, sans démontrer un bénéfice nouveau pour notre configuration.</p><div class="verdict">Pas de changement clinique sur annonce : reprendre d'abord les essais Quest avec cibles -5° / -8°, essais catch/probe et escalier de contraste borné.</div><div class="summary"><div class="metric"><strong>38</strong><span>essais suivis</span></div><div class="metric"><strong>1</strong><span>nouvel essai enregistré</span></div><div class="metric"><strong>5</strong><span>statuts modifiés</span></div><div class="metric"><strong>0</strong><span>résultat imposant un changement</span></div></div></div></div>
<section class="band" id="nouveau"><div class="wrap"><h2>Ce qui compte cette fois</h2><div class="lead-grid">
<div class="lead"><span class="tag">Wake Forest · recrutement ouvert</span><h3><a href="https://clinicaltrials.gov/study/NCT05894434">Audiovisuel versus auditif seul</a></h3><p>Essai randomisé prévu pour 72 personnes, avec bras chronique après au moins 6 mois. Les stimuli AV fixes à 45° et la fixation contrôlée sont <strong>un comparateur expérimental</strong>, pas un réglage à copier dans notre Quest 2 sans eye tracking. Aucun résultat publié.</p></div>
<div class="lead"><span class="tag">Mesure · ADAPT</span><h3><a href="https://pubmed.ncbi.nlm.nih.gov/43076493/">Discrimination du mouvement dans le champ réputé aveugle</a></h3><p>Validation chez 18 personnes après AVC occipital, avec fixation vérifiée par eye tracker. Une détection de lumière standard et une discrimination du mouvement ne mesurent pas la même chose. Piste pour un futur bilan spécialisé, pas preuve de restauration par VR.</p></div>
<div class="lead"><span class="tag">Fonction · SEARCH</span><h3><a href="https://pubmed.ncbi.nlm.nih.gov/42961104/">Entraînement du balayage contre simulacre</a></h3><p>L'analyse économique à 26 semaines montre un gain QALY minime et non significatif. Elle invite à garder des critères fonctionnels et un comparateur, sans conclure que le balayage améliore le champ visuel.</p></div>
<div class="lead"><span class="tag">Registre · autres mouvements</span><h3>Quatre statuts modifiés, une nouvelle étude à Prague</h3><p><a href="https://clinicaltrials.gov/study/NCT05085210">NCT05085210</a> et <a href="https://clinicaltrials.gov/study/NCT06578117">NCT06578117</a> ne recrutent plus ; <a href="https://clinicaltrials.gov/study/NCT07185971">PAVE</a> et <a href="https://clinicaltrials.gov/study/NCT04424979">prismes</a> sont terminés sans résultats déposés. Le nouveau <a href="https://clinicaltrials.gov/study/NCT07959926">pilote posture/vision</a> de cinq personnes est limité aux AVC de moins d'un an.</p></div>
</div></div></section>
<section class="band alt" id="paris"><div class="wrap"><h2>Paris et canaux de découverte</h2><div class="local"><p><strong><a href="https://clinicaltrials.gov/study/NCT04043689">HEMIANOTACS / Pitié-Salpêtrière</a></strong> reste terminé, sans résultat déposé au registre. La <a href="https://www.aphp.fr/registre-des-essais-cliniques/stimulation-transcranienne-par-courant-electrique-alternatif-tacs">fiche AP-HP</a> indique « suivi terminé ». La consultation spécialisée reste une démarche distincte de l'inclusion dans cet essai clos.</p><p>L'étude <a href="https://clinicaltrials.gov/study/NCT06636994">blindsight/IRM Rothschild</a> reste « pas encore en recrutement ». Les recherches ciblées Mayo, X, YouTube et LinkedIn n'ont pas apporté de résultat primaire directement applicable ; les posts restent des pistes à sourcer, pas des instructions de traitement.</p></div></div></section>
<section class="band" id="essais"><div class="wrap"><h2>Registre suivi</h2><p class="note">Cliché ClinicalTrials.gov du 28 novembre. Un statut d'essai ne prouve ni efficacité ni éligibilité personnelle.</p><div class="filters"><input id="search" type="search" placeholder="Rechercher NCT, modalité, statut…" aria-label="Rechercher un essai"><button type="button" data-filter="all" aria-pressed="true">Tous</button><button type="button" data-filter="recruiting" aria-pressed="false">Recrutement</button><button type="button" data-filter="completed" aria-pressed="false">Terminés</button><button type="button" data-filter="watch" aria-pressed="false">Autres</button><span id="count" aria-live="polite"></span></div><div class="trial-grid" id="trial-grid">__CARDS__</div></div></section>
<section class="band alt" id="sources"><div class="wrap"><h2>Sources et limites</h2><ul><li><a href="https://clinicaltrials.gov/data-api/api">ClinicalTrials.gov API</a> : 37 fiches reprises et recherche des enregistrements du 6 octobre au 28 novembre.</li><li><a href="https://eutils.ncbi.nlm.nih.gov/">PubMed E-utilities</a> : dates de publication et d'entrée, puis lecture des résumés primaires pertinents.</li><li><a href="https://www.aphp.fr/registre-des-essais-cliniques/stimulation-transcranienne-par-courant-electrique-alternatif-tacs">AP-HP</a> et canaux sociaux/institutionnels : contrôle ciblé, non exhaustif.</li></ul><p class="note">Détails, périmètre et niveau de preuve : <a href="research-refresh-2026-11-28.md">note de veille</a> · <a href="clinical-trials-watchlist-2026-11-28.csv">CSV du registre</a>.</p></div></section></main><footer class="foot"><div class="wrap"><p>NegletFix · veille documentaire, pas un avis médical. Aucune stimulation ou modification du protocole à domicile sans décision clinique et mesure indépendante.</p></div></footer>
<script>const cards=[...document.querySelectorAll('.trial')],search=document.getElementById('search'),count=document.getElementById('count');let filter='all';function update(){const q=search.value.trim().toLowerCase();let n=0;for(const card of cards){const show=(filter==='all'||card.dataset.state===filter)&&card.dataset.search.includes(q);card.hidden=!show;if(show)n++}count.textContent=n+' / '+cards.length+' essais';}search.addEventListener('input',update);document.querySelectorAll('[data-filter]').forEach(button=>button.addEventListener('click',()=>{filter=button.dataset.filter;document.querySelectorAll('[data-filter]').forEach(b=>b.setAttribute('aria-pressed',String(b===button)));update()}));update();</script></body></html>'''

MONITOR.write_text(page.replace("__CARDS__", cards), encoding="utf-8")
print(f"Wrote {SNAPSHOT.relative_to(ROOT)} and {MONITOR.relative_to(ROOT)} ({len(rows)} trials)")
