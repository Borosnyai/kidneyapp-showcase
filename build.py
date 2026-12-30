#!/usr/bin/env python3
"""Generates the static, bilingual KidneyApp showcase. All data is fictional."""
import os, html
ROOT = os.path.dirname(os.path.abspath(__file__))
CSS = ('<link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/css/bootstrap.min.css" rel="stylesheet" '
       'integrity="sha384-sRIl4kxILFvY47J16cr9ZwB07vP4J8+LH7qKQnuqkuIAvNWLzeN8tE5YBujZqJLB" crossorigin="anonymous">')

# --- fictional food table, values per 100 g (illustrative, rounded; NOT the real BLS data) ---
F = {  # key: (en, de, K, P, Na, protein)
 "bread":  ("Wheat bread", "Weizenbrot", 130, 90, 480, 8.0),
 "cheese": ("Cream cheese", "Frischkäse", 90, 90, 300, 6.0),
 "apple":  ("Apple", "Apfel", 120, 11, 2, 0.3),
 "chicken":("Chicken breast, cooked", "Hähnchenbrust, gegart", 330, 220, 60, 23.0),
 "rice":   ("Rice, cooked", "Reis, gekocht", 35, 40, 1, 2.5),
 "carrot": ("Carrot, cooked", "Karotte, gekocht", 290, 35, 60, 0.9),
 "egg":    ("Egg, boiled", "Ei, gekocht", 130, 200, 140, 12.5),
 "cucumber":("Cucumber", "Gurke", 140, 20, 3, 0.6),
 "potato": ("Potato, boiled", "Kartoffel, gekocht", 410, 50, 4, 2.0),
 "pasta":  ("Pasta, cooked", "Nudeln, gekocht", 60, 70, 5, 5.0),
}
MEALS = [("b","bread",80),("b","cheese",30),("b","apple",150),
         ("l","chicken",120),("l","rice",150),("l","carrot",100),
         ("d","egg",120),("d","bread",60),("d","cucumber",80)]
# nutrient: (label en, label de, unit, min, max)
N = [("Potassium","Kalium","mg",None,2500),("Phosphorus","Phosphor","mg",None,1000),
     ("Sodium","Natrium","mg",None,2300),("Protein","Eiweiß","g",50,70)]
IDX = {0:2, 1:3, 2:4, 3:5}
totals = [sum(F[k][IDX[i]]*g/100 for _,k,g in MEALS) for i in range(4)]
def status(t, mn, mx):
    if mx is not None and t > mx: return "over"
    if mn is not None and t < mn: return "under"
    return "ok"

