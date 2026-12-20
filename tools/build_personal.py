from urllib.parse import quote

WA = "595984316091"
MAIL = "rene.ruizdiaz@gmail.com"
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
 "a": "a"
}
MISSING = []


def t(es, en):
    pt = PT.get(es)
    if pt is None:
        MISSING.append(es)
        pt = es
    return f'<span class="es">{es}</span><span class="en">{en}</span><span class="pt">{pt}</span>'


def a(href, text):
    return f'<a href="{href}" target="_blank" rel="noopener">{text}</a>'


current = [
    (t("Presidente, ", "Chairman, ") + a(LINKS["avalon"], "Avalon Casa de Bolsa S.A. (Avalon CBSA)"), t("Mercado de capitales.", "Capital markets.")),
    (t("Presidente, ", "Chairman, ") + a(LINKS["avalon"], "Avalon Administradora de Fondos Patrimoniales de Inversión S.A. (Avalon AFPISA)"), t("Administración de fondos.", "Fund management.")),
    (t("Productor y conductor, ", "Producer and host, ") + a(LINKS["yt"], "Inteligencia Financiera"), t("Programa de economía y finanzas, miércoles 21:00 en Ñanduti TV, y canal de YouTube.", "Economy and finance program, Wednesdays 9 pm on Ñanduti TV, and YouTube channel.")),
    (t("Vicepresidente, ", "Vice Chairman, ") + a(LINKS["bvpasa"], "Bolsa de Valores y Productos de Asunción S.A. (BVPASA)"), t("Bolsa de valores de Paraguay.", "Paraguay's stock exchange.")),
    (t("Fundador y Presidente, ", "Founder and Chairman, ") + a(LINKS["uf"], "Urban Films (Urban Achievers S.A.)"), t("Producción de cine de género paraguayo para el mundo.", "Paraguayan genre film production for the world.")),
    (t("Presidente, Academia de Cine del Paraguay", "President, Academia de Cine del Paraguay") + " (" + a(LINKS["ac_ig"], "Instagram") + ", " + a(LINKS["ac_lt"], "Linktree") + ")", t("Academia de Artes y Ciencias Cinematográficas del Paraguay.", "Paraguayan Academy of Cinematographic Arts and Sciences.")),
    (t("Mentor, ", "Mentor, ") + a(LINKS["gm_web"], "Global MBA") + " (" + a(LINKS["gm_ig"], "Instagram") + "), Universidad Americana (Paraguay)", t("Programa de posgrado.", "Graduate program.")),
]

past = [
    (t("Cofundador y primer Presidente, ", "Co-founder and first Chairman, ") + a(LINKS["cavapy"], "Caja de Valores del Paraguay S.A. (CAVAPY)") + ", 2021 " + t("a", "to") + " 2025",
     t("Depositaria de valores de Paraguay.", "Paraguay's securities depository.")),
    (t("Director Ejecutivo, ", "Executive Director, ") + a(LINKS["itacua"], "Itacua") + ", 2019 " + t("a", "to") + " 2026", ""),
    ("CEO, " + a(LINKS["sepsa"], "Sistemas Electrónicos del Paraguay S.A. (SEPSA)") + ", 2015 " + t("a", "to") + " 2019",
     t("Una de las empresas B2B líderes de Paraguay: facturación electrónica y transmisión de documentos entre empresas.",
       "One of Paraguay's leading B2B companies: electronic invoicing and document exchange between companies.")),
    (t("Vicepresidente, Citibank, Paraguay y Uruguay", "Vice President, Citibank, Paraguay and Uruguay") + ", 1991 " + t("a", "to") + " 2013",
     t("Más de dos décadas en banca corporativa y de patrimonios.", "More than two decades in corporate and wealth banking.")),
]
past_html = "\n".join(f"<li>{n}.{(' '+d) if d else ''}</li>" for n, d in past)

channels = [
    (a(LINKS["wa"], "WhatsApp"), "+595 984 316091"),
    (a("mailto:" + MAIL, "Email"), MAIL),
    (a(LINKS["ig"], "Instagram"), "@rene.ruizdiaz"),
    (a(LINKS["li"], "LinkedIn"), "reneruizdiaz"),
    (a(LINKS["yt"], "YouTube"), "@Inteligencia.Financierapy"),
]

