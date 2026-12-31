import html
import json
import os
from urllib.parse import quote

BASE = "https://reneruizdiaz.com"
WA = "595984316091"
# Contact email is read from the environment so it is not stored in this script.
# Build with:  SITE_MAIL=address python3 build_personal.py
MAIL = os.environ.get("SITE_MAIL", "").strip()
LINKS = dict(
    ig="https://instagram.com/rene.ruizdiaz",
    li="https://www.linkedin.com/in/reneruizdiaz",
    yt="https://www.youtube.com/@Inteligencia.Financierapy",
    wa="https://wa.me/%s?text=%s" % (WA, quote("Hola, le escribo desde reneruizdiaz.com")),
    avalon="https://avalon.com.py/",
    bvpasa="https://www.bolsadevalores.com.py/",
    uf="https://urbanfilms.com.py",
    gm_ig="https://instagram.com/globalmba_",
    cavapy="https://www.cavapy.com.py/",
    sepsa="https://sepsa.com.py/",
    itacua="https://www.itacua.com.py",
    ac_ig="https://instagram.com/academiadecinepy",
    ac_lt="https://linktr.ee/acpy",
    gm_web="https://beacons.ai/globalmba.py",
)

# One page per language. Spanish lives at the site root, the others in a folder.
PAGES = {
    "es": dict(path="/", out="../index.html", locale="es_PY"),
    "en": dict(path="/en/", out="../en/index.html", locale="en_US"),
    "pt": dict(path="/pt/", out="../pt/index.html", locale="pt_BR"),
}