T = {
 "en": dict(lang="en", other="de", home="Home", first="First steps", foods="Foods", day="My day", rec="My recipes",
   meas="Measurements", acct="Account", about="About this project", search="Search foods", btn="Search",
   banner="Portfolio showcase: static sample pages with <strong>fictional data</strong>. No real patient data, no login, nothing is stored.",
   h_lead="A quiet place to keep track of what you eat when your kidneys need some care.",
   lead="KidneyApp adds up potassium, phosphorus, sodium and protein of your food and compares the totals with the daily limits <strong>you got from your doctor or dietitian</strong>.",
   disclaimer="KidneyApp does not tell you what you may eat and it is not medical advice. The food values are estimates. Please follow the instructions of your doctor or dietitian.",
   explore="Explore the sample pages", p_day="My day", p_day_d="Daily totals compared with personal limits, fluid log, measurements.",
   p_foods="Foods", p_foods_d="Search a food table and see what fits into today's limits.",
   p_rep="Doctor summary", p_rep_d="A printable overview of several days for the next appointment.",
   p_meas="Measurements", p_meas_d="Blood pressure, weight and blood glucose with personal ranges.",
   badge={"over":"Above your maximum","under":"Below your minimum","ok":"Within your limits"},
   left="left", over_by="over by", to_min="to the minimum",
   nutrient="Nutrient", total="Total", mn="Your minimum", mx="Your maximum", leftt="Left today", st="Status",
   day_h="Total of the day compared with your limits", fluid="Fluid", of="of", add_drink="Add drink", quick="Quick add:",
   meals_h="What was eaten", breakfast="Breakfast", lunch="Lunch", dinner="Dinner", food="Food", amount="Amount",
   sample_date="Sample day: 2026-01-14 (fictional)", day_note="The limits are the ones the user enters on the account page. A day that is not over yet can still reach its minimum. This is not medical advice.",
   fluid_log="1 cup of tea · 150 ml, 1 glass of water · 250 ml, coffee · 200 ml, soup · 300 ml, water · 200 ml",
   f_h="Foods", f_sub="Nutritional values per 100 g of food (illustrative sample values, not the real database).",
   f_q="Search foods, e.g. apple", f_res="result(s) for the sample search", pot="Potassium (mg)", pho="Phosphorus (mg)", sod="Sodium (mg)", pro="Protein (g)",
   fits="fits up to {g} g today", fit_hint_h="In the real app a logged-in user also sees how many grams of each food still fit into the day's limits.",
   r_h="Summary for my doctor", r_patient="Sample Patient (fictional), born 1960-01-01", r_period="Period: 2026-01-08 to 2026-01-14 (7 days)",
   r_day="Day", r_limit="Your limit", r_bp="Blood pressure (mmHg)", r_w="Weight (kg)", r_avg="Average of the days with entries", r_over="Days above the maximum",
   r_leg="▲ above the maximum entered · ▼ below the minimum entered. “no entries” means nothing was logged (not zero).",
   r_note="These numbers are <strong>estimates</strong> calculated from a food table and what the patient entered. They are not a laboratory result and not a medical evaluation. The limits are entered by the patient; KidneyApp does not calculate them.",
   print="Print or save as PDF", max="max",
   m_h="Measurements", m_bp="Blood pressure", m_w="Weight", m_g="Blood glucose", m_time="Time", m_pulse="pulse", m_date="Date",
   m_range="Personal range entered by the user: 100–140 / 60–90 mmHg", m_above="above range", m_note="Sample readings. The real app shows the last 14 days and warns about weight gain within a few days.",
   a_h="About this project", a_intro="KidneyApp is a web application I built to help people with chronic kidney disease keep track of nutrients and measurements. This site shows what it looks like; the source code of the real application is private.",
   a_feat="Features", a_feats=["Food diary with daily totals for potassium, phosphorus, sodium, protein","Personal minimum and maximum limits per nutrient (entered by the user, never calculated by the app)","Fluid log with a daily limit","Search in a food table of about 7,000 foods (BLS 4.0)","“Fits up to X g today” hints per food","Own recipes whose nutrient values are summed up","Blood pressure, weight and blood glucose with ranges and weight-gain warning","Printable summary for the doctor (7, 14 or 30 days)","Registration and login, account page, privacy page and account deletion","Admin area for the operator","Phone-first layout (cards on phones, tables on larger screens)"],
   a_tech="Technology", a_techs=["Python 3 and Flask, SQLAlchemy","MariaDB database","Jinja2 templates, Bootstrap 5, a little JavaScript","Apache with mod_wsgi on a small cloud virtual machine, HTTPS with Let’s Encrypt","Planned: Android app (Flutter, WebView)"],
   a_sec="Security and privacy", a_secs=["Passwords are stored hashed, never in plain text","CSRF protection on every form","Parameterized SQL queries","Private and form pages are hidden from search engines","Secrets are kept outside the repository","Data minimisation: no tracking, no advertising"],
   a_road="Status", a_roads="The core features are working and in test use. Current work: security review, source attribution in the footer, Android app.",
   a_src="Data source", a_srcs="The food values come from the German Bundeslebensmittelschlüssel (BLS 4.0), licence CC BY 4.0. This showcase uses only invented sample values.",
   a_who="About me", a_whos="I am Viktor Borosnyai, an IT student (network technology and distributed systems) in Graz, Austria. I built KidneyApp myself, supported by AI coding tools, and I understand and can explain every part of it.",
   a_med="This is a portfolio project. It is not a medical device and gives no medical advice."),
 "de": dict(lang="de", other="en", home="Start", first="Erste Schritte", foods="Lebensmittel", day="Mein Tag", rec="Meine Rezepte",
   meas="Messwerte", acct="Konto", about="Über das Projekt", search="Lebensmittel suchen", btn="Suchen",
   banner="Portfolio-Showcase: statische Beispielseiten mit <strong>erfundenen Daten</strong>. Keine echten Patientendaten, kein Login, nichts wird gespeichert.",
   h_lead="Ein ruhiger Ort, um im Blick zu behalten, was man isst, wenn die Nieren Schonung brauchen.",
   lead="KidneyApp addiert Kalium, Phosphor, Natrium und Eiweiß der Lebensmittel und vergleicht die Summen mit den Tageslimits, <strong>die Sie von Ihrer Ärztin, Ihrem Arzt oder Ihrer Diätassistenz erhalten haben</strong>.",
   disclaimer="KidneyApp sagt nicht, was Sie essen dürfen, und ist keine medizinische Beratung. Die Nährwerte sind Schätzungen. Bitte befolgen Sie die Anweisungen Ihres Behandlungsteams.",
   explore="Beispielseiten ansehen", p_day="Mein Tag", p_day_d="Tagessummen im Vergleich zu persönlichen Limits, Trinkprotokoll, Messwerte.",
   p_foods="Lebensmittel", p_foods_d="Eine Nährwerttabelle durchsuchen und sehen, was noch ins Tageslimit passt.",
   p_rep="Arztübersicht", p_rep_d="Eine druckbare Übersicht über mehrere Tage für den nächsten Termin.",
   p_meas="Messwerte", p_meas_d="Blutdruck, Gewicht und Blutzucker mit persönlichen Bereichen.",
   badge={"over":"Über Ihrem Maximum","under":"Unter Ihrem Minimum","ok":"Innerhalb Ihrer Limits"},
   left="übrig", over_by="drüber um", to_min="bis zum Minimum",
   nutrient="Nährstoff", total="Summe", mn="Ihr Minimum", mx="Ihr Maximum", leftt="Heute übrig", st="Status",
   day_h="Tagessumme im Vergleich zu Ihren Limits", fluid="Flüssigkeit", of="von", add_drink="Getränk hinzufügen", quick="Schnell hinzufügen:",
   meals_h="Was gegessen wurde", breakfast="Frühstück", lunch="Mittagessen", dinner="Abendessen", food="Lebensmittel", amount="Menge",
   sample_date="Beispieltag: 14.01.2026 (erfunden)", day_note="Die Limits trägt die Nutzerin bzw. der Nutzer selbst auf der Kontoseite ein. Ein Tag, der noch nicht vorbei ist, kann sein Minimum noch erreichen. Das ist keine medizinische Beratung.",
   fluid_log="1 Tasse Tee · 150 ml, 1 Glas Wasser · 250 ml, Kaffee · 200 ml, Suppe · 300 ml, Wasser · 200 ml",
   f_h="Lebensmittel", f_sub="Nährwerte pro 100 g Lebensmittel (erfundene Beispielwerte, nicht die echte Datenbank).",
   f_q="Lebensmittel suchen, z. B. Apfel", f_res="Ergebnis(se) der Beispielsuche", pot="Kalium (mg)", pho="Phosphor (mg)", sod="Natrium (mg)", pro="Eiweiß (g)",
   fits="passt bis {g} g heute", fit_hint_h="In der echten App sieht ein angemeldeter Nutzer zusätzlich, wie viele Gramm jedes Lebensmittels noch ins Tageslimit passen.",
   r_h="Zusammenfassung für meine Ärztin / meinen Arzt", r_patient="Muster Patient (erfunden), geboren 01.01.1960", r_period="Zeitraum: 08.01.2026 bis 14.01.2026 (7 Tage)",
   r_day="Tag", r_limit="Ihr Limit", r_bp="Blutdruck (mmHg)", r_w="Gewicht (kg)", r_avg="Durchschnitt der Tage mit Einträgen", r_over="Tage über dem Maximum",
   r_leg="▲ über dem eingetragenen Maximum · ▼ unter dem eingetragenen Minimum. „keine Einträge“ heißt: nichts erfasst (nicht null).",
   r_note="Diese Zahlen sind <strong>Schätzungen</strong>, berechnet aus einer Lebensmitteltabelle und den Eingaben der Patientin bzw. des Patienten. Sie sind kein Laborwert und keine medizinische Beurteilung. Die Limits trägt der Patient selbst ein; KidneyApp berechnet sie nicht.",
   print="Drucken oder als PDF speichern", max="max",
   m_h="Messwerte", m_bp="Blutdruck", m_w="Gewicht", m_g="Blutzucker", m_time="Uhrzeit", m_pulse="Puls", m_date="Datum",
   m_range="Persönlicher Bereich laut Eingabe: 100–140 / 60–90 mmHg", m_above="über dem Bereich", m_note="Beispielwerte. Die echte App zeigt die letzten 14 Tage und warnt bei Gewichtszunahme innerhalb weniger Tage.",
   a_h="Über das Projekt", a_intro="KidneyApp ist eine Webanwendung, die ich entwickelt habe, damit Menschen mit chronischer Nierenerkrankung Nährstoffe und Messwerte im Blick behalten. Diese Seite zeigt, wie sie aussieht; der Quellcode der echten Anwendung ist privat.",
   a_feat="Funktionen", a_feats=["Ernährungstagebuch mit Tagessummen für Kalium, Phosphor, Natrium, Eiweiß","Persönliche Minimal- und Maximalwerte je Nährstoff (vom Nutzer eingetragen, nie von der App berechnet)","Trinkprotokoll mit Tageslimit","Suche in einer Lebensmitteltabelle mit rund 7.000 Einträgen (BLS 4.0)","Hinweis „passt bis X g heute“ pro Lebensmittel","Eigene Rezepte, deren Nährwerte aufsummiert werden","Blutdruck, Gewicht und Blutzucker mit Bereichen und Warnung bei Gewichtszunahme","Druckbare Zusammenfassung für den Arzt (7, 14 oder 30 Tage)","Registrierung und Login, Kontoseite, Datenschutzseite und Konto löschen","Admin-Bereich für den Betreiber","Smartphone-first-Layout (Karten am Handy, Tabellen auf größeren Bildschirmen)"],
   a_tech="Technologie", a_techs=["Python 3 und Flask, SQLAlchemy","MariaDB-Datenbank","Jinja2-Templates, Bootstrap 5, etwas JavaScript","Apache mit mod_wsgi auf einer kleinen virtuellen Cloud-Maschine, HTTPS mit Let’s Encrypt","Geplant: Android-App (Flutter, WebView)"],
   a_sec="Sicherheit und Datenschutz", a_secs=["Passwörter werden nur gehasht gespeichert","CSRF-Schutz bei jedem Formular","Parametrisierte SQL-Abfragen","Private Seiten und Formulare sind für Suchmaschinen gesperrt","Geheimnisse liegen außerhalb des Repositories","Datensparsamkeit: kein Tracking, keine Werbung"],
   a_road="Stand", a_roads="Die Kernfunktionen laufen und werden getestet. In Arbeit: Sicherheitsüberprüfung, Quellenangabe in der Fußzeile, Android-App.",
   a_src="Datenquelle", a_srcs="Die Nährwerte stammen aus dem Bundeslebensmittelschlüssel (BLS 4.0), Lizenz CC BY 4.0. Dieser Showcase verwendet ausschließlich erfundene Beispielwerte.",
   a_who="Über mich", a_whos="Ich bin Viktor Borosnyai, IT-Student (Netzwerktechnik und verteilte Systeme) in Graz. KidneyApp habe ich selbst entwickelt, unterstützt durch KI-Programmierwerkzeuge, und ich verstehe jeden Teil davon und kann ihn erklären.",
   a_med="Dies ist ein Portfolio-Projekt. Es ist kein Medizinprodukt und gibt keine medizinische Beratung."),
}