bio = t(
    "Más de tres décadas en finanzas y negocios del sector privado, desde 1991. Durante más de dos décadas fui Vicepresidente de Citibank en Paraguay y Uruguay. "
    "Casi siete años desarrollando proyectos inmobiliarios: loteamientos, barrios cerrados y edificios. "
    "Hoy presido dos empresas del mercado de capitales, participo en la bolsa de valores del país, produzco y conduzco un programa de economía, "
    "fundé una productora de cine y presido la Academia de Cine del Paraguay.",
    "More than three decades in private sector finance and business, since 1991. For more than two decades I was a Vice President at Citibank in Paraguay and Uruguay. "
    "Almost seven years developing real estate projects: land developments, gated communities and buildings. "
    "Today I chair two capital markets companies, serve on the country's stock exchange, produce and host an economy program, "
    "founded a film production company and preside over the Paraguayan Film Academy.")
bio2 = t(
    "Licenciatura en la Universidad Americana (Paraguay) y MBA en la Fundação Getulio Vargas (Brasil). Trabajo en español, inglés y portugués. Vivo en Asunción, Paraguay.",
    "Bachelor's degree from Universidad Americana (Paraguay) and MBA from Fundação Getulio Vargas (Brazil). I work in Spanish, English and Portuguese. Based in Asunción, Paraguay.")
advice = t(
    "Asesoro a personas y familias de alto patrimonio. Con frecuencia estoy disponible para conversaciones privadas y análisis de mercado, "
    "y participo regularmente en medios locales y regionales.",
    "I advise high net worth individuals and families. I am frequently available for private conversations and market analysis, "
    "and I take part regularly in local and regional media.")
recog = t(
    "Incluido en el ranking anual Top CEOs de 5Días en 2023, 2024, 2025 y 2026.",
    "Included in the annual Top CEOs ranking by 5Días in 2023, 2024, 2025 and 2026.")

quick = ' &middot; '.join([
    f'<a href="{LINKS["wa"]}">WhatsApp</a>', f'<a href="mailto:{MAIL}">Email</a>',
    f'<a href="{LINKS["ig"]}">Instagram</a>', f'<a href="{LINKS["li"]}">LinkedIn</a>', f'<a href="{LINKS["yt"]}">YouTube</a>'])
proj_html = "\n".join(f"<li>{n}. {d}</li>" for n, d in current)
chan_html = "\n".join(f"<li>{n}: {v}</li>" for n, v in channels)

MONTHS = {7: ("jul", "Jul", "jul"), 10: ("oct", "Oct", "out"), 11: ("nov", "Nov", "nov"), 12: ("dic", "Dec", "dez")}


def when(day, month):
    m = MONTHS[month]
    return "".join([
        f'<span class="es">{day} {m[0]} 2026</span>',
        f'<span class="en">{m[1]} {day}, 2026</span>',
        f'<span class="pt">{day} {m[2]} 2026</span>',
    ])


def entry(href, title, source, day, month):
    return f'<li>{a(href, title)} ({source}, {when(day, month)})</li>'