PT = {
 "Academia de Artes y Ciencias Cinematográficas del Paraguay.": "Academia de Artes e Ciências Cinematográficas do Paraguai.",
 "Actualmente": "Atualmente",
 "Administración de fondos.": "Administração de fundos.",
 "Anteriormente": "Anteriormente",
 "Asesoro a personas y familias de alto patrimonio. Con frecuencia estoy disponible para conversaciones privadas y análisis de mercado, y participo regularmente en medios locales y regionales.": "Assessoro pessoas e famílias de alto patrimônio. Estou frequentemente disponível para conversas privadas e análises de mercado, e participo regularmente da mídia local e regional.",
 "Asesoría y medios": "Assessoria e mídia",
 "Asunción, Paraguay.": "Assunção, Paraguai.",
 "Bolsa de valores de Paraguay.": "Bolsa de valores do Paraguai.",
 "Cofundador y primer Presidente, ": "Cofundador e primeiro Presidente, ",
 "Director Ejecutivo, ": "Diretor Executivo, ",
 "Contacto y canales": "Contato e canais",
 "Depositaria de valores de Paraguay.": "Depositária de valores do Paraguai.",
 "Incluido en el ranking anual Top CEOs de 5Días en 2023, 2024, 2025 y 2026.": "Incluído no ranking anual Top CEOs do 5Días em 2023, 2024, 2025 e 2026.",
 "Fundador y Presidente, ": "Fundador e Presidente, ",
 "Licenciatura en la Universidad Americana (Paraguay) y MBA en la Fundação Getulio Vargas (Brasil). Trabajo en español, inglés y portugués. Vivo en Asunción, Paraguay.": "Graduação na Universidad Americana (Paraguai) e MBA na Fundação Getulio Vargas (Brasil). Trabalho em espanhol, inglês e português. Moro em Assunção, Paraguai.",
 "Mentor, ": "Mentor, ",
 "Mercado de capitales.": "Mercado de capitais.",
 "Más de dos décadas en banca corporativa y de patrimonios.": "Mais de duas décadas em banco corporativo e de patrimônios.",
 "Más de tres décadas en finanzas y negocios del sector privado, desde 1991. Durante más de dos décadas fui Vicepresidente de Citibank en Paraguay y Uruguay. Casi siete años desarrollando proyectos inmobiliarios: loteamientos, barrios cerrados y edificios. Hoy presido dos empresas del mercado de capitales, participo en la bolsa de valores del país, produzco y conduzco un programa de economía, fundé una productora de cine y presido la Academia de Cine del Paraguay.": "Mais de três décadas em finanças e negócios do setor privado, desde 1991. Por mais de duas décadas fui Vice-Presidente do Citibank no Paraguai e no Uruguai. Quase sete anos desenvolvendo projetos imobiliários: loteamentos, condomínios fechados e edifícios. Hoje presido duas empresas do mercado de capitais, participo da bolsa de valores do país, produzo e apresento um programa de economia, fundei uma produtora de cinema e presido a Academia de Cinema do Paraguai.",
 "Presidente, ": "Presidente, ",
 "Presidente, Academia de Cine del Paraguay": "Presidente, Academia de Cine del Paraguay",
 "Producción de cine de género paraguayo para el mundo.": "Produção de cinema de gênero paraguaio para o mundo.",
 "Productor y conductor, ": "Produtor e apresentador, ",
 "Programa de economía y finanzas, miércoles 21:00 en Ñanduti TV, y canal de YouTube.": "Programa de economia e finanças, às quartas-feiras às 21h na Ñanduti TV, e canal no YouTube.",
 "Programa de posgrado.": "Programa de pós-graduação.",
 "Una de las empresas B2B líderes de Paraguay: facturación electrónica y transmisión de documentos entre empresas.": "Uma das empresas B2B líderes do Paraguai: faturamento eletrônico e transmissão de documentos entre empresas.",
 "Vicepresidente, ": "Vice-Presidente, ",
 "Vicepresidente, Citibank, Paraguay y Uruguay": "Vice-Presidente, Citibank, Paraguai e Uruguai",
 "Prensa y programas recientes": "Imprensa e programas recentes",
 "Finanzas": "Finanças",
 "Cine": "Cinema",
 "a": "a",
 "Mercado de capitales, real estate y cine, desde Asunción": "Mercado de capitais, mercado imobiliário e cinema, desde Assunção",
 "Más de tres décadas en el mercado paraguayo. Asesoro y me asocio con inversores en mercado de capitales y real estate, con acceso directo a quienes lo mueven.": "Mais de três décadas no mercado paraguaio. Assessoro e faço parcerias com investidores em mercado de capitais e imobiliário, com acesso direto a quem o move.",
 "Invertir en Paraguay": "Investir no Paraguai",
 "Paraguay atrae cada vez más a inversores de Brasil, Argentina y otros países de la región. Desde el mercado de capitales y el sector inmobiliario, asesoro y me asocio con quienes evalúan entrar al país, con una mirada local y acceso directo al mercado.": "O Paraguai atrai cada vez mais investidores do Brasil, da Argentina e de outros países da região. A partir do mercado de capitais e do setor imobiliário, assessoro e faço parcerias com quem avalia entrar no país, com visão local e acesso direto ao mercado.",
}
MISSING = []
L = "es"


def t(es, en):
    """Return the text for the language being built."""
    if L == "es":
        return es
    if L == "en":
        return en
    pt = PT.get(es)
    if pt is None:
        MISSING.append(es)
        pt = es
    return pt


def tx(es, en, pt):
    """Explicit text per language (used for edited copy)."""
    return {"es": es, "en": en, "pt": pt}[L]


def a(href, text):
    return f'<a href="{href}" target="_blank" rel="noopener">{text}</a>'


MONTHS = {7: ("jul", "Jul", "jul"), 10: ("oct", "Oct", "out"), 11: ("nov", "Nov", "nov"), 12: ("dic", "Dec", "dez")}


def when(day, month):
    m = MONTHS[month]
    if L == "es":
        return f"{day} {m[0]} 2026"
    if L == "en":
        return f"{m[1]} {day}, 2026"
    return f"{day} {m[2]} 2026"