def nav(t, page):
    items = [("index.html",t["home"]),("day.html",t["day"]),("foods.html",t["foods"]),("report.html",t["r_h"] if False else {"en":"Doctor summary","de":"Arztübersicht"}[t["lang"]]),("measurements.html",t["meas"]),("about.html",t["about"])]
    li = "".join(f'<li class="nav-item"><a class="nav-link{" active" if h==page else ""}" href="{h}">{html.escape(l)}</a></li>' for h,l in items)
    return f'''<header class="d-print-none"><nav class="navbar navbar-expand-lg bg-body-tertiary"><div class="container-fluid">
<a class="navbar-brand" href="index.html">KidneyApp</a>
<button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#nv"><span class="navbar-toggler-icon"></span></button>
<div class="collapse navbar-collapse" id="nv"><ul class="navbar-nav me-auto mb-2 mb-lg-0">{li}</ul>
<a class="btn btn-outline-secondary btn-sm" href="../{t["other"]}/{page}">{t["other"].upper()}</a></div></div></nav></header>
<div class="alert alert-info rounded-0 mb-0 py-2 small d-print-none text-center">{t["banner"]}</div>'''

def page(t, name, title, body):
    foot = {"en":"Food values: sample data. Real app: BLS 4.0, CC BY 4.0 (Max Rubner-Institut). Portfolio project, not medical advice.",
            "de":"Nährwerte: Beispieldaten. Echte App: BLS 4.0, CC BY 4.0 (Max Rubner-Institut). Portfolio-Projekt, keine medizinische Beratung."}[t["lang"]]
    return f'''<!doctype html><html lang="{t["lang"]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | KidneyApp showcase</title><meta name="description" content="Portfolio showcase of KidneyApp, a nutrition and measurement diary for people with kidney disease. Sample pages, fictional data.">
{CSS}</head><body>{nav(t,name)}{body}
<footer class="container my-5 text-muted small d-print-none">{foot}</footer>
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/js/bootstrap.bundle.min.js"></script>
</body></html>'''

