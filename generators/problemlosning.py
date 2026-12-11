from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
import math
import random
import plotly.graph_objects as go
from models import Uppgift
from utils import formatera_kr


def _fmt_tal(v):
    """Formaterar heltal, flyttal eller Decimal med svenskt kommatecken utan onödiga nollor."""
    if isinstance(v, Decimal):
        v = v.normalize()
        s = format(v, "f")
        if "." in s:
            s = s.rstrip("0").rstrip(".")
        return s.replace(".", ",")
    return f"{v:g}".replace(".", ",")


def _sluta_plotly_monster(fig, hojd=300):
    fig.update_layout(
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False, visible=False),
        yaxis=dict(
            showgrid=False,
            zeroline=False,
            showticklabels=False,
            visible=False,
            scaleanchor="x",
            scaleratio=1,
        ),
        showlegend=False,
        margin=dict(l=10, r=10, t=10, b=10),
        plot_bgcolor="white",
        height=hojd,
        dragmode=False,
    )
    return fig


def rita_mönster_kuber(max_fig=4, typ=1):
    """Ritar isometriska kuber som ett plotlymönster baserat på vald typ."""
    fig = go.Figure()
    offset_u = 0
    for n in range(1, max_fig + 1):
        kuber = []
        if typ == 1:  # Trappan
            for x in range(n):
                for y in range(n):
                    kuber.append((x, y, 0, "vit"))
                    if x + y <= n - 2:
                        kuber.append((x, y, 1, "grå"))
        elif typ == 2:  # Pyramiden
            for x in range(n + 1):
                for y in range(n + 1):
                    kuber.append((x, y, 0, "vit"))
            for x in range(n):
                for y in range(n):
                    kuber.append((x + 0.5, y + 0.5, 1, "grå"))
        elif typ == 3:  # Delad kvadrat
            for x in range(n):
                for y in range(n):
                    if x >= y:
                        kuber.append((x, y, 0, "vit"))
                    else:
                        kuber.append((x, y, 0, "grå"))

        kuber.sort(key=lambda k: (k[2], k[0] + k[1]))
        for x, y, z, farg in kuber:
            u_c = (x - y) + offset_u
            v_c = z - 0.5 * (x + y)
            if farg == "vit":
                c_top, c_left, c_right = "#ffffff", "#e0e0e0", "#cccccc"
            else:
                c_top, c_left, c_right = "#888888", "#666666", "#444444"
            fig.add_trace(
                go.Scatter(
                    x=[u_c, u_c + 1, u_c, u_c - 1, u_c],
                    y=[v_c + 0.5, v_c, v_c - 0.5, v_c, v_c + 0.5],
                    fill="toself",
                    fillcolor=c_top,
                    mode="lines",
                    line=dict(color="#333", width=1),
                    hoverinfo="skip",
                )
            )
            fig.add_trace(
                go.Scatter(
                    x=[u_c, u_c + 1, u_c + 1, u_c, u_c],
                    y=[v_c - 0.5, v_c, v_c - 1, v_c - 1.5, v_c - 0.5],
                    fill="toself",
                    fillcolor=c_right,
                    mode="lines",
                    line=dict(color="#333", width=1),
                    hoverinfo="skip",
                )
            )
            fig.add_trace(
                go.Scatter(
                    x=[u_c, u_c - 1, u_c - 1, u_c, u_c],
                    y=[v_c - 0.5, v_c, v_c - 1, v_c - 1.5, v_c - 0.5],
                    fill="toself",
                    fillcolor=c_left,
                    mode="lines",
                    line=dict(color="#333", width=1),
                    hoverinfo="skip",
                )
            )
        bredd = (n + 1) if typ == 2 else n
        fig.add_trace(
            go.Scatter(
                x=[offset_u],
                y=[-bredd - 1.0],
                mode="text",
                text=[f"<b>Figur {n}</b>"],
                textfont=dict(size=16, color="black"),
                hoverinfo="skip",
            )
        )
        offset_u += (2 * bredd) + 2

    return _sluta_plotly_monster(fig, hojd=350)


def rita_monster_bord_stolar(typ="kvadrat", max_fig=3):
    """Ritar kvadratiska (2n+2) eller sexkantiga (4n+2) bord med stolar i Plotly."""
    fig = go.Figure()
    offset_x = 0.0

    for n in range(1, max_fig + 1):
        stolar_x = []
        stolar_y = []

        if typ == "kvadrat":
            for i in range(n):
                x0 = offset_x + i
                fig.add_trace(
                    go.Scatter(
                        x=[x0, x0 + 1, x0 + 1, x0, x0],
                        y=[-0.5, -0.5, 0.5, 0.5, -0.5],
                        fill="toself",
                        fillcolor="#D4A373",
                        mode="lines",
                        line=dict(color="#5C4033", width=2),
                        hoverinfo="skip",
                    )
                )
                stolar_x.extend([x0 + 0.5, x0 + 0.5])
                stolar_y.extend([0.82, -0.82])

            stolar_x.extend([offset_x - 0.32, offset_x + n + 0.32])
            stolar_y.extend([0.0, 0.0])
            fig_bredd = float(n)
            center_x = offset_x + n / 2.0
            label_y = -1.55

        else:  # sexhorning (spetsig topp, lodräta delade sidor)
            r = 0.72
            dx = r * math.sqrt(3)
            vinklar = [math.radians(a) for a in [30, 90, 150, 210, 270, 330]]

            for i in range(n):
                cx = offset_x + dx / 2.0 + i * dx
                vx = [cx + r * math.cos(v) for v in vinklar] + [cx + r * math.cos(vinklar[0])]
                vy = [r * math.sin(v) for v in vinklar] + [r * math.sin(vinklar[0])]
                fig.add_trace(
                    go.Scatter(
                        x=vx,
                        y=vy,
                        fill="toself",
                        fillcolor="#D4A373",
                        mode="lines",
                        line=dict(color="#5C4033", width=2),
                        hoverinfo="skip",
                    )
                )
                # 4 stolar vid de sneda kanterna per sexhörning
                dist = r * math.cos(math.radians(30)) + 0.28
                for ang in [60, 120, 240, 300]:
                    rad = math.radians(ang)
                    stolar_x.append(cx + dist * math.cos(rad))
                    stolar_y.append(dist * math.sin(rad))

            # 2 ändstolar (vänster och höger kortsida)
            stolar_x.extend([offset_x - 0.28, offset_x + n * dx + 0.28])
            stolar_y.extend([0.0, 0.0])
            fig_bredd = n * dx
            center_x = offset_x + fig_bredd / 2.0
            label_y = -1.65

        fig.add_trace(
            go.Scatter(
                x=stolar_x,
                y=stolar_y,
                mode="markers",
                marker=dict(size=13, color="#2B6CB0", line=dict(color="#1A365D", width=1.5)),
                hoverinfo="skip",
            )
        )
        fig.add_trace(
            go.Scatter(
                x=[center_x],
                y=[label_y],
                mode="text",
                text=[f"<b>{n} bord</b>"],
                textfont=dict(size=15, color="black"),
                hoverinfo="skip",
            )
        )
        offset_x += fig_bredd + 1.8

    return _sluta_plotly_monster(fig, hojd=260)


def rita_monster_armar(typ="kors", max_fig=3):
    """Ritar Kors- (4n+1), T- (3n+1) eller L-mönster (2n+1) i Plotly."""
    fig = go.Figure()
    offset_x = 0.0
    arm_farg = {"kors": "#4ECDC4", "t": "#5B8FB9", "l": "#6BCB77"}.get(typ, "#4ECDC4")

    for n in range(1, max_fig + 1):
        rutor = [(0, 0, "#FF6B53")]
        if typ == "kors":
            for d in range(1, n + 1):
                rutor.extend([
                    (d, 0, arm_farg),
                    (-d, 0, arm_farg),
                    (0, d, arm_farg),
                    (0, -d, arm_farg),
                ])
            min_x, max_x, min_y = -n, n, -n
        elif typ == "t":
            for d in range(1, n + 1):
                rutor.extend([
                    (-d, 0, arm_farg),
                    (d, 0, arm_farg),
                    (0, -d, arm_farg),
                ])
            min_x, max_x, min_y = -n, n, -n
        else:  # "l"
            for d in range(1, n + 1):
                rutor.extend([
                    (0, d, arm_farg),
                    (d, 0, arm_farg),
                ])
            min_x, max_x, min_y = 0, n, 0

        shift_x = offset_x - min_x
        for rx, ry, farg in rutor:
            x0 = rx + shift_x - 0.5
            y0 = ry - 0.5
            fig.add_trace(
                go.Scatter(
                    x=[x0, x0 + 1, x0 + 1, x0, x0],
                    y=[y0, y0, y0 + 1, y0 + 1, y0],
                    fill="toself",
                    fillcolor=farg,
                    mode="lines",
                    line=dict(color="#2D3748", width=1.5),
                    hoverinfo="skip",
                )
            )

        bredd = max_x - min_x + 1
        center_x = offset_x + (bredd - 1) / 2.0
        fig.add_trace(
            go.Scatter(
                x=[center_x],
                y=[min_y - 1.3],
                mode="text",
                text=[f"<b>Figur {n}</b>"],
                textfont=dict(size=15, color="black"),
                hoverinfo="skip",
            )
        )
        offset_x += bredd + 1.6

    return _sluta_plotly_monster(fig, hojd=300)


def rita_monster_stickor(typ="triangel", max_fig=3):
    """Ritar tändsticksmönster med stickor och röda tändstickshuvuden i Plotly."""
    fig = go.Figure()
    offset_x = 0.0

    for n in range(1, max_fig + 1):
        stickor = []
        if typ == "triangel":
            h = math.sqrt(3) / 2.0
            stickor.append(((0.0, 0.0), (0.5, h)))
            for k in range(n):
                if k % 2 == 0:
                    bx = k / 2.0
                    stickor.append(((bx, 0.0), (bx + 1.0, 0.0)))
                    stickor.append(((bx + 0.5, h), (bx + 1.0, 0.0)))
                else:
                    tx = (k + 1) / 2.0 - 0.5
                    stickor.append(((tx, h), (tx + 1.0, h)))
                    stickor.append(((tx + 0.5, 0.0), (tx + 1.0, h)))
            bredd = (n + 1) / 2.0
        elif typ == "kvadrat":
            stickor.append(((0.0, 0.0), (0.0, 1.0)))
            for k in range(n):
                stickor.append(((float(k), 1.0), (float(k + 1), 1.0)))
                stickor.append(((float(k), 0.0), (float(k + 1), 0.0)))
                stickor.append(((float(k + 1), 0.0), (float(k + 1), 1.0)))
            bredd = float(n)
        elif typ == "hus":
            stickor.append(((0.0, 0.0), (0.0, 1.0)))
            for k in range(n):
                fk = float(k)
                stickor.append(((fk, 0.0), (fk + 1.0, 0.0)))
                stickor.append(((fk + 1.0, 0.0), (fk + 1.0, 1.0)))
                stickor.append(((fk, 1.0), (fk + 0.5, 1.7)))
                stickor.append(((fk + 0.5, 1.7), (fk + 1.0, 1.0)))
            bredd = float(n)
        else:  # "stege"
            stickor.append(((0.0, 0.0), (0.0, 0.5)))
            stickor.append(((1.0, 0.0), (1.0, 0.5)))
            for k in range(n):
                y0 = 0.5 + k
                stickor.append(((0.0, y0), (1.0, y0)))
                stickor.append(((0.0, y0), (0.0, y0 + 1.0)))
                stickor.append(((1.0, y0), (1.0, y0 + 1.0)))
            bredd = 1.0

        huvud_x = []
        huvud_y = []
        for (x1, y1), (x2, y2) in stickor:
            sx1, sx2 = x1 + offset_x, x2 + offset_x
            # Korta in stickan aningen i ändarna så varje sticka syns tydligt
            mx1 = sx1 + 0.06 * (sx2 - sx1)
            my1 = y1 + 0.06 * (y2 - y1)
            mx2 = sx2 - 0.06 * (sx2 - sx1)
            my2 = y2 - 0.06 * (y2 - y1)
            fig.add_trace(
                go.Scatter(
                    x=[mx1, mx2],
                    y=[my1, my2],
                    mode="lines",
                    line=dict(color="#D99B52", width=5),
                    hoverinfo="skip",
                )
            )
            huvud_x.append(mx2)
            huvud_y.append(my2)

        fig.add_trace(
            go.Scatter(
                x=huvud_x,
                y=huvud_y,
                mode="markers",
                marker=dict(size=7, color="#D93829"),
                hoverinfo="skip",
            )
        )
        fig.add_trace(
            go.Scatter(
                x=[offset_x + bredd / 2.0],
                y=[-0.75],
                mode="text",
                text=[f"<b>Figur {n}</b>"],
                textfont=dict(size=15, color="black"),
                hoverinfo="skip",
            )
        )
        offset_x += bredd + 1.2

    return _sluta_plotly_monster(fig, hojd=270)