def entry(href, title, source, day, month):
    return f'<li>{a(href, title)} ({source}, {when(day, month)})</li>'


# Search snippets (title <= ~60 characters, description <= ~155)
META = {
    "es": dict(
        title="René Ruiz Díaz | Mercado de capitales y real estate, Paraguay",
        desc="Presidente de Avalon Casa de Bolsa S.A. y vicepresidente de la BVPASA. Asesoro y me asocio con inversores en mercado de capitales y real estate.",
    ),
    "pt": dict(
        title="René Ruiz Díaz | Mercado de capitais e imobiliário, Paraguai",
        desc="Presidente da Avalon Casa de Bolsa S.A. e vice-presidente da Bolsa do Paraguai. Assessoro e faço parcerias com investidores em capitais e imóveis.",
    ),
    "en": dict(
        title="René Ruiz Díaz | Capital Markets & Real Estate, Paraguay",
        desc="President, Avalon Casa de Bolsa S.A. Vice President, Paraguay Stock Exchange. I advise and partner with investors in capital markets and real estate.",
    ),
}


def person_jsonld():
    return {
        "@context": "https://schema.org",
        "@type": "Person",
        "name": "René Ruiz Díaz",
        "url": BASE + "/",
        "image": BASE + "/rene.jpg",
        "jobTitle": "President, Avalon Casa de Bolsa S.A.",
        "worksFor": {"@type": "Organization", "name": "Avalon Casa de Bolsa S.A.", "url": LINKS["avalon"]},
        "address": {"@type": "PostalAddress", "addressLocality": "Asunción", "addressCountry": "PY"},
        "alumniOf": [
            {"@type": "CollegeOrUniversity", "name": "Universidad Americana"},
            {"@type": "CollegeOrUniversity", "name": "Fundação Getulio Vargas"},
        ],
        "knowsLanguage": ["es", "en", "pt"],
        "knowsAbout": ["Capital markets", "Real estate", "Investing in Paraguay", "Mercado de capitales", "Mercado de capitais"],
        "sameAs": [LINKS["li"], LINKS["ig"], LINKS["yt"]],
    }