def badge(t, s): 
    cls = {"over":"bg-danger","under":"bg-warning text-dark","ok":"bg-success"}[s]
    return f'<span class="badge {cls}">{t["badge"][s]}</span>'
def fmt(x, unit): return f"{x:.1f}" if unit=="g" else f"{x:.0f}"
def left_text(t, tot, mn, mx, unit):
    if mx is not None:
        l = mx - tot
        return f'<span class="text-danger">{t["over_by"]} {-l:.1f} {unit}</span>' if l<0 else f'{l:.1f} {unit} {t["left"]}'
    if mn is not None and tot < mn: return f'{mn-tot:.1f} {unit} {t["to_min"]}'
    return "&ndash;"
def L(t, e, d): return d if t["lang"]=="de" else e
def rows_summary(t):
    out=[]
    for i,(le,ld,u,mn,mx) in enumerate(N):
        s = status(totals[i],mn,mx)
        out.append((L(t,le,ld),totals[i],u,mn,mx,s))
    return out

def build_index(t):
    cards = "".join(f'<div class="col"><div class="card h-100"><div class="card-body"><h2 class="h5"><a href="{h}">{n}</a></h2><p class="small mb-0">{d}</p></div></div></div>'
        for h,n,d in [("day.html",t["p_day"],t["p_day_d"]),("foods.html",t["p_foods"],t["p_foods_d"]),("report.html",t["p_rep"],t["p_rep_d"]),("measurements.html",t["p_meas"],t["p_meas_d"])])
    return f'''<div class="container mt-4" style="max-width:820px"><h1>KidneyApp</h1><p class="lead">{t["h_lead"]} {t["lead"]}</p>
<p class="text-muted small">{t["disclaimer"]}</p><h2 class="h4 mt-4">{t["explore"]}</h2>
<div class="row row-cols-1 row-cols-sm-2 g-3 mb-4">{cards}</div><p><a href="about.html">{t["about"]} &raquo;</a></p></div>'''

