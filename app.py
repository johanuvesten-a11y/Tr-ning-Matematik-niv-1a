import time
import random
import streamlit as st
import streamlit.components.v1 as components
from models import Uppgift
from utils import visa_infobox, hantera_svar
from graphics import rita_plotly_graf
from generators import (
    skapa_graf_uppgift,
    skapa_alg_func_uppgift,
    skapa_kalkylblad,
    skapa_ekv_uppgift,
    skapa_alg_uttryck,
    skapa_lan,
    skapa_ff,
    skapa_index,
    skapa_slump,
    skapa_stat_uppgift,
    skapa_procent,
    skapa_problemlosning,
)

# --- Ställ in sidans layout till bred ---
st.set_page_config(layout="wide", page_title="Matematikträning Ma1a")

# --- Specialdesign (CSS) ---
st.markdown("""
<style>

[data-testid="stMarkdownContainer"] table td,
[data-testid="stMarkdownContainer"] table th {
    color: #111111;
}

input[type="text"] {
    font-size: 14px !important;
    font-weight: bold !important;
    text-align: center !important;
    padding: 15px !important;
}
.stTextInput label p {
    font-size: 18px !important;
    font-weight: bold !important;
}
.stAlert p {
    font-size: 18px !important;
}
button[kind="primary"],
button[data-testid="stBaseButton-primary"] {
    background-color: #0056b3 !important;
    border-color: #0056b3 !important;
    color: white !important;
}
button[kind="primary"]:hover,
button[data-testid="stBaseButton-primary"]:hover {
    background-color: #004494 !important;
    border-color: #004494 !important;
    color: white !important;
}

/* Komprimera sidopanelen så att allt syns utan scroll */
[data-testid="stSidebarHeader"] {
    height: 2rem !important;
    padding-top: 0.4rem !important;
}
[data-testid="stSidebarUserContent"] {
    padding-top: 0.5rem !important;
    padding-bottom: 0.5rem !important;
}
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    margin-top: 0 !important;
    margin-bottom: 0.35rem !important;
    padding-top: 0 !important;
    font-size: 1.05rem !important;
}
[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 2px !important;
}
[data-testid="stSidebar"] div[role="radiogroup"] label {
    padding-top: 1px !important;
    padding-bottom: 1px !important;
    min-height: 0 !important;
}
[data-testid="stSidebar"] div[role="radiogroup"] label p {
    font-size: 14px !important;
    line-height: 1.25 !important;
}
[data-testid="stSidebar"] hr {
    margin-top: 0.45rem !important;
    margin-bottom: 0.45rem !important;
}
[data-testid="stSidebar"] [data-testid="stMetricValue"] {
    font-size: 1.35rem !important;
}

[data-testid="stForm"] div[data-testid="stRadio"] div[role="radiogroup"] {
    gap: 14px !important;
}
[data-testid="stForm"] div[data-testid="stRadio"] label {
    align-items: center !important;
    padding-top: 4px !important;
    padding-bottom: 4px !important;
}
[data-testid="stForm"] div[data-testid="stRadio"] label p {
    font-size: 18px !important;
    line-height: 2.2 !important;
}
[data-testid="stForm"] div[data-testid="stRadio"] .katex {
    font-size: 1.25em !important;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# KATEGORIER, MENYORDNING OCH TITLAR
# ==========================================
KATEGORIER = {
    "Algebra": skapa_alg_uttryck,
    "Ekvationer": skapa_ekv_uppgift,
    "Förändringsfaktor": skapa_ff,
    "Lån och ränta": skapa_lan,
    "Kalkylblad": skapa_kalkylblad,
    "Procent vs Procentenheter": skapa_procent,
    "Index": skapa_index,
    "Sannolikhetslära": skapa_slump,
    "Statistik": skapa_stat_uppgift,
    "Funktioner: Grafisk lösning": skapa_graf_uppgift,
    "Funktioner: Algebraisk lösning": skapa_alg_func_uppgift,
    "Problemlösning": skapa_problemlosning,
}

MENY_ORDNING = [
    "Algebra",
    "Ekvationer",
    "Förändringsfaktor",
    "Lån och ränta",
    "Kalkylblad",
    "Procent vs Procentenheter",
    "Index",
    "Träning till halvkursprov",
    "Sannolikhetslära",
    "Statistik",
    "Funktioner: Grafisk lösning",
    "Funktioner: Algebraisk lösning",
    "Problemlösning",
    "Blandat (Slumpas)",
]

TITLAR = {
    "Algebra": "Algebra & Förhållanden",
    "Ekvationer": "Lös ekvationerna",
    "Förändringsfaktor": "Träna på Förändringsfaktor",
    "Lån och ränta": "Beräkna Lån och Ränta",
    "Kalkylblad": "Formler i Kalkylblad",
    "Procent vs Procentenheter": "Procent och Procentenheter",
    "Index": "Index och Prisutveckling",
    "Träning till halvkursprov": "Träning inför halvkursprov",
    "Sannolikhetslära": "Träna på Sannolikhetslära",
    "Statistik": "Tolka Statistik och Diagram",
    "Funktioner: Grafisk lösning": "Grafisk avläsning av funktioner",
    "Funktioner: Algebraisk lösning": "Algebraisk lösning av funktioner",
    "Problemlösning": "Problemlösning & Lästal",
    "Blandat (Slumpas)": "Blandade uppgifter - Träna på allt!",
}


def visa_langsam_ballongslapp(antal=25):
    farger = ["#ff4b4b", "#ffa600", "#ffd700", "#28a745", "#007bff", "#9b59b6", "#e83e8c"]
    ballonger_html = []

    for _ in range(antal):
        x = random.uniform(2, 95)
        tid = random.uniform(5.5, 8.5)   # ~Halva farten (sekunder). Höj för ännu långsammare.
        delay = random.uniform(0, 1.8)
        storlek = random.randint(36, 54)
        farg = random.choice(farger)
        svaj = random.choice([-25, -15, 15, 25])

        ballonger_html.append(
            f'<div class="egen-ballong" style="'
            f'left:{x:.1f}%; '
            f'width:{storlek}px; '
            f'height:{int(storlek * 1.25)}px; '
            f'background:radial-gradient(circle at 30% 30%, rgba(255,255,255,0.55), {farg} 60%); '
            f'animation-duration:{tid:.1f}s; '
            f'animation-delay:{delay:.2f}s; '
            f'--svaj:{svaj}px;"></div>'
        )

    html = """
    <style>
    .ballong-container {
        position: fixed;
        top: 0;
        left: 0;
        width: 100vw;
        height: 100vh;
        pointer-events: none;
        z-index: 9999;
        overflow: hidden;
    }
    .egen-ballong {
        position: absolute;
        bottom: -100px;
        border-radius: 50% 50% 50% 50% / 45% 45% 55% 55%;
        box-shadow: inset -4px -6px 10px rgba(0, 0, 0, 0.15);
        animation-name: ballong-stiga;
        animation-timing-function: ease-in;
        animation-fill-mode: forwards;
    }
    .egen-ballong::after {
        content: "";
        position: absolute;
        bottom: -35px;
        left: 50%;
        width: 1.5px;
        height: 35px;
        background: rgba(120, 120, 120, 0.5);
    }
    @keyframes ballong-stiga {
        0%   { transform: translateY(0) translateX(0); opacity: 0.95; }
        50%  { transform: translateY(-65vh) translateX(var(--svaj)); opacity: 0.95; }
        100% { transform: translateY(-130vh) translateX(0); opacity: 0; }
    }
    </style>
    <div class="ballong-container">
    """ + "".join(ballonger_html) + "</div>"

    st.markdown(html, unsafe_allow_html=True)


def visa_fyrverkeri():
    unikt_id = time.time()
    components.html(
        f"""
        <!-- {unikt_id} -->
        <script>
        (function() {{
            let win, doc;
            try {{
                win = window.parent;
                doc = window.parent.document;
            }} catch (e) {{
                win = window;
                doc = document;
            }}

            const old = doc.getElementById("st-fireworks-canvas");
            if (old) old.remove();

            const canvas = doc.createElement("canvas");
            canvas.id = "st-fireworks-canvas";
            canvas.style.position = "fixed";
            canvas.style.top = "0";
            canvas.style.left = "0";
            canvas.style.width = "100vw";
            canvas.style.height = "100vh";
            canvas.style.pointerEvents = "none";
            canvas.style.zIndex = "999999";
            doc.body.appendChild(canvas);

            const ctx = canvas.getContext("2d");
            const resize = () => {{
                canvas.width = win.innerWidth;
                canvas.height = win.innerHeight;
            }};
            resize();
            win.addEventListener("resize", resize);

            // Starka färger som syns bra på både ljust och mörkt tema
            const colors = [
                "#ff1744", "#ffab00", "#00b0ff", "#d500f9",
                "#00c853", "#ff6d00", "#ff4081", "#651fff"
            ];

            const rockets = [];
            const particles = [];

            function spawnRocket() {{
                const x = canvas.width * (0.10 + Math.random() * 0.80);
                const targetY = canvas.height * (0.12 + Math.random() * 0.42);
                const color = colors[Math.floor(Math.random() * colors.length)];
                rockets.push({{
                    x: x,
                    y: canvas.height,
                    px: x,
                    py: canvas.height,
                    vx: (Math.random() - 0.5) * 2.5,
                    vy: -(12 + Math.random() * 5),
                    targetY: targetY,
                    color: color
                }});
            }}

            function explode(x, y, mainColor) {{
                const count = 80 + Math.floor(Math.random() * 35);
                const secondColor = colors[Math.floor(Math.random() * colors.length)];
                for (let i = 0; i < count; i++) {{
                    const angle = Math.random() * Math.PI * 2;
                    const speed = 1.8 + Math.random() * 8.2;
                    particles.push({{
                        x: x,
                        y: y,
                        px: x,
                        py: y,
                        vx: Math.cos(angle) * speed,
                        vy: Math.sin(angle) * speed,
                        alpha: 1,
                        decay: 0.011 + Math.random() * 0.014,
                        color: Math.random() < 0.7 ? mainColor : secondColor,
                        size: 2.5 + Math.random() * 3.0
                    }});
                }}
            }}

            // Skjut en inledande salva direkt
            for (let i = 0; i < 4; i++) spawnRocket();

            const startTime = win.performance.now();
            let lastLaunch = startTime;

            function animate(now) {{
                const elapsed = now - startTime;
                ctx.clearRect(0, 0, canvas.width, canvas.height);

                // Skjut nya raketer under 4 sekunder
                if (elapsed < 4000 && now - lastLaunch > 180) {{
                    spawnRocket();
                    if (Math.random() < 0.4) spawnRocket();
                    lastLaunch = now;
                }}

                // Uppdatera raketer på väg upp
                for (let i = rockets.length - 1; i >= 0; i--) {{
                    const r = rockets[i];
                    r.px = r.x;
                    r.py = r.y;
                    r.x += r.vx;
                    r.y += r.vy;
                    r.vy += 0.14;

                    ctx.save();
                    ctx.shadowColor = r.color;
                    ctx.shadowBlur = 8;
                    ctx.beginPath();
                    ctx.moveTo(r.px, r.py);
                    ctx.lineTo(r.x, r.y);
                    ctx.strokeStyle = r.color;
                    ctx.lineWidth = 3.5;
                    ctx.lineCap = "round";
                    ctx.stroke();
                    ctx.restore();

                    if (r.y <= r.targetY || r.vy >= 0) {{
                        explode(r.x, r.y, r.color);
                        rockets.splice(i, 1);
                    }}
                }}

                // Uppdatera gnistor
                for (let i = particles.length - 1; i >= 0; i--) {{
                    const p = particles[i];
                    p.px = p.x;
                    p.py = p.y;
                    p.x += p.vx;
                    p.y += p.vy;
                    p.vx *= 0.97;
                    p.vy = p.vy * 0.97 + 0.075;
                    p.alpha -= p.decay;

                    if (p.alpha <= 0) {{
                        particles.splice(i, 1);
                        continue;
                    }}

                    ctx.save();
                    ctx.globalAlpha = p.alpha;
                    ctx.shadowColor = p.color;
                    ctx.shadowBlur = 6;
                    ctx.beginPath();
                    ctx.moveTo(p.px, p.py);
                    ctx.lineTo(p.x, p.y);
                    ctx.strokeStyle = p.color;
                    ctx.lineWidth = p.size;
                    ctx.lineCap = "round";
                    ctx.stroke();
                    ctx.restore();
                }}

                if (elapsed < 7500 && (elapsed < 4000 || rockets.length > 0 || particles.length > 0)) {{
                    win.requestAnimationFrame(animate);
                }} else {{
                    win.removeEventListener("resize", resize);
                    canvas.remove();
                }}
            }}

            win.requestAnimationFrame(animate);
        }})();
        </script>
        """,
        height=0,
    )


def generera_ny_uppgift():
    st.session_state.rattat = False
    st.session_state.svar_status = None
    st.session_state.poang_raknad = False
    st.session_state.uppgift_id = st.session_state.get("uppgift_id", 0) + 1

    kat = st.session_state.aktuell_kategori
    niva = st.session_state.niva

    if kat == "Blandat (Slumpas)":
        tillgangliga = list(KATEGORIER.keys())
        if niva == 2 and "Statistik" in tillgangliga:
            tillgangliga.remove("Statistik")
        valbar_kat = random.choice(tillgangliga)
        u = KATEGORIER[valbar_kat](niva)
        if u is not None:
            u.visnings_kategori = valbar_kat

    elif kat == "Träning till halvkursprov":
        halvkursprov_kategorier = [
            "Algebra",
            "Ekvationer",
            "Förändringsfaktor",
            "Lån och ränta",
            "Procent vs Procentenheter",
            "Index",
        ]
        valbar_kat = random.choice(halvkursprov_kategorier)
        u = KATEGORIER[valbar_kat](niva)
        if u is not None:
            u.visnings_kategori = valbar_kat

    else:
        u = KATEGORIER[kat](niva)
        if u is not None:
            u.visnings_kategori = kat

    st.session_state.aktiv_uppgift = u


# ==========================================
# MENYSYSTEM (SIDOPANEL)
# ==========================================
st.sidebar.subheader("Välj Träningsläge")
vald_kategori = st.sidebar.radio(
    "Vad vill du träna på?",
    MENY_ORDNING,
    label_visibility="collapsed",
)

if "aktuell_kategori" not in st.session_state or st.session_state.aktuell_kategori != vald_kategori:
    st.session_state.aktuell_kategori = vald_kategori
    st.session_state.niva = 1
    generera_ny_uppgift()
    st.rerun()

st.sidebar.divider()
if vald_kategori == "Statistik":
    ny_niva = st.sidebar.radio("Välj svårighetsgrad:", [1], horizontal=True, index=0)
else:
    ny_niva = st.sidebar.radio(
        "Välj svårighetsgrad:",
        [1, 2],
        horizontal=True,
        index=st.session_state.niva - 1,
    )

if ny_niva != st.session_state.niva:
    st.session_state.niva = ny_niva
    generera_ny_uppgift()
    st.rerun()

st.sidebar.divider()
st.sidebar.subheader("Ditt resultat")
col_stat1, col_stat2 = st.sidebar.columns(2)
antal_ratt = st.session_state.get("antal_ratt", 0)
antal_forsok = st.session_state.get("antal_forsok", 0)
streak = st.session_state.get("streak", 0)
col_stat1.metric("Rätt", f"{antal_ratt}/{antal_forsok}")
col_stat2.metric("Svit", f"{streak} i rad")

# ==========================================
# UNIVERSELL UI-RENDERING
# ==========================================
u: Uppgift = st.session_state.get("aktiv_uppgift")
st.title(TITLAR[st.session_state.aktuell_kategori])

if u is None:
    st.warning("Denna kategori saknar ännu uppgiftskod (kontrollera funktionen i generators/).")
    st.stop()

col_vanster, col_hoger = st.columns([1.2, 1], gap="large")

with col_vanster:
    if u.graf_f is not None:
        fig = rita_plotly_graf(
            f=u.graf_f,
            visa_facit=st.session_state.rattat,
            q_vis_type=u.q_type_vis,
            trace_x=u.trace_x,
            trace_y=u.trace_y,
            trace_alla_x=u.trace_alla_x,
        )
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False}, theme=None)

    if u.plotly_fig is not None:
        st.plotly_chart(u.plotly_fig, use_container_width=True, config={"displayModeBar": False}, theme=None)

    if u.info_text:
        st.markdown(
            f"<div style='text-align: center; font-size: 20px; color: gray; margin-top: 50px;'>{u.info_text}</div>",
            unsafe_allow_html=True,
        )
    if u.latex_text:
        st.latex(u.latex_text)

    if u.info_box_text and u.info_box_style:
        visa_infobox(u.info_box_text, u.info_box_style)

    if u.info_text_italic:
        st.markdown(
            f"<div style='font-size: 20px; font-style: italic; color: gray;'>{u.info_text_italic}</div>",
            unsafe_allow_html=True,
        )

    if u.html_table:
        st.write("")
        st.markdown(u.html_table, unsafe_allow_html=True)

with col_hoger:
    st.subheader("Uppgift")
    if u.undertext:
        st.markdown(
            f"<p style='font-size: 14px; font-style: italic; color: #666; margin-bottom: 5px;'>{u.undertext.replace(chr(10), '<br>')}</p>",
            unsafe_allow_html=True,
        )

    q_color = "#0056b3"
    if u.visnings_kategori == "Förändringsfaktor":
        q_color = "#28a745"
    elif u.visnings_kategori == "Sannolikhetslära":
        q_color = "#e83e8c"
    elif u.visnings_kategori == "Statistik":
        q_color = "#8B008B"
    elif u.visnings_kategori == "Problemlösning":
        q_color = "#d35400"

    if u.visnings_kategori == "Ekvationer":
        st.markdown(
            "<div style='font-size: 32px; font-weight: bold; color: transparent; margin-bottom: 25px;'>&nbsp;</div>",
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            f"<div style='font-size: 26px; font-weight: bold; color: {q_color}; margin-bottom: 25px;'>{u.fraga}</div>",
            unsafe_allow_html=True,
        )

    uid = st.session_state.uppgift_id
    rattat = st.session_state.get("rattat", False)
    status = st.session_state.get("svar_status", None)

    if rattat and status == "ratt":
        if streak > 0 and streak % 25 == 0:
            st.success(f"🎆 Fantastiskt! {streak} rätt i rad! Vilken bragd!")
            if st.session_state.get("senast_firad_uid") != uid:
                visa_fyrverkeri()
                st.session_state.senast_firad_uid = uid
        elif streak > 0 and streak % 10 == 0:
            st.success(f"🎉 Otroligt! {streak} rätt i rad! Snyggt jobbat.")
            if st.session_state.get("senast_firad_uid") != uid:
                visa_langsam_ballongslapp()
                st.session_state.senast_firad_uid = uid
        else:
            st.success("✅ Helt rätt! Snyggt jobbat.")

        if u.losningsforslag:
            visa_infobox(f"💡 Förklaring: {u.losningsforslag}", "blue")
        st.write("")
        if st.button("Nästa uppgift", type="primary", use_container_width=True, key=f"next_{uid}"):
            generera_ny_uppgift()
            st.rerun()
    else:
        with st.form(key=f"form_{uid}"):
            if u.input_typ == "flera_text":
                for i in range(len(u.ratt_svar)):
                    etikett = f"Svar {i + 1}:" if len(u.ratt_svar) > 1 else "Ditt svar:"
                    st.text_input(etikett, key=f"input_{uid}_{i}")
            elif u.input_typ == "text":
                st.text_input("Ditt svar:", key=f"input_single_{uid}")
            elif u.input_typ == "radio":
                st.radio(
                    "Alternativ:",
                    u.alternativ,
                    index=None,
                    label_visibility="collapsed",
                    key=f"input_single_{uid}",
                )
            elif u.input_typ == "selectbox":
                st.selectbox(
                    "Välj ett alternativ:",
                    u.alternativ,
                    index=0,
                    label_visibility="collapsed",
                    key=f"input_single_{uid}",
                )

            st.write("")
            st.form_submit_button("Rätta svar", use_container_width=True, on_click=hantera_svar)

        if rattat and status != "ratt":
            if status == "fel":
                if u.svarstyp == "array_float":
                    ratt_txt = " och ".join([f"{a:g}".replace(".", ",") for a in u.ratt_svar])
                elif u.svarstyp == "fraction" and hasattr(u.ratt_svar, "numerator"):
                    ratt_txt = f"{u.ratt_svar.numerator}/{u.ratt_svar.denominator}"
                elif u.svarstyp in ["float", "procent"]:
                    ratt_txt = f"{float(u.ratt_svar):g}".replace(".", ",")
                elif u.svarstyp == "kalkyl_formel":
                    ratt_txt = u.ratt_svar_visning
                elif u.svarstyp == "string_math":
                    ratt_txt = str(u.ratt_svar).replace("**", "^").replace("*", " · ")
                else:
                    ratt_txt = str(u.ratt_svar)

                if u.suffix:
                    ratt_txt += f"\xa0{u.suffix}"
                if u.svarstyp == "procent":
                    ratt_txt += "\xa0%"

                st.error(f"❌ Tyvärr fel. Rätt svar var:\n\n {ratt_txt}")
                if u.losningsforslag:
                    visa_infobox(f"💡 Lösningstips: {u.losningsforslag}", "blue")

            elif status == "format":
                if u.svarstyp in ["float", "procent"]:
                    st.warning("⚠️ Svaret är i fel format (skriv bara siffror/decimaltal, t.ex. 1,25).")
                elif u.svarstyp == "int":
                    st.warning("⚠️ Svaret ska vara ett heltal.")
                elif u.svarstyp == "fraction":
                    st.warning("⚠️ Skriv svaret som ett bråk, till exempel 3/8.")
                elif u.svarstyp == "string_math":
                    st.warning("⚠️ Ditt uttryck är tyvärr felaktigt formaterat och kan inte rättas matematiskt.")
                else:
                    st.warning("⚠️ Svaret är i fel format.")
            elif status == "format_ratio":
                st.warning("⚠️ Svara med ett kolon mellan siffrorna, till exempel 3:4.")
            elif status == "format_saknar_likamed":
                st.warning("⚠️ Formler i kalkylark måste alltid börja med ett likamedstecken (=).")
            elif status == "tom":
                if u.input_typ in ["radio", "selectbox"]:
                    st.warning("Vänligen välj ett alternativ i listan.")
                else:
                    st.warning("Vänligen fyll i ett svar innan du rättar.")

            st.write("")
            if st.button("Hoppa över / Nästa uppgift", use_container_width=True, key=f"skip_{uid}"):
                generera_ny_uppgift()
                st.rerun()