def render(lang):
    global L
    L = lang
    cfg = PAGES[lang]
    meta = {k: html.escape(v, quote=True) for k, v in META[lang].items()}

    current = [
        (t("Presidente, ", "President, ") + a(LINKS["avalon"], "Avalon Casa de Bolsa S.A. (Avalon CBSA)"), tx("", "Brokerage firm.", "Corretora de valores.")),
        (t("Presidente, ", "President, ") + a(LINKS["avalon"], "Avalon Administradora de Fondos Patrimoniales de Inversión S.A. (Avalon AFPISA)"), tx("", "Fund manager.", "Gestora de fundos.")),
        (t("Productor y conductor, ", "Producer and host, ") + a(LINKS["yt"], "Inteligencia Financiera"), t("Programa de economía y finanzas, miércoles 21:00 en Ñanduti TV, y canal de YouTube.", "Economy and finance program, Wednesdays 9 pm on Ñanduti TV, and YouTube channel.")),
        (t("Vicepresidente, ", "Vice President, ") + a(LINKS["bvpasa"], "Bolsa de Valores y Productos de Asunción S.A. (BVPASA)"), tx("", "Paraguay's stock exchange.", "Bolsa de valores do Paraguai.")),
        (t("Fundador y Presidente, ", "Founder and President, ") + a(LINKS["uf"], "Urban Films (Urban Achievers S.A.)"), t("Producción de cine de género paraguayo para el mundo.", "Paraguayan genre film production for the world.")),
        (t("Presidente, Academia de Cine del Paraguay", "President, Academia de Cine del Paraguay") + " (" + a(LINKS["ac_ig"], "Instagram") + ", " + a(LINKS["ac_lt"], "Linktree") + ")", ""),
        (t("Mentor, ", "Mentor, ") + a(LINKS["gm_web"], "Global MBA") + " (" + a(LINKS["gm_ig"], "Instagram") + "), Universidad Americana (Paraguay)", ""),
    ]

    past = [
        (t("Cofundador y primer Presidente, ", "Co-founder and first President, ") + a(LINKS["cavapy"], "Caja de Valores del Paraguay S.A. (CAVAPY)") + ", 2021 " + t("a", "to") + " 2025",
         tx("Depositaria central de valores.", "Paraguay's securities depository.", "Depositária central de valores.")),
        (t("Director Ejecutivo, ", "Executive Director, ") + a(LINKS["itacua"], "Itacua") + ", 2019 " + t("a", "to") + " 2026", ""),
        ("CEO, " + a(LINKS["sepsa"], "Sistemas Electrónicos del Paraguay S.A. (SEPSA)") + ", 2015 " + t("a", "to") + " 2019",
         tx("Líder B2B en facturación electrónica e intercambio de documentos.",
            "A leading Paraguayan B2B company in electronic invoicing and document exchange.",
            "Líder B2B no Paraguai em faturamento eletrônico e troca de documentos.")),
        (t("Vicepresidente, Citibank, Paraguay y Uruguay", "Vice President, Citibank, Paraguay and Uruguay") + ", 1991 " + t("a", "to") + " 2013",
         tx("Banca corporativa y de patrimonios.", "Corporate and wealth banking.", "Banco corporativo e de patrimônios.")),
    ]
    past_html = "\n".join(f"<li>{n}.{(' ' + d) if d else ''}</li>" for n, d in past)

    channels = [(a(LINKS["wa"], "WhatsApp"), "+595 984 316091")]
    if MAIL:
        channels.append((a("mailto:" + MAIL, "Email"), MAIL))
    channels += [
        (a(LINKS["ig"], "Instagram"), "@rene.ruizdiaz"),
        (a(LINKS["li"], "LinkedIn"), "reneruizdiaz"),
        (a(LINKS["yt"], "YouTube"), "@Inteligencia.Financierapy"),
    ]

    subtitle = tx("Mercado de capitales, real estate y cine en Paraguay",
                  "Capital markets, real estate and film in Paraguay",
                  "Mercado de capitais, imobiliário e cinema no Paraguai")
    lead = tx(
        "Más de tres décadas en finanzas y negocios del sector privado, desde 1991. Asesoro y me asocio con inversores en mercado de capitales y real estate, con acceso directo a quienes mueven el mercado paraguayo.",
        "More than three decades in private sector finance and business, since 1991. I advise and partner with investors in capital markets and real estate, with direct access to the people who move the Paraguayan market.",
        "Mais de três décadas em finanças e negócios do setor privado, desde 1991. Assessoro e faço parcerias com investidores em mercado de capitais e imobiliário, com acesso direto a quem move o mercado paraguaio.")
    invest_h = t("Invertir en Paraguay", "Investing in Paraguay")
    invest = tx(
        "Paraguay atrae cada vez más a inversores de Brasil, Argentina y otros países de la región. A quienes evalúan entrar al país les ofrezco una lectura local de las oportunidades en mercado de capitales y real estate, y las conexiones para concretarlas.",
        "Paraguay is drawing growing interest from investors in Brazil, Argentina and across the region. For those considering the country, I offer a local reading of opportunities in capital markets and real estate, and the connections to act on them.",
        "O Paraguai atrai cada vez mais investidores do Brasil, da Argentina e de outros países da região. A quem avalia entrar no país, ofereço uma leitura local das oportunidades em mercado de capitais e imobiliário, e as conexões para concretizá-las.")
    bio = tx(
        "Fui Vicepresidente de Citibank en Paraguay y Uruguay y hoy presido dos empresas del mercado de capitales. "
        "Desde hace casi siete años también desarrollo proyectos inmobiliarios: loteamientos, barrios cerrados y edificios. "
        "Fuera de las finanzas, fundé una productora de cine y estoy al frente de la Academia de Cine del Paraguay.",
        "I was a Vice President at Citibank in Paraguay and Uruguay, and today I am President of two capital markets companies. "
        "For almost seven years I have also developed real estate projects: land subdivisions, gated communities and buildings. "
        "Beyond finance, I founded a film production company and lead the Academia de Cine del Paraguay.",
        "Fui Vice-Presidente do Citibank no Paraguai e no Uruguai e hoje presido duas empresas do mercado de capitais. "
        "Há quase sete anos também desenvolvo projetos imobiliários: loteamentos, condomínios fechados e edifícios. "
        "Fora das finanças, fundei uma produtora de cinema e estou à frente da Academia de Cine del Paraguay.")
    bio2 = tx(
        "Licenciatura en la Universidad Americana (Paraguay) y MBA en la Fundação Getulio Vargas (Brasil). Trabajo en español, inglés y portugués. Vivo en Asunción.",
        "Bachelor's degree from Universidad Americana (Paraguay) and MBA from Fundação Getulio Vargas (Brazil). I work in Spanish, English and Portuguese. Based in Asunción.",
        "Graduação na Universidad Americana (Paraguai) e MBA na Fundação Getulio Vargas (Brasil). Trabalho em espanhol, inglês e português. Moro em Assunção.")
    advice = tx(
        "Mantengo conversaciones privadas y preparo análisis de mercado para personas y familias de alto patrimonio, y comento la economía con regularidad en medios locales y regionales.",
        "I hold private conversations and prepare market analysis for high net worth individuals and families, and comment regularly on the economy in local and regional media.",
        "Mantenho conversas privadas e preparo análises de mercado para pessoas e famílias de alto patrimônio, e comento a economia regularmente na mídia local e regional.")
    recog = t(
        "Incluido en el ranking anual Top CEOs de 5Días en 2023, 2024, 2025 y 2026.",
        "Included in the annual Top CEOs ranking by 5Días in 2023, 2024, 2025 and 2026.")

    quick_items = [f'<a href="{LINKS["wa"]}">WhatsApp</a>']
    if MAIL:
        quick_items.append(f'<a href="mailto:{MAIL}">Email</a>')
    quick_items += [f'<a href="{LINKS["ig"]}">Instagram</a>', f'<a href="{LINKS["li"]}">LinkedIn</a>', f'<a href="{LINKS["yt"]}">YouTube</a>']
    quick = ' &middot; '.join(quick_items)
    proj_html = "\n".join(f"<li>{n}.{(' ' + d) if d else ''}</li>" for n, d in current)
    chan_html = "\n".join(f"<li>{n}: {v}</li>" for n, v in channels)

    press_fin = [
        entry("/press/5dias-2026-12-31-apetito-por-paraguay.pdf", "René Ruiz Díaz: “El apetito por Paraguay continúa firme”", "5Días", 31, 12),
        entry("https://www.youtube.com/watch?v=pcyucf6U-WI", "Apagones en Paraguay: Félix Sosa explica la reposición del servicio y las tarifas de la ANDE", "Inteligencia Financiera", 17, 12),
        entry("https://www.youtube.com/watch?v=KnAjgmEhVNo", "Las cuentas de Asunción: impuestos, deuda municipal y obras pendientes, con Soledad Núñez", "Inteligencia Financiera", 4, 12),
        entry("https://www.youtube.com/watch?v=LNOBhmO2-Js", "¿Dónde está el riesgo de tu dinero?, con Pablo Cheng Lu y José Maciel", "Inteligencia Financiera", 20, 11),
        entry("https://infonegocios.com.py/y-ademas/rene-ruiz-diaz-si-el-proceso-local-se-ordena-y-el-contexto-internacional-acompana-las-condiciones-pueden-mejorar-durante-el-2027", "René Ruiz Díaz: “Si el proceso local se ordena y el contexto internacional acompaña, las condiciones pueden mejorar durante el 2027”", "InfoNegocios", 11, 11),
        entry("https://marketdata.com.py/laboratorio/analisis/moodys-mantiene-perspectiva-estable-pero-la-gobernanza-sigue-bajo-la-lupa-156874/", "Moody’s mantiene perspectiva estable, pero la gobernanza sigue bajo la lupa", "MarketData", 11, 11),
        entry("https://www.youtube.com/watch?v=80OgD3a1uts", "Paraguay volverá a la prosperidad | René Ruiz Díaz, presidente de Avalon Casa de Bolsa", "La Gran Cabina", 7, 11),
        entry("https://www.youtube.com/watch?v=V_ur5wRX7mI", "Inteligencia Financiera #100, con Dionisio Borda y Teresa Gaona de Bobadilla", "Ñanduti", 4, 11),
        entry("/press/5dias-2026-07-10-financiamiento-ruta-py01.pdf", "Financiamiento de Ruta PY01 inicia para el mercado de capitales paraguayo", "5Días", 10, 7),
        entry("/press/5dias-2026-07-10-mipymes-bolsa-de-valores.pdf", "MiPymes buscan abrirse camino en la Bolsa de Valores para diversificar su financiamiento", "5Días", 10, 7),
    ]
    press_film = [
        entry("https://www.dospuntos.com.py/noticia/el-cine-y-la-cultura-en-general-son-una-embajada-muy-importante-para-nuestro-pais", "“El cine y la cultura en general son una embajada muy importante para nuestro país”", "Dos Puntos", 29, 12),
        entry("https://www.lanacion.com.py/espectaculo/2026/11/01/rene-ruiz-diaz-asume-la-presidencia-de-la-academia-de-cine-del-paraguay/", "René Ruiz Díaz asume la presidencia de la Academia de Cine del Paraguay", "La Nación", 1, 11),
        entry("https://www.ultimahora.com/el-miedo-se-hace-cine-en-la-pantalla-de-paraguay", "El miedo se hace cine en la pantalla de Paraguay", "Última Hora", 25, 10),
        entry("https://infonegocios.com.py/amp/default/cine-paraguayo-musica-y-recorridos-historicos-que-hacer-este-fin-de-semana-en-asuncion", "Cine paraguayo, música y recorridos históricos: qué hacer este fin de semana en Asunción", "InfoNegocios", 23, 10),
    ]
    press_html = (
        "<h2>" + t("Prensa y programas recientes", "Recent press and programs") + "</h2>\n"
        "<h3>" + t("Finanzas", "Finance") + "</h3>\n<ul>\n" + "\n".join(press_fin) + "\n</ul>\n"
        "<h3>" + t("Cine", "Film") + "</h3>\n<ul>\n" + "\n".join(press_film) + "\n</ul>"
    )

    # Language switch: real links, so each version has its own URL
    names = {"es": "ES", "en": "EN", "pt": "PT"}
    switch = " / ".join(
        (f'<a href="{PAGES[k]["path"]}" hreflang="{k}" lang="{k}"' + (' aria-current="page"' if k == lang else "") + f'>{names[k]}</a>')
        for k in ("es", "en", "pt")
    )

    url = BASE + cfg["path"]
    alternates = "\n".join(
        f'<link rel="alternate" hreflang="{k}" href="{BASE}{PAGES[k]["path"]}">' for k in ("es", "en", "pt")
    ) + f'\n<link rel="alternate" hreflang="x-default" href="{BASE}/">'
    other_locales = "\n".join(
        f'<meta property="og:locale:alternate" content="{PAGES[k]["locale"]}">' for k in ("es", "en", "pt") if k != lang
    )
    jsonld = json.dumps(person_jsonld(), ensure_ascii=False)

    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{meta["title"]}</title>