def build_day(t):
    rs = rows_summary(t)
    cards = "".join(f'<div class="col"><div class="card h-100"><div class="card-body p-3"><div class="fw-semibold">{n}</div><div class="fs-5">{fmt(tot,u)} {u}</div><div class="small">{left_text(t,tot,mn,mx,u)}</div><div class="mt-1">{badge(t,s)}</div></div></div></div>' for n,tot,u,mn,mx,s in rs)
    trs = "".join(f'<tr><td>{n}</td><td>{fmt(tot,u)} {u}</td><td>{"&ndash;" if mn is None else f"{mn:g} {u}"}</td><td>{"&ndash;" if mx is None else f"{mx:g} {u}"}</td><td>{left_text(t,tot,mn,mx,u)}</td><td>{badge(t,s)}</td></tr>' for n,tot,u,mn,mx,s in rs)
    meal = {"b":t["breakfast"],"l":t["lunch"],"d":t["dinner"]}
    ml = "".join(f'<tr><td>{meal[m]}</td><td>{L(t,F[k][0],F[k][1])}</td><td>{g} g</td></tr>' for m,k,g in MEALS)
    return f'''<div class="container mt-4"><h1>{t["day"]}</h1><p class="text-muted">{t["sample_date"]}</p>
<h2 class="h4">{t["day_h"]}</h2><div class="row row-cols-1 row-cols-sm-2 row-cols-lg-4 g-2 mb-3">{cards}</div>
<table class="table align-middle d-none d-md-table"><thead><tr><th>{t["nutrient"]}</th><th>{t["total"]}</th><th>{t["mn"]}</th><th>{t["mx"]}</th><th>{t["leftt"]}</th><th>{t["st"]}</th></tr></thead><tbody>{trs}</tbody></table>
<p class="text-muted small">{t["day_note"]}</p>
<h2 class="h4 mt-4">{t["fluid"]}</h2><div class="card mb-2" style="max-width:24rem"><div class="card-body p-3"><span class="fs-5">1100 ml</span> <span class="text-muted">{t["of"]} 1500 ml</span><div class="small">400 ml {t["left"]}</div><div class="mt-1">{badge(t,"ok")}</div></div></div>
<p class="small text-muted">{t["fluid_log"]}</p>
<div class="mb-3 small"><button class="btn btn-sm btn-primary" disabled>{t["add_drink"]}</button> <span class="text-muted ms-2">{t["quick"]}</span> {"".join(f'<button class="btn btn-sm btn-outline-secondary" disabled>{a} ml</button> ' for a in (100,150,200,250))}</div>
<h2 class="h4 mt-4">{t["meals_h"]}</h2><table class="table table-sm"><thead><tr><th></th><th>{t["food"]}</th><th>{t["amount"]}</th></tr></thead><tbody>{ml}</tbody></table></div>'''