def rita_monster_rutnat(typ="ram", max_fig=3):
    """Ritar inramad gräsmatta (ram), rektangeltal (rektangel) eller diagonal i kvadrat (diagonal)."""
    fig = go.Figure()
    offset_x = 0.0

    for n in range(1, max_fig + 1):
        if typ == "ram":
            sida = n + 2
            for x in range(sida):
                for y in range(sida):
                    ar_gras = (1 <= x <= n) and (1 <= y <= n)
                    farg = "#7BC96F" if ar_gras else "#CBD5E0"
                    x0 = offset_x + x
                    fig.add_trace(
                        go.Scatter(
                            x=[x0, x0 + 1, x0 + 1, x0, x0],
                            y=[y, y, y + 1, y + 1, y],
                            fill="toself",
                            fillcolor=farg,
                            mode="lines",
                            line=dict(color="#2D3748", width=1.5),
                            hoverinfo="skip",
                        )
                    )
            bredd = float(sida)

        elif typ == "rektangel":
            kolumner = n + 1
            rader = n
            px = []
            py = []
            for x in range(kolumner):
                for y in range(rader):
                    px.append(offset_x + x + 0.5)
                    py.append(y + 0.5)
            fig.add_trace(
                go.Scatter(
                    x=px,
                    y=py,
                    mode="markers",
                    marker=dict(size=18, color="#3182CE", line=dict(color="#1A365D", width=1.5)),
                    hoverinfo="skip",
                )
            )
            bredd = float(kolumner)

        else:  # "diagonal"
            sida = n
            for x in range(sida):
                for y in range(sida):
                    ar_diag = (x == (sida - 1 - y))
                    farg = "#4A90D9" if ar_diag else "#FFFFFF"
                    x0 = offset_x + x
                    fig.add_trace(
                        go.Scatter(
                            x=[x0, x0 + 1, x0 + 1, x0, x0],
                            y=[y, y, y + 1, y + 1, y],
                            fill="toself",
                            fillcolor=farg,
                            mode="lines",
                            line=dict(color="#2D3748", width=1.5),
                            hoverinfo="skip",
                        )
                    )
            bredd = float(sida)

        fig.add_trace(
            go.Scatter(
                x=[offset_x + bredd / 2.0],
                y=[-0.75],
                mode="text",
                text=[f"<b>Figur {n}</b>"],
                textfont=dict(size=15, color="black"),
                hoverinfo="skip",
            )
        )
        offset_x += bredd + 1.5

    return _sluta_plotly_monster(fig, hojd=290)