press_fin = [
    entry("https://www.youtube.com/watch?v=pcyucf6U-WI", "Apagones en Paraguay: Félix Sosa explica la reposición del servicio y las tarifas de la ANDE", "Inteligencia Financiera", 17, 12),
    entry("https://www.youtube.com/watch?v=KnAjgmEhVNo", "Las cuentas de Asunción: impuestos, deuda municipal y obras pendientes, con Soledad Núñez", "Inteligencia Financiera", 4, 12),
    entry("https://www.youtube.com/watch?v=LNOBhmO2-Js", "¿Dónde está el riesgo de tu dinero?, con Pablo Cheng Lu y José Maciel", "Inteligencia Financiera", 20, 11),
    entry("https://infonegocios.com.py/y-ademas/rene-ruiz-diaz-si-el-proceso-local-se-ordena-y-el-contexto-internacional-acompana-las-condiciones-pueden-mejorar-durante-el-2027", "René Ruiz Díaz: “Si el proceso local se ordena y el contexto internacional acompaña, las condiciones pueden mejorar durante el 2027”", "InfoNegocios", 11, 11),
    entry("https://marketdata.com.py/laboratorio/analisis/moodys-mantiene-perspectiva-estable-pero-la-gobernanza-sigue-bajo-la-lupa-156874/", "Moody’s mantiene perspectiva estable, pero la gobernanza sigue bajo la lupa", "MarketData", 11, 11),
    entry("https://www.youtube.com/watch?v=80OgD3a1uts", "Paraguay volverá a la prosperidad | René Ruiz Díaz, presidente de Avalon Casa de Bolsa", "La Gran Cabina", 7, 11),
    entry("https://www.youtube.com/watch?v=V_ur5wRX7mI", "Inteligencia Financiera #100, con Dionisio Borda y Teresa Gaona de Bobadilla", "Ñanduti", 4, 11),
    entry("press/5dias-2026-07-10-financiamiento-ruta-py01.pdf", "Financiamiento de Ruta PY01 inicia para el mercado de capitales paraguayo", "5Días", 10, 7),
    entry("press/5dias-2026-07-10-mipymes-bolsa-de-valores.pdf", "MiPymes buscan abrirse camino en la Bolsa de Valores para diversificar su financiamiento", "5Días", 10, 7),
]
press_film = [
    entry("https://www.lanacion.com.py/espectaculo/2026/11/01/rene-ruiz-diaz-asume-la-presidencia-de-la-academia-de-cine-del-paraguay/", "René Ruiz Díaz asume la presidencia de la Academia de Cine del Paraguay", "La Nación", 1, 11),
    entry("https://www.ultimahora.com/el-miedo-se-hace-cine-en-la-pantalla-de-paraguay", "El miedo se hace cine en la pantalla de Paraguay", "Última Hora", 25, 10),
    entry("https://infonegocios.com.py/amp/default/cine-paraguayo-musica-y-recorridos-historicos-que-hacer-este-fin-de-semana-en-asuncion", "Cine paraguayo, música y recorridos históricos: qué hacer este fin de semana en Asunción", "InfoNegocios", 23, 10),
]
press_html = (
    "<h2>" + t("Prensa y programas recientes", "Recent press and programs") + "</h2>\n"
    "<h3>" + t("Finanzas", "Finance") + "</h3>\n<ul>\n" + "\n".join(press_fin) + "\n</ul>\n"
    "<h3>" + t("Cine", "Film") + "</h3>\n<ul>\n" + "\n".join(press_film) + "\n</ul>"
)


HTML = f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>René Ruiz Díaz</title>
<meta name="description" content="René Ruiz Díaz. Finanzas, mercado de capitales y cine desde Asunción, Paraguay.">
<meta property="og:title" content="René Ruiz Díaz">
<meta property="og:description" content="Finanzas, mercado de capitales y cine desde Asunción, Paraguay.">
<meta property="og:type" content="website">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap" rel="stylesheet">
<style>
:root{{--ink:#1a1a1a;--mute:#666;--link:#1b4f9c;--serif:"Source Serif 4",Georgia,"Times New Roman",serif}}
*{{box-sizing:border-box}}
html,body{{margin:0;background:#fff;color:var(--ink);font-family:var(--serif)}}
.es,.en,.pt{{display:none}}
body.l-es .es,body.l-en .en,body.l-pt .pt{{display:inline}}
main{{max-width:640px;margin:0 auto;padding:56px 24px 96px;font-size:19px;line-height:1.62}}
.lang{{text-align:right;font-size:15px;color:var(--mute)}}
.lang button{{font:inherit;background:none;border:0;padding:0 2px;color:var(--link);cursor:pointer;text-decoration:underline;text-underline-offset:3px}}
.lang button[aria-pressed=true]{{color:var(--ink);text-decoration:none;cursor:default}}
h1{{font-weight:600;font-size:clamp(34px,7vw,44px);line-height:1.1;letter-spacing:-.01em;margin:28px 0 20px}}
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
<body class="l-es">
<main>
<div class="lang"><button type="button" data-l="es" aria-pressed="true">ES</button> / <button type="button" data-l="en" aria-pressed="false">EN</button> / <button type="button" data-l="pt" aria-pressed="false">PT</button></div>
<h1>René Ruiz Díaz</h1>
<img class="portrait" src="rene.jpg" alt="René Ruiz Díaz" width="150" height="{round(150*1086/724)}">
<p>{bio}</p>
<p>{bio2}</p>
<p class="quick">{quick}</p>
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
<p class="small">{t("Asunción, Paraguay.", "Asunción, Paraguay.")}</p>
</main>
<script>
(function(){{
var btns=document.querySelectorAll('.lang button');
function setL(l){{
document.body.className='l-'+l;
document.documentElement.lang=l;
btns.forEach(function(x){{x.setAttribute('aria-pressed',x.dataset.l===l)}});
}}
btns.forEach(function(b){{b.addEventListener('click',function(){{setL(b.dataset.l)}})}});
var n=(navigator.language||'es').slice(0,2).toLowerCase();
if(n==='en'||n==='pt')setL(n);
}})();
</script>
</body>
</html>
'''
open("../index.html", "w", encoding="utf-8").write(HTML)

assert not MISSING, MISSING