def build_foods(t):
    q = L(t,"apple","Apfel")
    trs = "".join(f'<tr><td>{L(t,F[k][0],F[k][1])}</td><td>{F[k][2]}</td><td>{F[k][3]}</td><td>{F[k][4]}</td><td>{F[k][5]}</td></tr>' for k in F)
    return f'''<div class="container mt-4"><h1>{t["f_h"]}</h1><p class="text-muted">{t["f_sub"]}</p>
<form class="row g-2 mb-3" onsubmit="return false"><div class="col"><input class="form-control" type="search" placeholder="{t["f_q"]}" value="" disabled></div><div class="col-auto"><button class="btn btn-primary" disabled>{t["btn"]}</button></div></form>
<p class="text-muted">{len(F)} {t["f_res"]}</p>
<div class="table-responsive"><table class="table table-striped"><thead><tr><th>Name</th><th>{t["pot"]}</th><th>{t["pho"]}</th><th>{t["sod"]}</th><th>{t["pro"]}</th></tr></thead><tbody>{trs}</tbody></table></div>
<div class="alert alert-secondary small">{t["fit_hint_h"]} <em>({t["fits"].format(g=250)})</em></div></div>'''

REP = [  # day, K, P, Na, prot, bp, weight
 ("2026-01-08",2310,880,2050,58.2,"128/78",71.4),("2026-01-09",2640,940,2480,63.0,"134/82",71.6),
 ("2026-01-10",2190,810,1900,49.1,"126/76",71.3),("2026-01-11",2420,1050,2210,66.5,"141/88",71.9),
 ("2026-01-12",None,None,None,None,None,None),("2026-01-13",2380,900,2120,60.4,"130/80",71.7),
 ("2026-01-14",round(totals[0]),round(totals[1]),round(totals[2]),round(totals[3],1),"129/79",71.5)]