def skapa_problemlosning_uppgift(niva):
    namn_lista = [
        "Charlie", "Kim", "Ali", "Maja", "Sami", "Robin",
        "Nilo", "Alex", "Noa", "Elsa", "Viktor",
    ]
    if niva == 1:
        typ = random.choice([
            "hyra_fordon", "vardeminskning", "pannkakor_proportion", "valuta_omvandling",
            "jamfora_abonnemang", "vattenlackage", "upprepad_procent_rea",
            "enhetsomvandling_regn", "formel_kokpunkt", "enkel_tidszon_resa", "jamforpris",
            "monster_kuber_1", "monster_bord_1", "monster_armar_1", "monster_stickor_1",
            "monster_ram_1", "monster_rektangel_1",
            "lon_och_ob", "steg_genomsnitt", "linjar_vs_exponentiell", "tumregel",
        ])

        if typ == "monster_bord_1":
            bord_typ = random.choice(["kvadrat", "sexhorning"])
            fig_graf = rita_monster_bord_stolar(bord_typ, max_fig=3)
            antal_bord = random.randint(6, 12)
            if bord_typ == "kvadrat":
                svar = 2 * antal_bord + 2
                info = (
                    "Bilden visar hur kvadratiska bord ställs ihop till ett långbord med en stol (blå cirkel) "
                    "vid varje fri bordskant."
                )
                forklaring = (
                    f"Varje bord har 2 platser (en på vardera långsidan), och dessutom finns 2 platser "
                    f"på kortsidorna: 2 · {antal_bord} + 2 = {svar} stolar."
                )
            else:
                svar = 4 * antal_bord + 2
                info = (
                    "Bilden visar hur sexkantiga bord ställs ihop på rad till ett långbord med en stol (blå cirkel) "
                    "vid varje fri bordskant."
                )
                forklaring = (
                    f"Varje sexkantigt bord ger 4 platser (två uppe och två nere), plus 2 platser på "
                    f"ändarna: 4 · {antal_bord} + 2 = {svar} stolar."
                )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                plotly_fig=fig_graf,
                fraga=f"Hur många stolar får plats om man ställer ihop {antal_bord} bord på samma sätt?",
                ratt_svar=svar,
                input_typ="text",
                svarstyp="int",
                suffix="stolar",
                undertext="Lös uppgiften med huvudräkning eller på papper.",
                losningsforslag=forklaring,
            )

        elif typ == "monster_armar_1":
            arm_typ = random.choice(["kors", "t", "l"])
            fig_graf = rita_monster_armar(arm_typ, max_fig=3)
            target_fig = random.randint(5, 9)
            if arm_typ == "kors":
                svar = 4 * target_fig + 1
                info = "Bilden visar ett växande korsmönster byggt av en orange mittruta och fyra gröna armar."
                forklaring = (
                    f"I Figur {target_fig} har var och en av de 4 armarna {target_fig} rutor, plus 1 mittruta: "
                    f"4 · {target_fig} + 1 = {svar} rutor."
                )
            elif arm_typ == "t":
                svar = 3 * target_fig + 1
                info = "Bilden visar ett växande T-mönster byggt av en orange mittruta och tre blå armar."
                forklaring = (
                    f"I Figur {target_fig} har var och en av de 3 armarna {target_fig} rutor, plus 1 mittruta: "
                    f"3 · {target_fig} + 1 = {svar} rutor."
                )
            else:
                svar = 2 * target_fig + 1
                info = "Bilden visar ett växande L-mönster byggt av en orange hörnruta och två gröna armar."
                forklaring = (
                    f"I Figur {target_fig} har var och en av de 2 armarna {target_fig} rutor, plus 1 hörnruta: "
                    f"2 · {target_fig} + 1 = {svar} rutor."
                )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                plotly_fig=fig_graf,
                fraga=f"Hur många rutor består Figur {target_fig} av totalt?",
                ratt_svar=svar,
                input_typ="text",
                svarstyp="int",
                suffix="rutor",
                undertext="Titta på hur många rutor som tillkommer för varje ny figur.",
                losningsforslag=forklaring,
            )

        elif typ == "monster_stickor_1":
            scenarier = [
                ("triangel", "trianglar i rad", 2, 1),
                ("kvadrat", "kvadrater i rad", 3, 1),
                ("hus", "små hus i rad", 4, 1),
                ("stege", "stegpinnar i en stege", 3, 2),
            ]
            stick_typ, form_namn, steg, start = random.choice(scenarier)
            fig_graf = rita_monster_stickor(stick_typ, max_fig=3)
            target_fig = random.randint(5, 9)
            svar = steg * target_fig + start
            info = f"Bilden visar ett mönster av {form_namn} byggt med tändstickor."
            forklaring = (
                f"Figur 1 har {steg + start} stickor och för varje ny figur tillkommer {steg} stickor. "
                f"I Figur {target_fig} blir det {steg} · {target_fig} + {start} = {svar} tändstickor."
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                plotly_fig=fig_graf,
                fraga=f"Hur många tändstickor går det åt till Figur {target_fig}?",
                ratt_svar=svar,
                input_typ="text",
                svarstyp="int",
                suffix="stickor",
                undertext="Lös uppgiften med huvudräkning eller på papper.",
                losningsforslag=forklaring,
            )

        elif typ == "monster_ram_1":
            fig_graf = rita_monster_rutnat("ram", max_fig=3)
            target_fig = random.randint(4, 7)
            svar = 4 * target_fig + 4
            info = (
                "Bilden visar en kvadratisk gräsmatta (gröna rutor) som ramas in av en en ruta bred "
                "bård av stenplattor (grå rutor)."
            )
            forklaring = (
                f"I Figur {target_fig} har gräsmattan sidan {target_fig} rutor. "
                f"Runt om behövs 4 · {target_fig} = {4 * target_fig} plattor längs sidorna plus 4 hörnplattor, "
                f"totalt {4 * target_fig} + 4 = {svar} stenplattor."
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                plotly_fig=fig_graf,
                fraga=f"Hur många grå stenplattor behövs i Figur {target_fig}?",
                ratt_svar=svar,
                input_typ="text",
                svarstyp="int",
                suffix="plattor",
                undertext="Tips: Räkna plattorna längs de fyra sidorna och lägg till hörnen.",
                losningsforslag=forklaring,
            )

        elif typ == "monster_rektangel_1":
            fig_graf = rita_monster_rutnat("rektangel", max_fig=3)
            target_fig = random.randint(5, 8)
            svar = target_fig * (target_fig + 1)
            info = "Bilden visar ett prickmönster som bildar växande rektanglar (1×2, 2×3, 3×4, ...)."
            forklaring = (
                f"Figur {target_fig} har {target_fig} rader med {target_fig + 1} prickar i varje rad, "
                f"vilket ger {target_fig} · {target_fig + 1} = {svar} prickar."
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                plotly_fig=fig_graf,
                fraga=f"Hur många prickar finns det i Figur {target_fig}?",
                ratt_svar=svar,
                input_typ="text",
                svarstyp="int",
                suffix="prickar",
                undertext="Titta på hur många rader och kolumner varje figur har.",
                losningsforslag=forklaring,
            )

        elif typ == "steg_genomsnitt":
            namn = random.choice(namn_lista)
            mal_snitt = random.randint(80, 120) * 100
            diff = random.choice([-800, -600, -500, -400, -200, -100, 100, 200])
            snitt_6_dagar = mal_snitt + diff
            tot_7 = mal_snitt * 7
            tot_6 = snitt_6_dagar * 6
            svar = tot_7 - tot_6
            info = (
                f"{namn} har som mål att under en vecka (7 dagar) gå i genomsnitt "
                f"{formatera_kr(mal_snitt)}\xa0steg per dag.<br><br>"
                f"Under de sex första dagarna har hen gått i genomsnitt "
                f"{formatera_kr(snitt_6_dagar)}\xa0steg per dag."
            )
            forklaring = (
                f"Totalt mål för 7 dagar: 7 · {formatera_kr(mal_snitt)} = {formatera_kr(tot_7)} steg. "
                f"Hittills på 6 dagar: 6 · {formatera_kr(snitt_6_dagar)} = {formatera_kr(tot_6)} steg. "
                f"Kvar den sjunde dagen: {formatera_kr(tot_7)} - {formatera_kr(tot_6)} = {formatera_kr(svar)} steg."
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga="Hur många steg behöver hen minst gå den sjunde dagen för att nå sitt mål?",
                ratt_svar=svar,
                input_typ="text",
                svarstyp="int",
                suffix="steg",
                undertext="Lös uppgiften med huvudräkning (utan miniräknare).",
                losningsforslag=forklaring,
            )
        elif typ == "linjar_vs_exponentiell":
            linjara = [
                "En bilhyra kostar 300 kr i grundavgift och 20 kr per mil.",
                "En snickare tar 450 kr i framkörningsavgift och sedan 600 kr i timmen.",
                "Du sparar 500 kr varje månad på ett räntefritt konto.",
                "En vattentank töms med exakt 15 liter vatten i minuten.",
                "En solros växer i genomsnitt 2 cm per dygn.",
                "Priset på en biobiljett höjs med 5 kr varje år.",
            ]
            exponentiella = [
                "Värdet på en moped minskar med 15 % varje år.",
                "Antalet bakterier i en odling fördubblas varje timme.",
                "Ett radioaktivt ämne halveras i massa var sjätte månad.",
                "Du sätter in pengar på en fond som växer med 6 % i genomsnitt per år.",
                "En kaninpopulation blir tre gånger så stor varje år.",
                "Ett isberg förlorar en tiondel av sin volym varje vecka.",
            ]
            typ_A = random.choice(["linjar", "exponentiell"])
            text_A = random.choice(linjara) if typ_A == "linjar" else random.choice(exponentiella)
            typ_B = random.choice(["linjar", "exponentiell"])
            while True:
                text_B = random.choice(linjara) if typ_B == "linjar" else random.choice(exponentiella)
                if text_A != text_B:
                    break
            info = f"<b>Händelse A:</b> {text_A}<br><br><b>Händelse B:</b> {text_B}"
            if typ_A == "exponentiell" and typ_B == "linjar":
                ratt = "Bara händelse A"
            elif typ_A == "linjar" and typ_B == "exponentiell":
                ratt = "Bara händelse B"
            elif typ_A == "exponentiell" and typ_B == "exponentiell":
                ratt = "Båda händelserna"
            else:
                ratt = "Ingen av händelserna"
            alts = ["Bara händelse A", "Bara händelse B", "Båda händelserna", "Ingen av händelserna"]
            beskriv_A = (
                "exponentiell (förändras med samma procent/faktor varje steg)"
                if typ_A == "exponentiell"
                else "linjär (förändras med samma fasta belopp/antal varje steg)"
            )
            beskriv_B = (
                "exponentiell (förändras med samma procent/faktor varje steg)"
                if typ_B == "exponentiell"
                else "linjär (förändras med samma fasta belopp/antal varje steg)"
            )
            forklaring = (
                f"Händelse A är {beskriv_A}. Händelse B är {beskriv_B}. "
                f"Rätt svar är därför: {ratt}."
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga="Vilken eller vilka av händelserna beskriver en exponentiell förändring?",
                ratt_svar=ratt,
                alternativ=alts,
                input_typ="radio",
                svarstyp="string",
                undertext="Lös uppgiften med huvudräkning (utan miniräknare).",
                losningsforslag=forklaring,
            )
        elif typ == "lon_och_ob":
            namn = random.choice(namn_lista)
            arbetsplats = random.choice(["ett kafé", "en mataffär", "ett lager", "en restaurang"])
            grundlon = random.randint(50, 75) * 2
            ob_lon = grundlon * 3 // 2
            vardag_tim = random.randint(10, 20)
            helg_tim = random.randint(5, 12)
            skatt_procent = random.choice([25, 30, 32, 35])
            brutto_vardag = grundlon * vardag_tim
            brutto_helg = ob_lon * helg_tim
            brutto_total = brutto_vardag + brutto_helg
            netto_exakt = Decimal(brutto_total) * (Decimal(100 - skatt_procent) / Decimal(100))
            netto = int(netto_exakt.quantize(Decimal("1"), rounding=ROUND_HALF_UP))
            kvar_faktor = _fmt_tal(Decimal(100 - skatt_procent) / Decimal(100))
            info = (
                f"{namn} jobbar extra på {arbetsplats}. Hen har en grundlön på {grundlon}\xa0kr/h. "
                f"På söndagar får hen dessutom 50\xa0% i OB-tillägg.<br><br>"
                f"Förra månaden jobbade {namn} {vardag_tim}\xa0timmar på vanliga vardagar och "
                f"{helg_tim}\xa0timmar på söndagar. Kommunalskatten dras med {skatt_procent}\xa0%."
            )
            forklaring = (
                f"Söndagslön med 50\xa0% OB: {grundlon} · 1,5 = {ob_lon} kr/h. "
                f"Bruttolön: {vardag_tim} · {grundlon} + {helg_tim} · {ob_lon} = "
                f"{formatera_kr(brutto_vardag)} + {formatera_kr(brutto_helg)} = {formatera_kr(brutto_total)} kr. "
                f"Efter {skatt_procent}\xa0% skatt behåller hen {100 - skatt_procent}\xa0%: "
                f"{formatera_kr(brutto_total)} · {kvar_faktor} = {_fmt_tal(netto_exakt)} kr ≈ {formatera_kr(netto)} kr."
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga=f"Hur mycket pengar fick {namn} totalt behålla efter att skatten dragits? (Svara avrundat till hela kronor)",
                ratt_svar=netto,
                input_typ="text",
                svarstyp="int",
                suffix="kr",
                undertext="Lös uppgiften i flera steg på papper (miniräknare är tillåten).",
                losningsforslag=forklaring,
            )
        elif typ == "monster_kuber_1":
            monster_typ = random.choice([1, 2, 3])
            fig_graf = rita_mönster_kuber(4, monster_typ)
            if monster_typ in (1, 2):
                info = (
                    "Bilden visar ett mönster byggt av vita och grå kuber. "
                    "Under de grå kuberna finns det alltid vita kuber hela vägen ner till botten. "
                    "Kika noga på hur mönstret växer från Figur 1 till Figur 4."
                )
            else:
                info = (
                    "Bilden visar ett mönster byggt av vita och grå kuber i ett enda lager. "
                    "Kika noga på hur mönstret växer från Figur 1 till Figur 4."
                )
            target_fig = random.choice([5, 6, 7])
            fraga_fokus = random.choice(["vita", "grå", "totala"])
            if monster_typ == 1:
                vita = target_fig ** 2
                gra = target_fig * (target_fig - 1) // 2
                tot = vita + gra
                beskriv_vita = f"Antalet vita kuber i figur n är n² (1, 4, 9, 16, ...). I Figur {target_fig} blir det {target_fig}² = {vita}."
                beskriv_gra = f"Antalet grå kuber i figur n är 0, 1, 3, 6, ... alltså n(n - 1)/2. I Figur {target_fig} blir det {target_fig} · {target_fig - 1} / 2 = {gra}."
                beskriv_tot = f"I Figur {target_fig} finns {target_fig}² = {vita} vita och {target_fig} · {target_fig - 1} / 2 = {gra} grå kuber, totalt {vita} + {gra} = {tot}."
            elif monster_typ == 2:
                vita = (target_fig + 1) ** 2
                gra = target_fig ** 2
                tot = vita + gra
                beskriv_vita = f"Antalet vita kuber i figur n är (n + 1)² (4, 9, 16, 25, ...). I Figur {target_fig} blir det ({target_fig} + 1)² = {vita}."
                beskriv_gra = f"Antalet grå kuber i figur n är n² (1, 4, 9, 16, ...). I Figur {target_fig} blir det {target_fig}² = {gra}."
                beskriv_tot = f"I Figur {target_fig} finns ({target_fig} + 1)² = {vita} vita och {target_fig}² = {gra} grå kuber, totalt {vita} + {gra} = {tot}."
            else:  # typ 3
                tot = target_fig ** 2
                vita = target_fig * (target_fig + 1) // 2
                gra = target_fig * (target_fig - 1) // 2
                beskriv_vita = f"Antalet vita kuber i figur n är 1, 3, 6, 10, ... alltså n(n + 1)/2. I Figur {target_fig} blir det {target_fig} · {target_fig + 1} / 2 = {vita}."
                beskriv_gra = f"Antalet grå kuber i figur n är 0, 1, 3, 6, ... alltså n(n - 1)/2. I Figur {target_fig} blir det {target_fig} · {target_fig - 1} / 2 = {gra}."
                beskriv_tot = f"Hela figuren bildar en kvadrat med sidan n, alltså n² kuber. I Figur {target_fig} blir det {target_fig}² = {tot}."
            if fraga_fokus == "vita":
                svar = vita
                fraga = f"Hur många VITA kuber kommer det att finnas i Figur {target_fig}?"
                forklaring = beskriv_vita
            elif fraga_fokus == "grå":
                svar = gra
                fraga = f"Hur många GRÅ kuber kommer det att finnas i Figur {target_fig}?"
                forklaring = beskriv_gra
            else:
                svar = tot
                fraga = f"Hur många kuber kommer det att finnas TOTALT i Figur {target_fig}?"
                forklaring = beskriv_tot
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                plotly_fig=fig_graf,
                fraga=fraga,
                ratt_svar=svar,
                input_typ="text",
                svarstyp="int",
                undertext="Lös uppgiften på papper (utan miniräknare). Ett tips är att skriva upp en tabell.",
                losningsforslag=forklaring,
            )
        elif typ == "hyra_fordon":
            namn = random.choice(namn_lista)
            fordon = random.choice(["bil", "minibuss", "skåpbil", "husbil"])
            start = random.randint(3, 10) * 100
            mil_kost = random.randint(2, 6) * 10
            ratt = f"y = {mil_kost}x + {start}"
            alt1 = f"y = {start}x + {mil_kost}"
            alt2 = f"y = {mil_kost} + x + {start}"
            alt3 = f"y = {mil_kost}x + {start}x"
            alts = [f"${ratt}$", f"${alt1}$", f"${alt2}$", f"${alt3}$"]
            random.shuffle(alts)
            info = (
                f"{namn} ska hyra en {fordon}. Startavgiften är {formatera_kr(start)}\xa0kr. "
                f"Dessutom kostar det {mil_kost}\xa0kr för varje mil hen kör."
            )
            forklaring = (
                f"Den rörliga kostnaden för x mil är {mil_kost}x kr och den fasta startavgiften är "
                f"{formatera_kr(start)} kr. Totala kostnaden blir y = {mil_kost}x + {start}."
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga="Vilken formel beskriver den totala kostnaden y kr för x mil som körs?",
                ratt_svar=f"${ratt}$",
                alternativ=alts,
                input_typ="radio",
                svarstyp="string",
                undertext="Lös uppgiften med huvudräkning (utan miniräknare).",
                losningsforslag=forklaring,
            )
        elif typ == "vardeminskning":
            fordon = random.choice(["bil", "båt", "husvagn", "traktor", "motorcykel"])
            pris = random.randint(15, 60) * 10000
            procent = random.randint(10, 25)
            ff = round((100 - procent) / 100.0, 2)
            ff_str = _fmt_tal(ff)
            info = (
                f"En {fordon} kostar {formatera_kr(pris)}\xa0kr i inköpspris. "
                f"Värdet minskar med {procent}\xa0% per år."
            )
            forklaring = (
                f"En minskning med {procent}\xa0% ger förändringsfaktorn 1 - {procent}/100 = {ff_str}. "
                f"Efter x år är värdet {formatera_kr(pris)} · {ff_str}^x."
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga="Skriv ett uttryck som beskriver värdet i kronor x år efter inköp.",
                ratt_svar=f"{pris}*{ff}**x",
                input_typ="text",
                svarstyp="string_math",
                undertext="Ange uttrycket med x som variabel och ^ för upphöjt till, utan mellanslag i talen (t.ex. 250000*0,8^x).\nLös uppgiften med huvudräkning (utan miniräknare).",
                losningsforslag=forklaring,
            )
        elif typ == "pannkakor_proportion":
            kombinationer = [
                (4, 200, 6), (6, 300, 4), (8, 400, 6), (6, 400, 9),
                (10, 500, 15), (4, 200, 10), (6, 150, 10),
            ]
            personer_start, mjol, personer_mal = random.choice(kombinationer)
            svar = int(round((mjol / personer_start) * personer_mal))
            info = f"Ett recept för {personer_start}\xa0portioner kräver {mjol}\xa0gram mjöl."
            if mjol % personer_start == 0:
                per_port = mjol // personer_start
                forklaring = (
                    f"1 portion kräver {mjol} / {personer_start} = {per_port} g mjöl. "
                    f"Till {personer_mal} portioner behövs {personer_mal} · {per_port} = {svar} g."
                )
            else:
                skala = _fmt_tal(Decimal(personer_mal) / Decimal(personer_start))
                forklaring = (
                    f"Antalet portioner ändras med faktorn {personer_mal}/{personer_start} = {skala}. "
                    f"Mjölmängden blir {mjol} · {skala} = {svar} g."
                )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga=f"Hur mycket mjöl krävs om man ska laga {personer_mal}\xa0portioner?",
                ratt_svar=svar,
                input_typ="text",
                svarstyp="int",
                suffix="gram",
                undertext="Lös uppgiften med huvudräkning (utan miniräknare).",
                losningsforslag=forklaring,
            )
        elif typ == "valuta_omvandling":
            namn1, namn2 = random.sample(namn_lista, 2)
            valuta_kombos = [
                ("thailändska baht", "THB", 750, 3000, 500, 2000),
                ("danska kronor", "DKK", 600, 400, 900, 600),
                ("euro", "EUR", 800, 80, 600, 60),
                ("amerikanska dollar", "USD", 1500, 150, 1000, 100),
                ("brittiska pund", "GBP", 1200, 100, 900, 75),
                ("tjeckiska koruna", "CZK", 400, 1000, 600, 1500),
                ("japanska yen", "JPY", 600, 8000, 900, 12000),
            ]
            valuta_namn, valuta_kod, sek_A, val_A, sek_B, val_B = random.choice(valuta_kombos)
            andel = Fraction(sek_B, sek_A)
            info = (
                f"{namn1} växlar {sek_A}\xa0kr till {valuta_namn} ({valuta_kod}) och får "
                f"{formatera_kr(val_A)}\xa0{valuta_kod}.<br><br>"
                f"{namn2} växlar {sek_B}\xa0kr till samma kurs."
            )
            forklaring = (
                f"{namn2} växlar {sek_B}/{sek_A} = {andel.numerator}/{andel.denominator} så mycket som {namn1}. "
                f"{namn2} får då ({andel.numerator}/{andel.denominator}) · {formatera_kr(val_A)} = "
                f"{formatera_kr(val_B)} {valuta_kod}."
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga=f"Hur mycket får {namn2}?",
                ratt_svar=val_B,
                input_typ="text",
                svarstyp="int",
                suffix=valuta_kod,
                undertext="Lös uppgiften med huvudräkning (utan miniräknare).",
                losningsforslag=forklaring,
            )
        elif typ == "jamforpris":
            vara = random.choice(["lösgodis", "kaffebönor", "naturgodis", "teblad", "brända mandlar"])
            combos = [
                (150, 24, 160), (300, 42, 140), (120, 18, 150),
                (250, 35, 140), (400, 36, 90), (200, 17, 85), (150, 21, 140),
            ]
            vikt, pris, kilopris = random.choice(combos)
            vikt_kg = _fmt_tal(Decimal(vikt) / Decimal(1000))
            info = f"En påse med {vara} som väger {vikt}\xa0gram kostar {pris}\xa0kr."
            forklaring = (
                f"{vikt} g = {vikt_kg} kg. Kilopriset blir {pris} / {vikt_kg} = {kilopris} kr/kg."
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga="Vad är priset per kilogram (kg)?",
                ratt_svar=kilopris,
                input_typ="text",
                svarstyp="int",
                suffix="kr/kg",
                undertext="Lös uppgiften med huvudräkning (utan miniräknare).",
                losningsforslag=forklaring,
            )
        elif typ == "enkel_tidszon_resa":
            resmal_lista = [
                {"stad": "London", "bas_tim": 2, "bas_min": 30, "tidsskillnad": -1},
                {"stad": "New York", "bas_tim": 8, "bas_min": 30, "tidsskillnad": -6},
                {"stad": "Tokyo", "bas_tim": 13, "bas_min": 20, "tidsskillnad": 8},
                {"stad": "Bangkok", "bas_tim": 11, "bas_min": 0, "tidsskillnad": 6},
                {"stad": "Dubai", "bas_tim": 6, "bas_min": 10, "tidsskillnad": 3},
            ]
            destination = random.choice(resmal_lista)
            avresa_h = random.randint(6, 22)
            avresa_m = random.choice([0, 10, 20, 30, 40, 50])
            extra_min = random.choice([-20, -10, 0, 10, 20, 30])
            total_restid_m = destination["bas_tim"] * 60 + destination["bas_min"] + extra_min
            restid_h = total_restid_m // 60
            restid_m_rest = total_restid_m % 60
            start_minuter = avresa_h * 60 + avresa_m
            ankomst_svensk_tid = (start_minuter + total_restid_m) % (24 * 60)
            sv_h, sv_m = ankomst_svensk_tid // 60, ankomst_svensk_tid % 60
            ankomst_lokal_tid = (ankomst_svensk_tid + (destination["tidsskillnad"] * 60)) % (24 * 60)
            ankomst_h = ankomst_lokal_tid // 60
            ankomst_m = ankomst_lokal_tid % 60
            avresa_str = f"{avresa_h:02d}:{avresa_m:02d}"
            restid_str = f"{restid_h}h" if restid_m_rest == 0 else f"{restid_h}h {restid_m_rest}min"
            diff_str = f"+{destination['tidsskillnad']}h" if destination["tidsskillnad"] > 0 else f"{destination['tidsskillnad']}h"
            sv_str = f"{sv_h:02d}:{sv_m:02d}"
            svar = f"{ankomst_h:02d}:{ankomst_m:02d}"
            info = f"Du reser från Stockholm kl. {avresa_str} och resan till {destination['stad']} tar {restid_str}."
            fraga = (
                f"Vad är klockan lokalt i {destination['stad']} när du landar om tidsskillnaden "
                f"är {diff_str}? (Svara i formatet HH:MM)"
            )
            forklaring = (
                f"I svensk tid landar du kl. {avresa_str} + {restid_str} = {sv_str}. "
                f"Med tidsskillnaden {diff_str} blir den lokala tiden {svar}."
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga=fraga,
                ratt_svar=svar,
                input_typ="text",
                svarstyp="string",
                undertext="Svara med klockslag i formatet HH:MM (till exempel 08:30 eller 15:00). Lös uppgiften med huvudräkning.",
                losningsforslag=forklaring,
            )
        elif typ == "jamfora_abonnemang":
            R_B = random.choice([30, 40, 50])
            R_A = R_B + random.choice([20, 30, 40])
            visits = random.choice([4, 5, 6, 8, 10])
            F_A = random.choice([100, 150, 200, 250])
            F_B = F_A + visits * (R_A - R_B)
            info = (
                "Du funderar på att skaffa gymkort.<br><br>"
                f"&bull; <b>Gym A</b> tar {F_A}\xa0kr i fast månadsavgift och sedan {R_A}\xa0kr per träningspass.<br>"
                f"&bull; <b>Gym B</b> tar {F_B}\xa0kr i fast månadsavgift och sedan {R_B}\xa0kr per träningspass."
            )
            forklaring = (
                f"Ställ upp ekvationen {F_A} + {R_A}x = {F_B} + {R_B}x. "
                f"Det ger {R_A - R_B}x = {F_B - F_A}, alltså x = {visits} pass."
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga="Vid exakt hur många träningspass under en månad kostar de båda gymmen lika mycket?",
                ratt_svar=visits,
                input_typ="text",
                svarstyp="int",
                suffix="pass",
                undertext="Lös uppgiften på papper (utan miniräknare).",
                losningsforslag=forklaring,
            )
        elif typ == "vattenlackage":
            start_vol = random.randint(10, 50) * 10
            leak = random.randint(2, 8)
            info = (
                f"En vattentunna innehåller från början {start_vol}\xa0liter vatten. "
                f"Det har gått hål i botten och tunnan läcker därefter {leak}\xa0liter per minut."
            )
            forklaring = (
                f"Efter t minuter har {leak}t liter läckt ut. Kvar i tunnan finns {start_vol} - {leak}t liter."
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga="Skriv ett algebraiskt uttryck för volymen vatten (i liter) som finns kvar i tunnan efter t minuter.",
                ratt_svar=f"{start_vol} - {leak}*t",
                input_typ="text",
                svarstyp="string_math",
                undertext="Använd t som variabel. Lös uppgiften med huvudräkning (utan miniräknare).",
                losningsforslag=forklaring,
            )
        elif typ == "upprepad_procent_rea":
            rea1, rea2 = random.choice([
                (20, 10), (20, 20), (20, 25),
                (30, 10), (30, 20),
                (40, 10), (40, 20), (40, 25),
            ])
            ff1 = Decimal(100 - rea1) / Decimal(100)
            ff2 = Decimal(100 - rea2) / Decimal(100)
            ff_tot = ff1 * ff2
            rabatt_total = int((Decimal(1) - ff_tot) * Decimal(100))
            info = (
                f"En klädbutik har en stor utförsäljning med {rea1}\xa0% rabatt på alla varor i butiken. "
                f"Eftersom du är VIP-medlem får du dessutom ytterligare {rea2}\xa0% rabatt i kassan på det redan sänkta priset."
            )
            forklaring = (
                f"Den totala förändringsfaktorn blir {_fmt_tal(ff1)} · {_fmt_tal(ff2)} = {_fmt_tal(ff_tot)}. "
                f"Du betalar alltså {100 - rabatt_total}\xa0% av ursprungspriset, vilket motsvarar {rabatt_total}\xa0% rabatt."
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga="Hur stor blir den TOTALA rabatten i procent från varans ursprungspris?",
                ratt_svar=rabatt_total,
                input_typ="text",
                svarstyp="procent",
                suffix="%",
                undertext="Lös uppgiften med huvudräkning (utan miniräknare).",
                losningsforslag=forklaring,
            )
        elif typ == "enhetsomvandling_regn":
            area = random.choice([50, 100, 150, 200, 500])
            regn = random.choice([2, 5, 8, 10, 12, 15])
            svar = area * regn
            info = (
                f"Ett kraftigt regnoväder drar in och det faller {regn}\xa0mm regn över ett "
                f"platt tak som har arean {area}\xa0m²."
            )
            forklaring = (
                f"1 mm regn på 1 m² motsvarar 1 liter vatten (100 dm² · 0,01 dm = 1 dm³ = 1 liter). "
                f"På {area} m² blir {regn} mm regn därför {area} · {regn} = {formatera_kr(svar)} liter."
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga="Hur många liter vatten har det fallit på taket?",
                ratt_svar=svar,
                input_typ="text",
                svarstyp="int",
                suffix="liter",
                undertext="Tips: 1 liter är detsamma som 1 kubikdecimeter (dm³). Lös uppgiften med huvudräkning.",
                losningsforslag=forklaring,
            )
        elif typ == "formel_kokpunkt":
            fraga_typ = random.choice(["hitta_t", "hitta_h"])
            if fraga_typ == "hitta_t":
                h = random.choice([1500, 3000, 4500, 6000])
                t = int(100 - h / 300)
                info = (
                    "Vattnets kokpunkt <i>t</i> (i °C) beror på höjden över havet <i>h</i> (i meter) "
                    f"enligt formeln:<br><br><b>t = 100 - h/300</b><br><br>"
                    f"Du befinner dig på ett berg på {formatera_kr(h)}\xa0meters höjd."
                )
                forklaring = (
                    f"Sätt in h = {formatera_kr(h)} i formeln: t = 100 - {h}/300 = 100 - {h // 300} = {t} °C."
                )
                return Uppgift(
                    info_box_text=info,
                    info_box_style="blue",
                    fraga="Vid vilken temperatur kokar vattnet där du är?",
                    ratt_svar=t,
                    input_typ="text",
                    svarstyp="int",
                    suffix="°C",
                    undertext="Lös uppgiften med huvudräkning (utan miniräknare).",
                    losningsforslag=forklaring,
                )
            else:
                t = random.choice([80, 85, 90, 95])
                h = (100 - t) * 300
                info = (
                    "Vattnets kokpunkt <i>t</i> (i °C) beror på höjden över havet <i>h</i> (i meter) "
                    f"enligt formeln:<br><br><b>t = 100 - h/300</b><br><br>"
                    f"Du kokar vatten uppe på ett berg och märker att det börjar koka redan vid {t}\xa0°C."
                )
                forklaring = (
                    f"Sätt in t = {t}: {t} = 100 - h/300 ger h/300 = {100 - t}, "
                    f"alltså h = {100 - t} · 300 = {formatera_kr(h)} meter."
                )
                return Uppgift(
                    info_box_text=info,
                    info_box_style="blue",
                    fraga="På ungefär vilken höjd över havet befinner du dig?",
                    ratt_svar=h,
                    input_typ="text",
                    svarstyp="int",
                    suffix="meter",
                    undertext="Lös uppgiften med huvudräkning (utan miniräknare).",
                    losningsforslag=forklaring,
                )
        elif typ == "tumregel":
            scenarier = [
                {
                    "intro": "Enligt en tumregel är kroppens dagliga vätskebehov proportionellt mot kroppsvikten.",
                    "exempel": "En person som väger {x1}\xa0kg behöver {y1}\xa0liter vätska per dygn.",
                    "fraga": "Hur mycket vätska behöver en person som väger {x2}\xa0kg?",
                    "k_val": [0.03, 0.035, 0.04],
                    "x_val": [50, 60, 70, 80, 90],
                    "enhet_x": "kg",
                    "enhet_y": "liter",
                },
                {
                    "intro": "Enligt en tumregel är mängden väggfärg som går åt proportionell mot väggytan.",
                    "exempel": "För att måla {x1}\xa0m² går det åt {y1}\xa0liter färg.",
                    "fraga": "Hur mycket färg behövs för att måla en vägg på {x2}\xa0m²?",
                    "k_val": [0.125, 0.15, 0.2],
                    "x_val": [16, 20, 24, 32, 40, 48],
                    "enhet_x": "m²",
                    "enhet_y": "liter",
                },
                {
                    "intro": "Enligt en tumregel är mängden kaffepulver proportionell mot antalet koppar kaffe.",
                    "exempel": "Till {x1}\xa0koppar går det åt {y1}\xa0g kaffepulver.",
                    "fraga": "Hur mycket kaffepulver behövs till {x2}\xa0koppar?",
                    "k_val": [6, 7.5, 8],
                    "x_val": [8, 10, 12, 16, 20, 24, 30],
                    "enhet_x": "kopp",
                    "enhet_y": "g",
                },
                {
                    "intro": "Enligt en tumregel är effektbehovet för uppvärmning proportionellt mot rummets golvyta.",
                    "exempel": "Ett rum på {x1}\xa0m² kräver ett element på {y1}\xa0W.",
                    "fraga": "Vilken effekt krävs för ett rum på {x2}\xa0m²?",
                    "k_val": [50, 60, 75],
                    "x_val": [10, 12, 16, 20, 24, 28, 30],
                    "enhet_x": "m²",
                    "enhet_y": "W",
                },
                {
                    "intro": "Enligt en tumregel är mängden gräsfrö som behövs proportionell mot gräsmattans yta.",
                    "exempel": "Till {x1}\xa0m² gräsmatta går det åt {y1}\xa0kg gräsfrö.",
                    "fraga": "Hur mycket gräsfrö behövs till {x2}\xa0m²?",
                    "k_val": [0.025, 0.03, 0.035, 0.04],
                    "x_val": [40, 50, 60, 80, 100, 120],
                    "enhet_x": "m²",
                    "enhet_y": "kg",
                },
            ]
            sc = random.choice(scenarier)
            k = random.choice(sc["k_val"])
            x1, x2 = random.sample(sc["x_val"], 2)
            y1 = round(k * x1, 4)
            y2 = round(k * x2, 4)
            info_text = f"{sc['intro']} {sc['exempel'].format(x1=x1, y1=_fmt_tal(y1))}"
            fraga_text = sc["fraga"].format(x2=x2)
            forklaring = (
                f"Beräkna först mängden per {sc['enhet_x']}: {_fmt_tal(y1)} / {x1} = {_fmt_tal(k)}\xa0{sc['enhet_y']}/{sc['enhet_x']}. "
                f"Multiplicera sedan med {x2}: {_fmt_tal(k)} · {x2} = {_fmt_tal(y2)}\xa0{sc['enhet_y']}."
            )
            return Uppgift(
                info_box_text=info_text,
                info_box_style="blue",
                fraga=fraga_text,
                ratt_svar=y2,
                input_typ="text",
                svarstyp="float",
                suffix=sc["enhet_y"],
                undertext=f"Svara i {sc['enhet_y']} (skriv bara talet, utan enhet). Lös uppgiften på papper.",
                losningsforslag=forklaring,
            )

    else:  # Nivå 2
        typ = random.choice([
            "pizza_brak", "algebraisk_forstaelse", "monster_stickor", "monster_kuber_2",
            "monster_bord_2", "monster_armar_2", "monster_ram_2",
            "monster_rektangel_2", "monster_diagonal_2",
            "tolka_uttryck_rabatt", "tidsvinst_hastighet", "area_uttryck", "medelfart",
            "relativ_procent", "valgorenhet", "omvanda_proportioner", "pizza_area",
            "kakla_rum", "handskakningar", "blanda_saft", "bil_vs_elbil",
        ])

        if typ == "monster_bord_2":
            bord_typ = random.choice(["kvadrat", "sexhorning"])
            fig_graf = rita_monster_bord_stolar(bord_typ, max_fig=3)
            steg = 2 if bord_typ == "kvadrat" else 4
            form_namn = "kvadratiska" if bord_typ == "kvadrat" else "sexkantiga"
            info = (
                f"Bilden visar hur {form_namn} bord ställs ihop till ett långbord med en stol (blå cirkel) "
                "vid varje fri bordskant."
            )
            variant = random.choice(["uttryck", "baklanges", "rimlighet"])
            if variant == "uttryck":
                return Uppgift(
                    info_box_text=info,
                    info_box_style="blue",
                    plotly_fig=fig_graf,
                    fraga="Skriv ett algebraiskt uttryck för antalet stolar som får plats runt n bord.",
                    ratt_svar=f"{steg}*n + 2",
                    input_typ="text",
                    svarstyp="string_math",
                    undertext="Använd n som variabel. Lös uppgiften på papper.",
                    losningsforslag=(
                        f"Varje nytt bord ger {steg} nya platser och det finns alltid 2 ändplatser, "
                        f"vilket ger uttrycket {steg}n + 2."
                    ),
                )
            elif variant == "baklanges":
                n_svar = random.randint(10, 25)
                personer = steg * n_svar + 2
                return Uppgift(
                    info_box_text=info,
                    info_box_style="blue",
                    plotly_fig=fig_graf,
                    fraga=f"Hur många {form_namn} bord måste ställas ihop för att det ska finnas exakt {personer} stolar?",
                    ratt_svar=n_svar,
                    input_typ="text",
                    svarstyp="int",
                    suffix="bord",
                    undertext="Ställ upp en ekvation och lös på papper.",
                    losningsforslag=(
                        f"Antalet stolar för n bord är {steg}n + 2. "
                        f"Ekvationen {steg}n + 2 = {personer} ger {steg}n = {personer - 2}, alltså n = {n_svar} bord."
                    ),
                )
            else:  # rimlighet
                kan_sitta = random.choice([True, False])
                if kan_sitta:
                    n_ex = random.randint(12, 22)
                    antal_stolar = steg * n_ex + 2
                    ratt = f"Ja, eftersom {steg}n + 2 = {antal_stolar} har heltalslösningen n = {n_ex}"
                    alt1 = f"Nej, eftersom {antal_stolar} inte är delbart med {steg}"
                    alt2 = f"Nej, eftersom antalet stolar alltid är ett udda tal"
                    alt3 = f"Ja, det krävs exakt {antal_stolar // steg} bord"
                    forklaring = (
                        f"Ekvationen {steg}n + 2 = {antal_stolar} ger {steg}n = {antal_stolar - 2}, "
                        f"vilket går jämnt ut och ger n = {n_ex} bord."
                    )
                else:
                    antal_stolar = random.choice([35, 43, 51, 57]) if steg == 2 else random.choice([36, 44, 51, 60])
                    ratt = f"Nej, eftersom {steg}n + 2 = {antal_stolar} inte ger ett heltal för n"
                    alt1 = f"Ja, det krävs exakt {antal_stolar // steg} bord"
                    alt2 = f"Ja, eftersom {antal_stolar} är större än 10"
                    alt3 = f"Nej, eftersom det högst får plats 30 stolar"
                    forklaring = (
                        f"Löser vi {steg}n + 2 = {antal_stolar} får vi {steg}n = {antal_stolar - 2}, "
                        f"vilket inte är jämnt delbart med {steg}."
                    )
                alts = [ratt, alt1, alt2, alt3]
                random.shuffle(alts)
                return Uppgift(
                    info_box_text=info,
                    info_box_style="blue",
                    plotly_fig=fig_graf,
                    fraga=f"Kan man ställa ihop ett antal bord så att det blir exakt {antal_stolar} stolar?",
                    ratt_svar=ratt,
                    alternativ=alts,
                    input_typ="radio",
                    svarstyp="string",
                    undertext="Ställ upp formeln för n bord och pröva ekvationen.",
                    losningsforslag=forklaring,
                )

        elif typ == "monster_armar_2":
            arm_typ = random.choice(["kors", "t", "l"])
            fig_graf = rita_monster_armar(arm_typ, max_fig=3)
            steg = {"kors": 4, "t": 3, "l": 2}[arm_typ]
            namn_m = {"kors": "korsmönster", "t": "T-mönster", "l": "L-mönster"}[arm_typ]
            info = f"Bilden visar ett växande {namn_m} med en orange mittruta och {steg} armar."
            variant = random.choice(["uttryck", "baklanges", "rimlighet"])

            if variant == "uttryck":
                return Uppgift(
                    info_box_text=info,
                    info_box_style="blue",
                    plotly_fig=fig_graf,
                    fraga="Skriv ett algebraiskt uttryck för det totala antalet rutor i Figur n.",
                    ratt_svar=f"{steg}*n + 1",
                    input_typ="text",
                    svarstyp="string_math",
                    undertext="Använd n som variabel. Lös uppgiften på papper.",
                    losningsforslag=(
                        f"Varje arm innehåller n rutor och mittrutan är 1 ruta, "
                        f"vilket ger uttrycket {steg}n + 1."
                    ),
                )
            elif variant == "baklanges":
                n_svar = random.randint(12, 28)
                tot_rutor = steg * n_svar + 1
                return Uppgift(
                    info_box_text=info,
                    info_box_style="blue",
                    plotly_fig=fig_graf,
                    fraga=f"Vilket figurnummer har den figur som består av exakt {tot_rutor} rutor?",
                    ratt_svar=n_svar,
                    input_typ="text",
                    svarstyp="int",
                    undertext="Ställ upp en formel för Figur n och lös ekvationen på papper.",
                    losningsforslag=(
                        f"Antalet rutor i Figur n är {steg}n + 1. "
                        f"Ekvationen {steg}n + 1 = {tot_rutor} ger {steg}n = {tot_rutor - 1}, alltså n = {n_svar}."
                    ),
                )
            else:  # rimlighet
                mojlig = random.choice([True, False])
                n_ex = random.randint(14, 24)
                if mojlig:
                    antal_rutor = steg * n_ex + 1
                    ratt = f"Ja, det är Figur {n_ex}"
                    alt1 = f"Nej, eftersom {antal_rutor} inte är delbart med {steg}"
                    alt2 = f"Ja, det är Figur {n_ex + 1}"
                    alt3 = f"Nej, mönstret hoppar över talet {antal_rutor}"
                    forklaring = (
                        f"Ekvationen {steg}n + 1 = {antal_rutor} ger {steg}n = {antal_rutor - 1}, "
                        f"vilket ger heltalet n = {n_ex}."
                    )
                else:
                    antal_rutor = steg * n_ex + 2
                    ratt = f"Nej, eftersom {antal_rutor} - 1 = {antal_rutor - 1} inte är delbart med {steg}"
                    alt1 = f"Ja, det är Figur {n_ex}"
                    alt2 = f"Ja, det är Figur {n_ex + 1}"
                    alt3 = f"Ja, eftersom {antal_rutor} är större än Figur 3"
                    forklaring = (
                        f"Om {steg}n + 1 = {antal_rutor} måste {steg}n = {antal_rutor - 1}, "
                        f"men {antal_rutor - 1} går inte jämnt ut vid division med {steg}."
                    )
                alts = [ratt, alt1, alt2, alt3]
                random.shuffle(alts)
                return Uppgift(
                    info_box_text=info,
                    info_box_style="blue",
                    plotly_fig=fig_graf,
                    fraga=f"Finns det någon figur i mönstret som består av exakt {antal_rutor} rutor?",
                    ratt_svar=ratt,
                    alternativ=alts,
                    input_typ="radio",
                    svarstyp="string",
                    undertext="Pröva om ekvationen för Figur n ger ett heltal.",
                    losningsforslag=forklaring,
                )

        elif typ == "monster_ram_2":
            fig_graf = rita_monster_rutnat("ram", max_fig=3)
            info = (
                "Bilden visar en kvadratisk gräsmatta (gröna rutor) med sidan <i>n</i> som ramas in av "
                "en en ruta bred bård av stenplattor (grå rutor)."
            )
            variant = random.choice(["uttryck", "baklanges", "tolka_uttryck"])

            if variant == "uttryck":
                return Uppgift(
                    info_box_text=info,
                    info_box_style="blue",
                    plotly_fig=fig_graf,
                    fraga="Skriv ett algebraiskt uttryck för antalet grå stenplattor i Figur n.",
                    ratt_svar="4*n + 4",
                    input_typ="text",
                    svarstyp="string_math",
                    undertext="Använd n som variabel (t.ex. 4n + 4 eller 4(n + 1)). Lös på papper.",
                    losningsforslag=(
                        "Runt gräsmattan ligger n plattor längs vardera av de 4 sidorna plus 4 hörnplattor, "
                        "vilket ger uttrycket 4n + 4 (eller 4(n + 1))."
                    ),
                )
            elif variant == "baklanges":
                n_svar = random.randint(8, 22)
                plattor = 4 * n_svar + 4
                return Uppgift(
                    info_box_text=info,
                    info_box_style="blue",
                    plotly_fig=fig_graf,
                    fraga=f"Vilket figurnummer har exakt {plattor} grå stenplattor?",
                    ratt_svar=n_svar,
                    input_typ="text",
                    svarstyp="int",
                    undertext="Ställ upp en ekvation och lös på papper.",
                    losningsforslag=(
                        f"Antalet stenplattor i Figur n är 4n + 4. "
                        f"Ekvationen 4n + 4 = {plattor} ger 4n = {plattor - 4}, alltså n = {n_svar}."
                    ),
                )
            else:  # tolka_uttryck
                giltiga = ["4n + 4", "4(n + 1)", "2n + 2(n + 2)", "(n + 2)^2 - n^2"]
                valda_giltiga = random.sample(giltiga, 3)
                felaktigt = random.choice(["4(n + 2)", "4n + 2", "2n + 4", "n^2 + 4"])
                ratt = f"${felaktigt}$"
                alts = [ratt] + [f"${g}$" for g in valda_giltiga]
                random.shuffle(alts)
                return Uppgift(
                    info_box_text=info,
                    info_box_style="blue",
                    plotly_fig=fig_graf,
                    fraga="Vilket av följande uttryck beskriver INTE antalet grå stenplattor i Figur n?",
                    ratt_svar=ratt,
                    alternativ=alts,
                    input_typ="radio",
                    svarstyp="string",
                    undertext="Tips: Testa att sätta in n = 1 eller n = 2 i uttrycken och jämför med bilden.",
                    losningsforslag=(
                        f"Antalet stenplattor i Figur n ges av 4n + 4 (vilket är samma sak som 4(n + 1), "
                        f"2n + 2(n + 2) och (n + 2)² - n²). Uttrycket {felaktigt} stämmer däremot inte."
                    ),
                )

        elif typ == "monster_rektangel_2":
            fig_graf = rita_monster_rutnat("rektangel", max_fig=3)
            info = "Bilden visar ett prickmönster som bildar växande rektanglar (1×2, 2×3, 3×4, ...)."
            if random.choice([True, False]):
                return Uppgift(
                    info_box_text=info,
                    info_box_style="blue",
                    plotly_fig=fig_graf,
                    fraga="Skriv ett algebraiskt uttryck för antalet prickar i Figur n.",
                    ratt_svar="n*(n + 1)",
                    input_typ="text",
                    svarstyp="string_math",
                    undertext="Använd n som variabel (t.ex. n(n + 1) eller n^2 + n). Lös på papper.",
                    losningsforslag=(
                        "Figur n består av n rader med (n + 1) prickar i varje rad, "
                        "vilket ger uttrycket n(n + 1) = n² + n."
                    ),
                )
            else:
                n_svar = random.randint(6, 12)
                prickar = n_svar * (n_svar + 1)
                return Uppgift(
                    info_box_text=info,
                    info_box_style="blue",
                    plotly_fig=fig_graf,
                    fraga=f"Vilket figurnummer har den figur som består av exakt {prickar} prickar?",
                    ratt_svar=n_svar,
                    input_typ="text",
                    svarstyp="int",
                    undertext="Fundera på vilka två på varandra följande heltal som har produkten " + str(prickar) + ".",
                    losningsforslag=(
                        f"Antalet prickar i Figur n är n(n + 1). "
                        f"Eftersom {n_svar} · {n_svar + 1} = {prickar} är det Figur {n_svar}."
                    ),
                )

        elif typ == "monster_diagonal_2":
            fig_graf = rita_monster_rutnat("diagonal", max_fig=3)
            info = (
                "Bilden visar kvadrater med sidan <i>n</i> där ena diagonalen är blåfärgad och "
                "övriga rutor är vita."
            )
            if random.choice([True, False]):
                return Uppgift(
                    info_box_text=info,
                    info_box_style="blue",
                    plotly_fig=fig_graf,
                    fraga="Skriv ett algebraiskt uttryck för antalet VITA rutor i Figur n.",
                    ratt_svar="n**2 - n",
                    input_typ="text",
                    svarstyp="string_math",
                    undertext="Använd n som variabel. Tänk på hela kvadraten minus diagonalen.",
                    losningsforslag=(
                        "Hela kvadraten består av n² rutor och diagonalen består av n blå rutor. "
                        "Antalet vita rutor blir därför n² - n."
                    ),
                )
            else:
                n_svar = random.randint(6, 11)
                vita = n_svar ** 2 - n_svar
                return Uppgift(
                    info_box_text=info,
                    info_box_style="blue",
                    plotly_fig=fig_graf,
                    fraga=f"Vilket figurnummer har den kvadrat som innehåller exakt {vita} VITA rutor?",
                    ratt_svar=n_svar,
                    input_typ="text",
                    svarstyp="int",
                    undertext="Pröva dig fram med kvadrattalen n² och dra bort n.",
                    losningsforslag=(
                        f"Antalet vita rutor är n² - n. "
                        f"För n = {n_svar} blir det {n_svar}² - {n_svar} = {n_svar ** 2} - {n_svar} = {vita}."
                    ),
                )

        elif typ == "bil_vs_elbil":
            namn = random.choice(namn_lista)
            while True:
                bensin_forbrukning = random.choice([Decimal("0.5"), Decimal("0.6"), Decimal("0.7"), Decimal("0.8")])
                bensin_pris = random.choice([18, 19, 20, 21])
                el_forbrukning = random.choice([Decimal("1.5"), Decimal("1.8"), Decimal("2.0"), Decimal("2.2"), Decimal("2.5")])
                el_pris = random.choice([Decimal("1.5"), Decimal("2.0"), Decimal("2.5"), Decimal("3.0")])
                kostnad_bensin_per_mil = bensin_forbrukning * Decimal(bensin_pris)
                kostnad_el_per_mil = el_forbrukning * el_pris
                skillnad_per_mil = kostnad_bensin_per_mil - kostnad_el_per_mil
                if skillnad_per_mil < Decimal("3"):
                    continue
                mil_for_breakeven = random.choice([500, 600, 800, 1000, 1200, 1500, 2000])
                fasta_dec = skillnad_per_mil * Decimal(mil_for_breakeven)
                if fasta_dec == int(fasta_dec) and int(fasta_dec) % 100 == 0 and 3000 <= int(fasta_dec) <= 18000:
                    fasta_kostnader_el_extra = int(fasta_dec)
                    break
            bf_str = f"{bensin_forbrukning:.1f}".replace(".", ",")
            ef_str = f"{el_forbrukning:.1f}".replace(".", ",")
            ep_str = f"{el_pris:.2f}".replace(".", ",")
            info = (
                f"{namn} funderar på att byta sin bensinbil mot en elbil.<br><br>"
                f"&bull; Bensinbilen drar {bf_str}\xa0liter/mil och bensinen kostar {bensin_pris}\xa0kr/liter.<br>"
                f"&bull; Elbilen drar {ef_str}\xa0kWh/mil och elen kostar i snitt {ep_str}\xa0kr/kWh.<br><br>"
                f"Elbilen är dock dyrare i inköp och försäkring, vilket ger en extra fast kostnad på "
                f"{formatera_kr(fasta_kostnader_el_extra)}\xa0kr om året jämfört med bensinbilen."
            )
            forklaring = (
                f"Bensinbilen kostar {bf_str} · {bensin_pris} = {_fmt_tal(kostnad_bensin_per_mil)} kr/mil. "
                f"Elbilen kostar {ef_str} · {ep_str} = {_fmt_tal(kostnad_el_per_mil)} kr/mil. "
                f"Skillnaden per mil är {_fmt_tal(skillnad_per_mil)} kr/mil. "
                f"Ekvationen {_fmt_tal(skillnad_per_mil)}x = {formatera_kr(fasta_kostnader_el_extra)} "
                f"ger x = {formatera_kr(mil_for_breakeven)} mil."
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga="Vid exakt hur många körda mil per år blir de båda bilarna lika dyra totalt sett?",
                ratt_svar=mil_for_breakeven,
                input_typ="text",
                svarstyp="int",
                suffix="mil",
                undertext="Ställ upp en ekvation och lös på papper (miniräknare är tillåten).",
                losningsforslag=forklaring,
            )
        elif typ == "blanda_saft":
            while True:
                vol1 = random.choice([1, 2, 3])
                halt1 = random.choice([10, 15, 20])
                vol2 = random.choice([2, 3, 4, 5])
                halt2 = random.choice([25, 30, 40])
                if vol1 == vol2:
                    continue
                socker_total = (vol1 * halt1) + (vol2 * halt2)
                vol_total = vol1 + vol2
                if socker_total % vol_total == 0:
                    ny_halt = socker_total // vol_total
                    break
            s1 = Decimal(vol1 * halt1) / Decimal(100)
            s2 = Decimal(vol2 * halt2) / Decimal(100)
            s_tot = s1 + s2
            info = (
                f"Du har {vol1}\xa0liter saft som har en sockerhalt på {halt1}\xa0%. "
                f"Du häller därefter i {vol2}\xa0liter av en annan saft som har sockerhalten {halt2}\xa0%."
            )
            forklaring = (
                f"Mängd rent socker: {vol1} · {_fmt_tal(Decimal(halt1) / Decimal(100))} + "
                f"{vol2} · {_fmt_tal(Decimal(halt2) / Decimal(100))} = {_fmt_tal(s1)} + {_fmt_tal(s2)} = {_fmt_tal(s_tot)} liter. "
                f"Total volym är {vol1} + {vol2} = {vol_total} liter. "
                f"Ny sockerhalt: {_fmt_tal(s_tot)} / {vol_total} = {ny_halt}\xa0%."
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga="Vilken sockerhalt (i procent) får den nya, färdiga blandningen?",
                ratt_svar=ny_halt,
                input_typ="text",
                svarstyp="procent",
                suffix="%",
                undertext="Tips: Räkna ut hur mycket rent socker som finns totalt först. Lös på papper.",
                losningsforslag=forklaring,
            )
        elif typ == "handskakningar":
            n = random.randint(6, 12)
            svar = n * (n - 1) // 2
            scenario_typ = random.choice(["sport", "fest"])
            if scenario_typ == "sport":
                sport, deltagare = random.choice([
                    ("innebandyserie", "lag"),
                    ("fotbollsturnering", "lag"),
                    ("schackturnering", "spelare"),
                ])
                info = f"I en {sport} med {n}\xa0{deltagare} ska alla möta varandra exakt en gång."
                fraga = "Hur många matcher spelas det totalt i turneringen?"
                forklaring = (
                    f"Var och en av de {n} möter {n - 1} andra, vilket ger {n} · {n - 1} = {n * (n - 1)}. "
                    f"Eftersom varje match då räknats två gånger delar vi med 2: {n * (n - 1)} / 2 = {svar} matcher."
                )
            else:
                info = (
                    f"På ett affärsmöte deltar {n}\xa0personer. Innan mötet börjar hälsar alla på varandra "
                    f"genom att skaka hand med alla andra exakt en gång."
                )
                fraga = "Hur många handskakningar blir det totalt?"
                forklaring = (
                    f"Var och en av de {n} personerna skakar hand med {n - 1} andra: {n} · {n - 1} = {n * (n - 1)}. "
                    f"Eftersom varje handskakning räknats två gånger delar vi med 2: {n * (n - 1)} / 2 = {svar} handskakningar."
                )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga=fraga,
                ratt_svar=svar,
                input_typ="text",
                svarstyp="int",
                undertext="Börja gärna med att rita upp hur det fungerar för 3 eller 4 personer. Lös på papper.",
                losningsforslag=forklaring,
            )
        elif typ == "kakla_rum":
            giltiga = [
                (l, b, s)
                for l in [2.4, 3.0, 3.6, 4.2]
                for b in [2.0, 2.4, 2.5, 3.0]
                for s in [10, 20, 30]
                if round(l * 100) % s == 0 and round(b * 100) % s == 0
            ]
            langd, bredd, sida_cm = random.choice(giltiga)
            l_cm = round(langd * 100)
            b_cm = round(bredd * 100)
            plattor_l = l_cm // sida_cm
            plattor_b = b_cm // sida_cm
            antal_plattor = plattor_l * plattor_b
            info = (
                f"Ett badrumsgolv är rektangulärt och har måtten {str(langd).replace('.', ',')}\xa0meter "
                f"gånger {str(bredd).replace('.', ',')}\xa0meter.<br><br>"
                f"Golvet ska täckas med kvadratiska kakelplattor som är {sida_cm}\xa0cm × {sida_cm}\xa0cm."
            )
            forklaring = (
                f"Omvandla golvets mått till cm: {l_cm} cm × {b_cm} cm. "
                f"På längden får det plats {l_cm} / {sida_cm} = {plattor_l} plattor och på bredden "
                f"{b_cm} / {sida_cm} = {plattor_b} plattor. Totalt går det åt {plattor_l} · {plattor_b} = {antal_plattor} st."
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga="Hur många kakelplattor går det åt (om vi bortser från fogar och spill)?",
                ratt_svar=antal_plattor,
                input_typ="text",
                svarstyp="int",
                suffix="st",
                undertext="Håll tungan rätt i mun när du omvandlar mellan längdenheter och areaenheter! Lös på papper.",
                losningsforslag=forklaring,
            )
        elif typ == "pizza_area":
            d_liten = random.choice([20, 25])
            d_stor = d_liten * 2
            info = (
                f"Pizzeria Napoli säljer små pizzor med diametern {d_liten}\xa0cm och stora familjepizzor "
                f"med diametern {d_stor}\xa0cm. Tjockleken är densamma."
            )
            ratt = "Familjepizzan är exakt lika stor som FYRA små pizzor tillsammans."
            alts = [
                ratt,
                "Familjepizzan är exakt lika stor som TVÅ små pizzor tillsammans.",
                "Familjepizzan är exakt lika stor som TRE små pizzor tillsammans.",
                "Det går inte att jämföra arean utan att veta pizzans radie.",
            ]
            random.shuffle(alts)
            forklaring = (
                f"När diametern (och radien) fördubblas är längdskalan 2:1. "
                f"Areaskalan blir då 2²:1² = 4:1, så familjepizzan har exakt fyra gånger så stor area."
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga="Vilket av följande påståenden om pizzornas storlek (area) är matematiskt korrekt?",
                ratt_svar=ratt,
                alternativ=alts,
                input_typ="radio",
                svarstyp="string",
                undertext="Lös uppgiften med huvudräkning (utan miniräknare).",
                losningsforslag=forklaring,
            )
        elif typ == "omvanda_proportioner":
            n_start = random.choice([4, 6])
            dagar_start = random.choice([6, 8, 12])
            arbetsdagar = n_start * dagar_start
            kandidater = [n for n in range(2, n_start) if arbetsdagar % n == 0]
            n_ny = random.choice(kandidater)
            dagar_ny = arbetsdagar // n_ny
            yrke, jobb = random.choice([
                ("målare", "måla om en skola"),
                ("snickare", "bygga ett garage"),
                ("programmerare", "utveckla en app"),
            ])
            info = (
                f"{n_start} stycken {yrke} behöver arbeta i {dagar_start}\xa0dagar för att {jobb}.<br><br>"
                f"Inför ett exakt likadant jobb nästa månad blir några sjuka, så de är bara {n_ny} stycken {yrke} "
                f"som kan arbeta. De jobbar i samma tempo som tidigare."
            )
            forklaring = (
                f"Totalt kräver jobbet {n_start} · {dagar_start} = {arbetsdagar} arbetsdagar (persondagar). "
                f"När {n_ny} {yrke} delar på jobbet tar det {arbetsdagar} / {n_ny} = {dagar_ny} dagar."
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga="Hur många dagar tar det för den mindre gruppen att göra klart jobbet?",
                ratt_svar=dagar_ny,
                input_typ="text",
                svarstyp="int",
                suffix="dagar",
                undertext="Lös uppgiften på papper. Tänk på vad som händer med tiden när antalet personer minskar.",
                losningsforslag=forklaring,
            )
        elif typ == "monster_kuber_2":
            monster_typ = random.choice([1, 2, 3])
            fig_graf = rita_mönster_kuber(4, monster_typ)
            if monster_typ in (1, 2):
                info = (
                    "Bilden visar ett mönster byggt av vita och grå kuber. "
                    "Under de grå kuberna finns det alltid vita kuber hela vägen ner till botten. "
                    "Kika noga på hur mönstret växer från Figur 1 till Figur 4."
                )
            else:
                info = (
                    "Bilden visar ett mönster byggt av vita och grå kuber i ett enda lager. "
                    "Kika noga på hur mönstret växer från Figur 1 till Figur 4."
                )
            fraga_fokus = random.choice(["vita", "grå", "totala"])
            if monster_typ == 1:
                formel_vita = "n**2"
                formel_gra = r"\frac{n(n-1)}{2}"
                formel_tot = r"n^2 + \frac{n(n-1)}{2}"
            elif monster_typ == 2:
                formel_vita = "(n+1)**2"
                formel_gra = "n**2"
                formel_tot = "(n+1)^2 + n^2"
            else:  # typ 3
                formel_tot = "n**2"
                formel_vita = r"\frac{n(n+1)}{2}"
                formel_gra = r"\frac{n(n-1)}{2}"
            if fraga_fokus == "vita":
                if monster_typ == 1:
                    return Uppgift(
                        info_box_text=info,
                        info_box_style="blue",
                        plotly_fig=fig_graf,
                        fraga="Skriv ett algebraiskt uttryck för antalet VITA kuber i figur n.",
                        ratt_svar=formel_vita,
                        input_typ="text",
                        svarstyp="string_math",
                        undertext="Använd n som variabel. Lös uppgiften på papper.",
                        losningsforslag="Bottenlagret består av en kvadrat med n · n vita kuber, alltså n².",
                    )
                elif monster_typ == 2:
                    return Uppgift(
                        info_box_text=info,
                        info_box_style="blue",
                        plotly_fig=fig_graf,
                        fraga="Skriv ett algebraiskt uttryck för antalet VITA kuber i figur n.",
                        ratt_svar=formel_vita,
                        input_typ="text",
                        svarstyp="string_math",
                        undertext="Använd n som variabel (t.ex. (n+2)^2). Lös uppgiften på papper.",
                        losningsforslag="Bottenlagret har sidan n + 1 (4, 9, 16, 25 vita kuber), vilket ger uttrycket (n + 1)².",
                    )
                else:
                    ratt = formel_vita
                    alts = [f"${ratt}$", r"$\frac{n(n-1)}{2}$", r"$\frac{{n}^{2}}{2}$", r"${n}^{2}+1$"]
                    random.shuffle(alts)
                    return Uppgift(
                        info_box_text=info,
                        info_box_style="blue",
                        plotly_fig=fig_graf,
                        fraga="Vilket uttryck beskriver antalet VITA kuber i figur n?",
                        ratt_svar=f"${ratt}$",
                        alternativ=alts,
                        input_typ="radio",
                        svarstyp="string",
                        undertext="Börja gärna med att ställa upp tabellvärden på ett papper.",
                        losningsforslag="Antalet vita kuber är 1, 3, 6, 10, ... (triangeltalen), som ges av formeln n(n + 1)/2.",
                    )
            elif fraga_fokus == "grå":
                if monster_typ == 2:
                    return Uppgift(
                        info_box_text=info,
                        info_box_style="blue",
                        plotly_fig=fig_graf,
                        fraga="Skriv ett algebraiskt uttryck för antalet GRÅ kuber i figur n.",
                        ratt_svar=formel_gra,
                        input_typ="text",
                        svarstyp="string_math",
                        undertext="Använd n som variabel. Lös uppgiften på papper.",
                        losningsforslag="Det övre lagret bildar en kvadrat med n · n grå kuber (1, 4, 9, 16), alltså n².",
                    )
                else:
                    ratt = formel_gra
                    alts = [f"${ratt}$", r"$\frac{n(n+1)}{2}$", r"$\frac{{n}^{2}}{2}$", r"${n}^{2}-1$"]
                    random.shuffle(alts)
                    return Uppgift(
                        info_box_text=info,
                        info_box_style="blue",
                        plotly_fig=fig_graf,
                        fraga="Vilket uttryck beskriver antalet GRÅ kuber i figur n?",
                        ratt_svar=f"${ratt}$",
                        alternativ=alts,
                        input_typ="radio",
                        svarstyp="string",
                        undertext="Börja gärna med att ställa upp tabellvärden på ett papper.",
                        losningsforslag="Antalet grå kuber är 0, 1, 3, 6, ... vilket beskrivs av formeln n(n - 1)/2.",
                    )
            else:  # totala
                if monster_typ == 3:
                    return Uppgift(
                        info_box_text=info,
                        info_box_style="blue",
                        plotly_fig=fig_graf,
                        fraga="Skriv ett algebraiskt uttryck för antalet kuber TOTALT i figur n.",
                        ratt_svar=formel_tot,
                        input_typ="text",
                        svarstyp="string_math",
                        undertext="Använd n som variabel. Lös uppgiften på papper.",
                        losningsforslag="Tillsammans bildar de vita och grå kuberna en kvadrat med sidan n, alltså n² kuber.",
                    )
                elif monster_typ == 1:
                    ratt = formel_tot
                    d1 = r"n^2 + \frac{n(n+1)}{2}"
                    d2 = "n^2 + n - 1"
                    d3 = "2n^2 - n"
                    alts = [f"${ratt}$", f"${d1}$", f"${d2}$", f"${d3}$"]
                    random.shuffle(alts)
                    return Uppgift(
                        info_box_text=info,
                        info_box_style="blue",
                        plotly_fig=fig_graf,
                        fraga="Vilket uttryck beskriver antalet kuber TOTALT i figur n?",
                        ratt_svar=f"${ratt}$",
                        alternativ=alts,
                        input_typ="radio",
                        svarstyp="string",
                        undertext="Börja gärna med att räkna ut antalet vita och grå kuber var för sig.",
                        losningsforslag="Det finns n² vita kuber i bottenlagret och n(n - 1)/2 grå kuber ovanpå, totalt n² + n(n - 1)/2.",
                    )
                else:  # monster_typ == 2
                    ratt = formel_tot
                    d1 = "(n+1)^2 + (n-1)^2"
                    d2 = "n^2 + n + 1"
                    d3 = "2(n+1)^2"
                    alts = [f"${ratt}$", f"${d1}$", f"${d2}$", f"${d3}$"]
                    random.shuffle(alts)
                    return Uppgift(
                        info_box_text=info,
                        info_box_style="blue",
                        plotly_fig=fig_graf,
                        fraga="Vilket uttryck beskriver antalet kuber TOTALT i figur n?",
                        ratt_svar=f"${ratt}$",
                        alternativ=alts,
                        input_typ="radio",
                        svarstyp="string",
                        undertext="Börja gärna med att räkna ut antalet vita och grå kuber var för sig.",
                        losningsforslag="Det finns (n + 1)² vita kuber i bottenlagret och n² grå kuber i övre lagret, totalt (n + 1)² + n².",
                    )
        elif typ == "pizza_brak":
            namn1, namn2, namn3 = random.sample(namn_lista, 3)
            kombos = [
                (Fraction(1, 3), Fraction(1, 4), 12),
                (Fraction(1, 3), Fraction(1, 4), 24),
                (Fraction(1, 2), Fraction(1, 3), 12),
                (Fraction(1, 2), Fraction(1, 3), 18),
                (Fraction(1, 2), Fraction(1, 5), 20),
                (Fraction(2, 5), Fraction(1, 4), 20),
                (Fraction(1, 4), Fraction(1, 6), 12),
            ]
            f1, f2, total_bitar = random.choice(kombos)
            rest_andel = 1 - (f1 + f2)
            rest_bitar = int(rest_andel * total_bitar)
            info = (
                f"{namn1}, {namn2} och {namn3} delar på en stor pizza.<br><br>"
                f"{namn1} äter {f1.numerator}/{f1.denominator} av pizzan och {namn2} äter "
                f"{f2.numerator}/{f2.denominator} av pizzan. "
                f"{namn3} äter upp de sista {rest_bitar}\xa0bitarna som är kvar."
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga="Hur många lika stora bitar var hela pizzan uppdelad i från början?",
                ratt_svar=total_bitar,
                input_typ="text",
                svarstyp="int",
                suffix="bitar",
                undertext="Beräkna först hur stor andel (i bråkform) av pizzan som blev kvar till den tredje personen. Lös på papper.",
                losningsforslag=(
                    f"Tillsammans äter de två första {f1} + {f2} = {f1 + f2} av pizzan. "
                    f"Kvar är {rest_andel}, vilket motsvarar {rest_bitar} bitar. "
                    f"Hela pizzan är då {rest_bitar} / ({rest_andel}) = {total_bitar} bitar."
                ),
            )
        elif typ == "algebraisk_forstaelse":
            k = random.choice([8, 10, 12, 15, 18, 20])
            m = random.choice([2, 3, 4, 5])
            c = random.choice([4, 6, 7, 10, 12])
            if random.choice([True, False]):
                svar = m * k + c
                uttryck = f"{m}a + {m}b + {c}"
                forklaring = f"Bryt ut {m}: {m}(a + b) + {c} = {m} · {k} + {c} = {svar}."
            else:
                svar = m * k - c
                uttryck = f"{m}a + {m}b - {c}"
                forklaring = f"Bryt ut {m}: {m}(a + b) - {c} = {m} · {k} - {c} = {svar}."
            info = f"För två okända tal <i>a</i> och <i>b</i> gäller sambandet:<br><br><b>a + b = {k}</b>"
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga=f"Vad är värdet av uttrycket {uttryck}?",
                ratt_svar=svar,
                input_typ="text",
                svarstyp="int",
                undertext="Du behöver inte veta vad a och b är var för sig. Lös med huvudräkning.",
                losningsforslag=forklaring,
            )
        elif typ == "monster_stickor":
            scenarier = [
                ("triangel", "trianglar i rad", 2, 1),
                ("kvadrat", "kvadrater i rad", 3, 1),
                ("hus", "små hus i rad", 4, 1),
                ("stege", "stegpinnar i en stege", 3, 2),
            ]
            stick_typ, form_namn, steg, start = random.choice(scenarier)
            fig_graf = rita_monster_stickor(stick_typ, max_fig=3)
            f1 = steg * 1 + start
            f2 = steg * 2 + start
            f3 = steg * 3 + start
            info = (
                f"Bilden visar ett mönster av {form_namn} byggt med tändstickor.<br><br>"
                f"&bull; Figur 1 består av {f1}\xa0stickor.<br>"
                f"&bull; Figur 2 består av {f2}\xa0stickor.<br>"
                f"&bull; Figur 3 består av {f3}\xa0stickor."
            )
            if random.choice([True, False]):
                n_svar = random.randint(15, 35)
                tot_stickor = steg * n_svar + start
                return Uppgift(
                    info_box_text=info,
                    info_box_style="blue",
                    plotly_fig=fig_graf,
                    fraga=f"Vilket figurnummer har den figur som består av exakt {tot_stickor}\xa0stickor?",
                    ratt_svar=n_svar,
                    input_typ="text",
                    svarstyp="int",
                    undertext="Ställ upp en formel för figur n och lös ekvationen på papper.",
                    losningsforslag=(
                        f"Antalet stickor i figur n är {steg}n + {start}. "
                        f"Ekvationen {steg}n + {start} = {tot_stickor} ger {steg}n = {tot_stickor - start}, alltså n = {n_svar}."
                    ),
                )
            else:
                return Uppgift(
                    info_box_text=info,
                    info_box_style="blue",
                    plotly_fig=fig_graf,
                    fraga="Skriv ett algebraiskt uttryck för antalet tändstickor i figur n.",
                    ratt_svar=f"{steg}*n + {start}",
                    input_typ="text",
                    svarstyp="string_math",
                    undertext="Använd n som variabel. Lös uppgiften på papper.",
                    losningsforslag=(
                        f"Det tillkommer {steg} stickor för varje ny figur och det finns {start} extra sticka från start, "
                        f"vilket ger uttrycket {steg}n + {start}."
                    ),
                )
        elif typ == "tolka_uttryck_rabatt":
            rabatt_p = random.choice([15, 20, 25, 30])
            ff = round(1 - rabatt_p / 100, 2)
            ff_str = _fmt_tal(ff)
            avdrag = random.choice([50, 100, 150, 200])
            if random.choice([True, False]):
                uttryck = f"{ff_str}x - {avdrag}"
                ratt = f"Priset sänks först med {rabatt_p}\xa0%, och därefter dras {avdrag}\xa0kr av i kassan."
                alt1 = f"Först dras {avdrag}\xa0kr av från priset, och därefter får du {rabatt_p}\xa0% rabatt på resten."
                alt2 = f"Priset sänks först med {100 - rabatt_p}\xa0%, och därefter dras {avdrag}\xa0kr av i kassan."
                alt3 = f"Priset höjs med {rabatt_p}\xa0%, och därefter dras {avdrag}\xa0kr av."
                forklaring = (
                    f"Multiplikation går före subtraktion: först multipliceras x med förändringsfaktorn {ff_str} "
                    f"(vilket motsvarar {rabatt_p}\xa0% rabatt), och sedan subtraheras {avdrag}\xa0kr."
                )
            else:
                uttryck = f"{ff_str}(x - {avdrag})"
                ratt = f"Först dras {avdrag}\xa0kr av från priset, och därefter får du {rabatt_p}\xa0% rabatt på resten."
                alt1 = f"Priset sänks först med {rabatt_p}\xa0%, och därefter dras {avdrag}\xa0kr av i kassan."
                alt2 = f"Först dras {avdrag}\xa0kr av från priset, och därefter får du {100 - rabatt_p}\xa0% rabatt på resten."
                alt3 = f"Priset sänks med {avdrag}\xa0% och multipliceras sedan med {ff_str}."
                forklaring = (
                    f"Parentesen beräknas först: x - {avdrag} betyder att {avdrag}\xa0kr dras av först. "
                    f"Sedan multipliceras resultatet med {ff_str}, vilket motsvarar {rabatt_p}\xa0% rabatt på resten."
                )
            alts = [ratt, alt1, alt2, alt3]
            random.shuffle(alts)
            info = (
                f"En jacka kostar från början <i>x</i>\xa0kr. Under en kampanj kan det nya priset i kronor "
                f"beräknas med uttrycket:<br><br><b>{uttryck}</b>"
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga="Vilken beskrivning i ord stämmer överens med uttrycket?",
                ratt_svar=ratt,
                alternativ=alts,
                input_typ="radio",
                svarstyp="string",
                undertext="Lös uppgiften med huvudräkning (utan miniräknare).",
                losningsforslag=forklaring,
            )
        elif typ == "tidsvinst_hastighet":
            kombos = [
                (120, 80, 100, 18),
                (120, 60, 80, 30),
                (180, 90, 120, 30),
                (60, 60, 80, 15),
                (100, 80, 100, 15),
                (150, 75, 100, 30),
                (90, 60, 90, 30),
                (240, 80, 100, 36),
            ]
            stracka, v1, v2, tidsvinst = random.choice(kombos)
            info = (
                f"En bilresa är {stracka}\xa0km lång. Du jämför hur lång tid resan tar om du håller "
                f"medelfarten {v2}\xa0km/h istället för {v1}\xa0km/h."
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga="Hur många minuter snabbare kommer du fram med den högre hastigheten?",
                ratt_svar=tidsvinst,
                input_typ="text",
                svarstyp="int",
                suffix="minuter",
                undertext="Räkna ut restiden för respektive hastighet och omvandla skillnaden till minuter. Lös på papper.",
                losningsforslag=(
                    f"Vid {v1} km/h tar resan {stracka}/{v1} h = {int(round(stracka / v1 * 60))} min. "
                    f"Vid {v2} km/h tar den {stracka}/{v2} h = {int(round(stracka / v2 * 60))} min. "
                    f"Tidsvinsten är {tidsvinst} minuter."
                ),
            )
        elif typ == "area_uttryck":
            d = random.choice([3, 4, 5, 6, 8])
            if random.choice([True, False]):
                info = f"En rektangel har bredden <i>x</i>\xa0cm. Längden är {d}\xa0cm längre än bredden."
                return Uppgift(
                    info_box_text=info,
                    info_box_style="blue",
                    fraga="Skriv ett algebraiskt uttryck för rektangelns area i cm².",
                    ratt_svar=f"x*(x + {d})",
                    input_typ="text",
                    svarstyp="string_math",
                    undertext="Använd x som variabel (t.ex. x*(x+2) eller x^2+2x). Lös på papper.",
                    losningsforslag=f"Bredden är x och längden är x + {d}. Arean blir x(x + {d}) = x² + {d}x.",
                )
            else:
                k = random.choice([2, 3, 4])
                info = (
                    f"En rektangel har bredden <i>x</i>\xa0cm. Längden är {k} gånger så lång som bredden, "
                    f"plus ytterligare {d}\xa0cm."
                )
                return Uppgift(
                    info_box_text=info,
                    info_box_style="blue",
                    fraga="Skriv ett algebraiskt uttryck för rektangelns area i cm².",
                    ratt_svar=f"x*({k}*x + {d})",
                    input_typ="text",
                    svarstyp="string_math",
                    undertext="Använd x som variabel. Lös på papper.",
                    losningsforslag=f"Bredden är x och längden är {k}x + {d}. Arean blir x({k}x + {d}) = {k}x² + {d}x.",
                )
        elif typ == "medelfart":
            namn = random.choice(namn_lista)
            kombos = [
                (120, 60, 40, 48, "kör bil", "kör"),
                (180, 90, 60, 72, "kör bil", "kör"),
                (60, 30, 20, 24, "cyklar", "cyklar"),
                (60, 60, 30, 40, "kör moped", "kör"),
                (120, 120, 60, 80, "kör bil", "kör"),
                (30, 15, 10, 12, "cyklar", "cyklar"),
            ]
            stracka, v1, v2, medel, fardsatt, verb = random.choice(kombos)
            t1 = stracka // v1
            t2 = stracka // v2
            info = (
                f"{namn} {fardsatt} en sträcka på {stracka}\xa0km med medelfarten {v1}\xa0km/h.<br><br>"
                f"På hemvägen {verb} hen exakt samma sträcka tillbaka, men då med medelfarten {v2}\xa0km/h."
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga="Vad blir medelfarten för hela resan tur och retur?",
                ratt_svar=medel,
                input_typ="text",
                svarstyp="int",
                suffix="km/h",
                undertext="Tips: Medelfarten är totala sträckan delat med totala tiden (inte bara medelvärdet av de två farterna). Lös på papper.",
                losningsforslag=(
                    f"Ditresan tar {stracka}/{v1} = {t1} h och hemresan tar {stracka}/{v2} = {t2} h. "
                    f"Total sträcka är {2 * stracka} km på {t1 + t2} h, vilket ger {2 * stracka}/{t1 + t2} = {medel} km/h."
                ),
            )
        elif typ == "relativ_procent":
            kombos = [
                ("dyrare", 25, "billigare", 20),
                ("dyrare", 100, "billigare", 50),
                ("billigare", 20, "dyrare", 25),
                ("billigare", 50, "dyrare", 100),
                ("billigare", 60, "dyrare", 150),
            ]
            r1, p1, r2, p2 = random.choice(kombos)
            vara = random.choice(["jacka", "cykel", "mobiltelefon", "dator"])
            pris_a = 100 + p1 if r1 == "dyrare" else 100 - p1
            info = f"En {vara} i Butik A är {p1}\xa0% {r1} än exakt samma {vara} i Butik B."
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga=f"Med hur många procent är varan i Butik B {r2} än varan i Butik A?",
                ratt_svar=p2,
                input_typ="text",
                svarstyp="procent",
                suffix="%",
                undertext="Tips: Testa gärna att hitta på ett pris i Butik B (t.ex. 100 kr) och räkna ut priset i Butik A. Lös på papper.",
                losningsforslag=(
                    f"Anta att varan kostar 100 kr i Butik B. Då kostar den {pris_a} kr i Butik A. "
                    f"Skillnaden är {abs(pris_a - 100)} kr, vilket delat med priset i Butik A ({pris_a} kr) "
                    f"ger {abs(pris_a - 100)}/{pris_a} = {p2}\xa0%."
                ),
            )
        elif typ == "valgorenhet":
            tot = random.choice([5000, 8000, 10000, 12000, 15000, 20000])
            omkostnad_proc = random.choice([15, 20, 25, 30])
            mal = int(round(tot * (1 - omkostnad_proc / 100)))
            kvar_proc = 100 - omkostnad_proc
            kvar_faktor = _fmt_tal(Decimal(kvar_proc) / Decimal(100))
            info = (
                f"En förening arrangerar en konsert för välgörenhet. {omkostnad_proc}\xa0% av de totala "
                f"biljettintäkterna går åt till att betala lokal och teknik, medan resten skänks direkt till välgörenhet.<br><br>"
                f"Föreningens mål är att kunna skänka exakt {formatera_kr(mal)}\xa0kr till välgörenhet."
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga="Hur stora måste de totala biljettintäkterna minst vara för att föreningen ska nå sitt mål?",
                ratt_svar=tot,
                input_typ="text",
                svarstyp="int",
                suffix="kr",
                undertext="Tänk på hur många procent av de totala intäkterna som motsvarar det belopp som skänks. Lös på papper.",
                losningsforslag=(
                    f"{kvar_proc}\xa0% av de totala intäkterna motsvarar {formatera_kr(mal)} kr. "
                    f"De totala intäkterna måste då vara {formatera_kr(mal)} / {kvar_faktor} = {formatera_kr(tot)} kr."
                ),
            )