<meta name="description" content="{meta["desc"]}">
<link rel="canonical" href="{url}">
{alternates}
<meta property="og:title" content="{meta["title"]}">
<meta property="og:description" content="{meta["desc"]}">
<meta property="og:type" content="profile">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="{cfg["locale"]}">
{other_locales}
<script type="application/ld+json">{jsonld}</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap" rel="stylesheet">
<style>
:root{{--ink:#1a1a1a;--mute:#666;--link:#1b4f9c;--serif:"Source Serif 4",Georgia,"Times New Roman",serif}}
*{{box-sizing:border-box}}
html,body{{margin:0;background:#fff;color:var(--ink);font-family:var(--serif)}}
main{{max-width:640px;margin:0 auto;padding:56px 24px 96px;font-size:19px;line-height:1.62}}
.lang{{text-align:right;font-size:15px;color:var(--mute)}}
.lang a[aria-current=page]{{color:var(--ink);text-decoration:none}}
h1{{font-weight:600;font-size:clamp(34px,7vw,44px);line-height:1.1;letter-spacing:-.01em;margin:28px 0 8px}}
.sub{{color:var(--mute);font-size:19px;margin:0 0 20px}}
h2{{font-weight:600;font-size:22px;margin:46px 0 10px}}
p{{margin:0 0 16px}}
ul{{margin:0;padding-left:22px}}
li{{margin:0 0 8px}}
a{{color:var(--link);text-decoration:underline;text-underline-offset:3px;text-decoration-thickness:1px}}
a:hover{{text-decoration-thickness:2px}}
a:focus-visible,button:focus-visible{{outline:2px solid var(--link);outline-offset:3px}}
img.portrait{{float:right;width:150px;height:auto;margin:6px 0 12px 24px;border-radius:2px}}
@media (max-width:480px){{img.portrait{{width:110px;margin-left:16px}}}}
h3{{font-weight:600;font-size:17px;color:var(--mute);margin:24px 0 8px}}
.quick{{clear:both;font-size:17px}}
.small{{color:var(--mute);font-size:15px;margin-top:56px}}
</style>
</head>
<body>
<main>
<nav class="lang" aria-label="Language">{switch}</nav>
<h1>René Ruiz Díaz</h1>
<p class="sub">{subtitle}</p>
<img class="portrait" src="/rene.jpg" alt="René Ruiz Díaz" width="150" height="{round(150*1086/724)}">
<p>{lead}</p>
<p>{bio}</p>
<p>{bio2}</p>
<p class="quick">{quick}</p>
<h2>{invest_h}</h2>
<p>{invest}</p>
<h2>{t("Actualmente", "Currently")}</h2>
<ul>
{proj_html}
</ul>
<h2>{t("Anteriormente", "Previously")}</h2>
<ul>
{past_html}
</ul>
<h2>{t("Asesoría y medios", "Advisory and media")}</h2>
<p>{advice}</p>
<p>{recog}</p>
{press_html}
<h2>{t("Contacto y canales", "Contact and channels")}</h2>
<ul>
{chan_html}
</ul>
</main>
</body>
</html>
'''


def write(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


for lang, cfg in PAGES.items():
    write(cfg["out"], render(lang))

sitemap = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
for lang, cfg in PAGES.items():
    sitemap.append("<url>")
    sitemap.append(f"<loc>{BASE}{cfg['path']}</loc>")
    for k in ("es", "en", "pt"):
        sitemap.append(f'<xhtml:link rel="alternate" hreflang="{k}" href="{BASE}{PAGES[k]["path"]}"/>')
    sitemap.append(f'<xhtml:link rel="alternate" hreflang="x-default" href="{BASE}/"/>')
    sitemap.append("</url>")
sitemap.append("</urlset>")
write("../sitemap.xml", "\n".join(sitemap) + "\n")
write("../robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")

if not MAIL:
    print("Note: SITE_MAIL not set, email line left out.")
assert not MISSING, MISSING