def build_report(t):
    lim=[(2500,"mx"),(1000,"mx"),(2300,"mx"),(None,"r")]
    def cell(v,i):
        if v is None: return '<span class="text-muted">'+L(t,"no entries","keine Einträge")+'</span>'
        txt = f"{v:.1f}" if i==3 else f"{v:.0f}"
        if i<3 and v>lim[i][0]: txt += ' <strong class="text-danger">&#9650;</strong>'
        if i==3 and v<50: txt += ' <strong class="text-warning-emphasis">&#9660;</strong>'
        if i==3 and v>70: txt += ' <strong class="text-danger">&#9650;</strong>'
        return txt
    body=""
    for r in REP:
        none = '<span class="text-muted">'+L(t,"no entries","keine Einträge")+'</span>'
        bp = r[5] or none
        if r[5] and int(r[5].split("/")[0])>140: bp += ' <strong class="text-danger">&#9650;</strong>'
        body += f'<tr><td class="text-nowrap">{r[0]}</td>'+"".join(f'<td class="text-end">{cell(r[i+1],i)}</td>' for i in range(4))+f'<td class="text-end">{bp}</td><td class="text-end">{r[6] if r[6] else none}</td></tr>'
    valid=[r for r in REP if r[1] is not None]
    avg=lambda i: sum(r[i] for r in valid)/len(valid)
    over=[sum(1 for r in valid if r[1]>2500),sum(1 for r in valid if r[2]>1000),sum(1 for r in valid if r[3]>2300),sum(1 for r in valid if r[4]>70)]
    return f'''<style>@media print{{.container{{max-width:100%!important}}body{{font-size:11px}}.table>:not(caption)>*>*{{padding:.12rem .35rem}}}}</style>
<div class="container mt-4"><h1>{t["r_h"]}</h1><p class="mb-1"><strong>{t["r_patient"]}</strong><br>{t["r_period"]}</p>
<div class="d-print-none my-3"><button class="btn btn-sm btn-success" onclick="window.print()">{t["print"]}</button></div>
<div class="table-responsive"><table class="table table-sm table-bordered align-middle"><thead class="table-light"><tr><th>{t["r_day"]}</th><th class="text-end">{L(t,"Potassium","Kalium")} (mg)</th><th class="text-end">{L(t,"Phosphorus","Phosphor")} (mg)</th><th class="text-end">{L(t,"Sodium","Natrium")} (mg)</th><th class="text-end">{L(t,"Protein","Eiweiß")} (g)</th><th class="text-end">{t["r_bp"]}</th><th class="text-end">{t["r_w"]}</th></tr>
<tr class="small text-muted"><th>{t["r_limit"]}</th><th class="text-end fw-normal">{t["max"]} 2500</th><th class="text-end fw-normal">{t["max"]} 1000</th><th class="text-end fw-normal">{t["max"]} 2300</th><th class="text-end fw-normal">50 – 70</th><th class="text-end fw-normal">100–140 / 60–90</th><th class="text-end fw-normal">&ndash;</th></tr></thead>
<tbody>{body}</tbody><tfoot class="table-light"><tr><th>{t["r_avg"]}</th><th class="text-end">{avg(1):.0f}</th><th class="text-end">{avg(2):.0f}</th><th class="text-end">{avg(3):.0f}</th><th class="text-end">{avg(4):.1f}</th><th class="text-end">131/81</th><th class="text-end">+0.1</th></tr>
<tr class="small"><td>{t["r_over"]}</td>{"".join(f'<td class="text-end">{o}</td>' for o in over)}<td class="text-end">1</td><td class="text-end">&ndash;</td></tr></tfoot></table></div>
<p class="small">{t["r_leg"]}</p><p class="small text-muted">{t["r_note"]}</p></div>'''

def build_meas(t):
    bp=[("2026-01-14","07:40","129/79",64),("2026-01-14","19:05","133/81",68),("2026-01-13","07:35","130/80",66),("2026-01-11","07:50","141/88",72)]
    bpr="".join(f'<tr><td>{d}</td><td>{ti}</td><td><strong>{v}</strong>{" <span class=\"text-danger\">&#9650;</span> <span class=\"small text-muted\">"+t["m_above"]+"</span>" if v.startswith("141") else ""}</td><td>{p}</td></tr>' for d,ti,v,p in bp)
    w="".join(f'<tr><td>{d}</td><td>{k}</td></tr>' for d,k in [("2026-01-14","71.5 kg"),("2026-01-13","71.7 kg"),("2026-01-11","71.9 kg"),("2026-01-10","71.3 kg")])
    g="".join(f'<tr><td>{d}</td><td>{ti}</td><td>{v} mg/dl</td></tr>' for d,ti,v in [("2026-01-14","07:30 ("+L(t,"before meal","vor dem Essen")+")",96),("2026-01-14","09:30 ("+L(t,"after meal","nach dem Essen")+")",128),("2026-01-13","07:25 ("+L(t,"before meal","vor dem Essen")+")",101)])
    return f'''<div class="container mt-4"><h1>{t["m_h"]}</h1><p class="text-muted">{t["m_range"]}</p>
<h2 class="h4 mt-4">{t["m_bp"]}</h2><table class="table table-sm"><thead><tr><th>{t["m_date"]}</th><th>{t["m_time"]}</th><th>mmHg</th><th>{t["m_pulse"]}</th></tr></thead><tbody>{bpr}</tbody></table>
<h2 class="h4 mt-4">{t["m_g"]}</h2><table class="table table-sm"><thead><tr><th>{t["m_date"]}</th><th>{t["m_time"]}</th><th>&nbsp;</th></tr></thead><tbody>{g}</tbody></table>
<h2 class="h4 mt-4">{t["m_w"]}</h2><table class="table table-sm"><thead><tr><th>{t["m_date"]}</th><th>kg</th></tr></thead><tbody>{w}</tbody></table>
<p class="text-muted small">{t["m_note"]}</p></div>'''

def build_about(t):
    ul=lambda xs:"<ul>"+"".join(f"<li>{x}</li>" for x in xs)+"</ul>"
    return f'''<div class="container mt-4" style="max-width:820px"><h1>{t["a_h"]}</h1><p class="lead">{t["a_intro"]}</p>
<h2 class="h4 mt-4">{t["a_feat"]}</h2>{ul(t["a_feats"])}<h2 class="h4 mt-4">{t["a_tech"]}</h2>{ul(t["a_techs"])}
<h2 class="h4 mt-4">{t["a_sec"]}</h2>{ul(t["a_secs"])}<h2 class="h4 mt-4">{t["a_road"]}</h2><p>{t["a_roads"]}</p>
<h2 class="h4 mt-4">{t["a_src"]}</h2><p>{t["a_srcs"]}</p><h2 class="h4 mt-4">{t["a_who"]}</h2><p>{t["a_whos"]}</p>
<p class="text-muted small">{t["a_med"]}</p></div>'''

def main():
    for lg,t in T.items():
        d=os.path.join(ROOT,"docs",lg); os.makedirs(d,exist_ok=True)
        for name,title,fn in [("index.html","KidneyApp",build_index),("day.html",t["day"],build_day),("foods.html",t["foods"],build_foods),
                              ("report.html",t["r_h"],build_report),("measurements.html",t["meas"],build_meas),("about.html",t["about"],build_about)]:
            open(os.path.join(d,name),"w",encoding="utf-8").write(page(t,name,title,fn(t)))
    open(os.path.join(ROOT,"docs","index.html"),"w",encoding="utf-8").write('''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>KidneyApp showcase</title>'''+CSS+'''</head><body><div class="container text-center mt-5"><h1>KidneyApp</h1><p class="lead">Portfolio showcase &middot; Portfolio-Showcase</p><p><a class="btn btn-primary btn-lg me-2" href="en/index.html">English</a><a class="btn btn-primary btn-lg" href="de/index.html">Deutsch</a></p></div></body></html>''')
main()
print("totals",[round(x,1) for x in totals])
