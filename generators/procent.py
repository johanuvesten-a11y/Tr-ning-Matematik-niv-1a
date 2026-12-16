from decimal import Decimal, ROUND_HALF_UP
import random
from models import Uppgift
from utils import formatera_kr


def _avrunda_heltal(varde):
    """Avrundar enligt svensk skolstandard (0,5 avrundas bort från noll)."""
    return int(Decimal(f"{varde:.10f}").quantize(Decimal("1"), rounding=ROUND_HALF_UP))


def _avrunda(varde, decimaler=1):
    """Avrundar till angivet antal decimaler enligt svensk skolstandard."""
    mall = Decimal("1") if decimaler == 0 else Decimal(f"1e-{decimaler}")
    return float(Decimal(f"{varde:.10f}").quantize(mall, rounding=ROUND_HALF_UP))


def _fmt(varde, decimaler=4):
    """Formaterar tal med svenskt decimalkomma och utan onödiga avslutande nollor."""
    avrundat = round(float(varde), decimaler) + 0.0
    if avrundat.is_integer():
        return str(int(avrundat))
    return f"{avrundat:.{decimaler}f}".rstrip("0").rstrip(".").replace(".", ",")


def _enheter_str(varde):
    """Formaterar procentenhet/procentenheter med korrekt singular/plural."""
    enhet = "procentenhet" if abs(float(varde) - 1.0) < 1e-9 else "procentenheter"
    return f"{_fmt(varde)}\xa0{enhet}"


def skapa_lan_uppgift(niva):
    if niva not in (1, 2):
        raise ValueError(f"Ogiltig nivå: {niva}. Förväntade 1 eller 2.")

    if niva == 1:
        typ = random.choice(['arsranta', 'manadsranta', 'rak_amortering', 'kalkylblad_varde', 'kalkylblad_formel'])
        if typ == 'arsranta':
            kapital = random.choice([15000, 20000, 35000, 50000, 80000, 150000])
            ranta = random.choice([3, 4, 5, 6, 7, 8])
            svar = _avrunda_heltal(kapital * (ranta / 100))
            return Uppgift(
                info_box_text=f"Du lånar {formatera_kr(kapital)}\xa0kr av banken med en årsränta på {ranta}\xa0%.",
                info_box_style="blue",
                fraga="Hur mycket får du betala i ränta under det första året? (Svara i kr)",
                ratt_svar=svar,
                input_typ="text",
                svarstyp="int",
                suffix="kr",
                losningsforslag=(
                    f"Räkna ut {ranta}\xa0% av {formatera_kr(kapital)}\xa0kr: "
                    f"{formatera_kr(kapital)} · {_fmt(ranta / 100)} = {formatera_kr(svar)}\xa0kr."
                ),
            )
        elif typ == 'manadsranta':
            kapital = random.choice([12000, 24000, 36000, 60000, 120000])
            ranta = random.choice([3, 4, 5, 6, 7, 8])
            arsranta_kr = _avrunda_heltal(kapital * (ranta / 100))
            svar = _avrunda_heltal((kapital * (ranta / 100)) / 12)
            return Uppgift(
                info_box_text=f"Du tar ett lån på {formatera_kr(kapital)}\xa0kr. Årsräntan är {ranta}\xa0%.",
                info_box_style="blue",
                fraga="Hur stor blir räntekostnaden för den allra första månaden? (Svara i kr)",
                ratt_svar=svar,
                input_typ="text",
                svarstyp="int",
                suffix="kr",
                losningsforslag=(
                    f"Årsräntan är {formatera_kr(kapital)} · {_fmt(ranta / 100)} = {formatera_kr(arsranta_kr)}\xa0kr. "
                    f"Dela med 12 månader: {formatera_kr(arsranta_kr)} / 12 = {formatera_kr(svar)}\xa0kr."
                ),
            )
        elif typ == 'rak_amortering':
            ar = random.choice([2, 3, 4, 5, 10])
            amort = random.choice([500, 1000, 1500, 2000, 2500])
            kapital = amort * ar * 12
            manader = ar * 12
            return Uppgift(
                info_box_text=f"Du lånar {formatera_kr(kapital)}\xa0kr som ska betalas tillbaka med rak amortering under {ar}\xa0år.",
                info_box_style="blue",
                fraga="Hur mycket ska du amortera varje månad? (Svara i kr)",
                ratt_svar=amort,
                input_typ="text",
                svarstyp="int",
                suffix="kr",
                losningsforslag=(
                    f"Lånet betalas av på {ar} · 12 = {manader}\xa0månader. "
                    f"Amorteringen per månad blir {formatera_kr(kapital)} / {manader} = {formatera_kr(amort)}\xa0kr."
                ),
            )
        elif typ in ['kalkylblad_varde', 'kalkylblad_formel']:
            kapital, ar = random.choice([(60000, 5), (120000, 5), (120000, 10), (240000, 10), (240000, 20)])
            ranta = random.choice([3, 4, 5, 6])
            amort = kapital // (ar * 12)
            manadsranta_kr = _avrunda_heltal(kapital * (ranta / 100) / 12)
            subtyper = ['C2_ranta', 'E2_tot', 'D2_amort', 'tid_manader', 'F2_tid_ar']
            if typ == 'kalkylblad_varde':
                subtyper.remove('F2_tid_ar')
            subtyp = random.choice(subtyper)

            C2_val, D2_val, E2_val, F2_val = "[tom]", "[tom]", "[tom]", str(ar)
            if subtyp == 'C2_ranta':
                D2_val = formatera_kr(amort)
            elif subtyp == 'E2_tot':
                C2_val = formatera_kr(manadsranta_kr)
                D2_val = formatera_kr(amort)
            elif subtyp == 'D2_amort':
                pass
            elif subtyp in ['tid_manader', 'F2_tid_ar']:
                D2_val = formatera_kr(amort)
                F2_val = "[tom]"

            tabell_html = f"""
            <div style="overflow-x: auto; margin-top: 10px; margin-bottom: 20px;">
                <table style="width: 100%; border-collapse: collapse; font-family: sans-serif; font-size: 14px; background-color: white; color: black; border: 1px solid #ccc;">
                    <thead>
                        <tr style="background-color: #f1f3f4; border-bottom: 2px solid #ccc;">
                            <th style="padding: 8px; border: 1px solid #ccc; width: 40px; color: black;"></th>
                            <th style="padding: 8px; border: 1px solid #ccc; text-align: center; color: black;">A</th>
                            <th style="padding: 8px; border: 1px solid #ccc; text-align: center; color: black;">B</th>
                            <th style="padding: 8px; border: 1px solid #ccc; text-align: center; color: black;">C</th>
                            <th style="padding: 8px; border: 1px solid #ccc; text-align: center; color: black;">D</th>
                            <th style="padding: 8px; border: 1px solid #ccc; text-align: center; color: black;">E</th>
                            <th style="padding: 8px; border: 1px solid #ccc; text-align: center; color: black;">F</th>
                        </tr>
                    </thead>
                    <tbody>
                        <tr>
                            <th style="background-color: #f1f3f4; padding: 8px; border: 1px solid #ccc; text-align: center; color: black;">1</th>
                            <td style="padding: 8px; border: 1px solid #ccc; font-weight: bold; text-align: center; color: black;">Lånebelopp</td>
                            <td style="padding: 8px; border: 1px solid #ccc; font-weight: bold; text-align: center; color: black;">Räntesats</td>
                            <td style="padding: 8px; border: 1px solid #ccc; font-weight: bold; text-align: center; color: black;">Räntekostnad<br>/mån</td>
                            <td style="padding: 8px; border: 1px solid #ccc; font-weight: bold; text-align: center; color: black;">Amortering<br>/mån</td>
                            <td style="padding: 8px; border: 1px solid #ccc; font-weight: bold; text-align: center; color: black;">Månads-<br>kostnad</td>
                            <td style="padding: 8px; border: 1px solid #ccc; font-weight: bold; text-align: center; color: black;">Återbet.tid<br>(år)</td>
                        </tr>
                        <tr>
                            <th style="background-color: #f1f3f4; padding: 8px; border: 1px solid #ccc; text-align: center; color: black;">2</th>
                            <td style="padding: 8px; border: 1px solid #ccc; text-align: center; color: black;">{formatera_kr(kapital)}</td>
                            <td style="padding: 8px; border: 1px solid #ccc; text-align: center; color: black;">{ranta}\xa0%</td>
                            <td style="padding: 8px; border: 1px solid #ccc; text-align: center; color: {'black' if C2_val != '[tom]' else 'gray'}; font-style: {'normal' if C2_val != '[tom]' else 'italic'};">{C2_val}</td>
                            <td style="padding: 8px; border: 1px solid #ccc; text-align: center; color: {'black' if D2_val != '[tom]' else 'gray'}; font-style: {'normal' if D2_val != '[tom]' else 'italic'};">{D2_val}</td>
                            <td style="padding: 8px; border: 1px solid #ccc; text-align: center; color: {'black' if E2_val != '[tom]' else 'gray'}; font-style: {'normal' if E2_val != '[tom]' else 'italic'};">{E2_val}</td>
                            <td style="padding: 8px; border: 1px solid #ccc; text-align: center; color: {'black' if F2_val != '[tom]' else 'gray'}; font-style: {'normal' if F2_val != '[tom]' else 'italic'};">{F2_val}</td>
                        </tr>
                    </tbody>
                </table>
            </div>
            """

            if typ == 'kalkylblad_varde':
                if subtyp == 'C2_ranta':
                    return Uppgift(
                        info_box_text="Titta på kalkylarket nedan:",
                        info_box_style="blue",
                        html_table=tabell_html,
                        fraga="I cell C2 skriver du in formeln =A2*B2/12. Vilket värde kommer att visas i cell C2 när du trycker på Enter? (Svara i kr)",
                        ratt_svar=manadsranta_kr,
                        input_typ="text",
                        svarstyp="int",
                        suffix="kr",
                        losningsforslag=(
                            f"Sätt in värdena från A2 och B2: "
                            f"{formatera_kr(kapital)} · {_fmt(ranta / 100)} / 12 = {formatera_kr(manadsranta_kr)}\xa0kr."
                        ),
                    )
                elif subtyp == 'E2_tot':
                    tot = manadsranta_kr + amort
                    return Uppgift(
                        info_box_text=f"Titta på kalkylarket nedan. Tänk dig att du redan har räknat ut att räntekostnaden i cell C2 blev {formatera_kr(manadsranta_kr)}\xa0kr.",
                        info_box_style="blue",
                        html_table=tabell_html,
                        fraga="I cell E2 skriver du in formeln =C2+D2. Vilket värde kommer att visas i cell E2? (Svara i kr)",
                        ratt_svar=tot,
                        input_typ="text",
                        svarstyp="int",
                        suffix="kr",
                        losningsforslag=(
                            f"Addera räntekostnaden (C2) och amorteringen (D2): "
                            f"{formatera_kr(manadsranta_kr)} + {formatera_kr(amort)} = {formatera_kr(tot)}\xa0kr."
                        ),
                    )
                elif subtyp == 'D2_amort':
                    return Uppgift(
                        info_box_text="Titta på kalkylarket nedan:",
                        info_box_style="blue",
                        html_table=tabell_html,
                        fraga="Lånet ska betalas tillbaka med samma summa varje månad under den tid som står i cell F2. Hur stor blir amorteringen per månad? (Svara i kr)",
                        ratt_svar=amort,
                        input_typ="text",
                        svarstyp="int",
                        suffix="kr",
                        losningsforslag=(
                            f"Återbetalningstiden i månader är {ar} · 12 = {ar * 12}. "
                            f"Amorteringen blir {formatera_kr(kapital)} / {ar * 12} = {formatera_kr(amort)}\xa0kr."
                        ),
                    )
                elif subtyp == 'tid_manader':
                    return Uppgift(
                        info_box_text="Titta på kalkylarket nedan:",
                        info_box_style="blue",
                        html_table=tabell_html,
                        fraga="Om du amorterar det belopp som står i cell D2 varje månad, hur många MÅNADER kommer det ta innan hela lånet är noll?",
                        ratt_svar=ar * 12,
                        input_typ="text",
                        svarstyp="int",
                        suffix="månader",
                        losningsforslag=(
                            f"Dela lånebeloppet i A2 med amorteringen i D2: "
                            f"{formatera_kr(kapital)} / {formatera_kr(amort)} = {ar * 12}\xa0månader."
                        ),
                    )
            elif typ == 'kalkylblad_formel':
                if subtyp == 'C2_ranta':
                    return Uppgift(
                        info_box_text="Titta på kalkylarket nedan:",
                        info_box_style="blue",
                        html_table=tabell_html,
                        fraga="Vilken formel ska du skriva in i cell C2 för att kalkylarket ska räkna ut räntekostnaden för en månad?",
                        ratt_svar_lista=[
                            '=a2*b2/12', '=b2*a2/12', '=a2*(b2/100)/12', '=(a2*b2)/12',
                            '=a2/12*b2', '=b2/12*a2', '=a2*b2/100/12', '=(a2*b2/100)/12',
                            '=b2*a2/100/12', '=a2*(b2/12)', '=(a2/12)*b2', '=(b2/12)*a2',
                        ],
                        ratt_svar_visning="=A2*B2/12",
                        ratt_svar="=A2*B2/12",
                        input_typ="text",
                        svarstyp="kalkyl_formel",
                        losningsforslag="Multiplicera lånebeloppet (A2) med räntesatsen (B2) och dela med 12 månader: =A2*B2/12.",
                    )
                elif subtyp == 'E2_tot':
                    return Uppgift(
                        info_box_text="Titta på kalkylarket nedan:",
                        info_box_style="blue",
                        html_table=tabell_html,
                        fraga="Vilken formel ska du skriva in i cell E2 för att kalkylarket ska räkna ut den totala månadskostnaden?",
                        ratt_svar_lista=[
                            '=c2+d2', '=d2+c2',
                            '=summa(c2:d2)', '=sum(c2:d2)',
                            '=summa(c2;d2)', '=sum(c2;d2)',
                        ],
                        ratt_svar_visning="=C2+D2",
                        ratt_svar="=C2+D2",
                        input_typ="text",
                        svarstyp="kalkyl_formel",
                        losningsforslag="Addera räntekostnaden i C2 och amorteringen i D2 med formeln =C2+D2.",
                    )
                elif subtyp == 'D2_amort':
                    return Uppgift(
                        info_box_text="Titta på kalkylarket nedan:",
                        info_box_style="blue",
                        html_table=tabell_html,
                        fraga="Vilken formel ska du skriva in i cell D2 för att räkna ut amorteringen per månad? Tänk på att löptiden i F2 anges i år.",
                        ratt_svar_lista=[
                            '=a2/(f2*12)', '=a2/(12*f2)', '=(a2/f2)/12',
                            '=(a2/12)/f2', '=a2/f2/12', '=a2/12/f2',
                        ],
                        ratt_svar_visning="=A2/(F2*12)",
                        ratt_svar="=A2/(F2*12)",
                        input_typ="text",
                        svarstyp="kalkyl_formel",
                        losningsforslag="Antalet månader är F2*12. Dela lånebeloppet i A2 med antalet månader: =A2/(F2*12).",
                    )
                elif subtyp == 'tid_manader':
                    return Uppgift(
                        info_box_text="Titta på kalkylarket nedan:",
                        info_box_style="blue",
                        html_table=tabell_html,
                        fraga="Du vill räkna ut hur många MÅNADER det tar att betala av hela lånet om du amorterar det belopp som står i cell D2. Vilken formel använder du?",
                        ratt_svar_lista=['=a2/d2'],
                        ratt_svar_visning="=A2/D2",
                        ratt_svar="=A2/D2",
                        input_typ="text",
                        svarstyp="kalkyl_formel",
                        losningsforslag="Dela hela lånebeloppet (A2) med månadsamorteringen (D2): =A2/D2.",
                    )
                elif subtyp == 'F2_tid_ar':
                    return Uppgift(
                        info_box_text="Titta på kalkylarket nedan:",
                        info_box_style="blue",
                        html_table=tabell_html,
                        fraga="Vilken formel kan du skriva i cell F2 för att räkna ut hur många ÅR lånet ska betalas tillbaka på, om du amorterar det belopp som står i D2 varje månad?",
                        ratt_svar_lista=[
                            '=(a2/d2)/12', '=a2/(d2*12)', '=(a2/12)/d2',
                            '=a2/d2/12', '=a2/12/d2', '=a2/(12*d2)',
                        ],
                        ratt_svar_visning="=(A2/D2)/12",
                        ratt_svar="=(A2/D2)/12",
                        input_typ="text",
                        svarstyp="kalkyl_formel",
                        losningsforslag="Antalet månader är A2/D2. Dela med 12 för att få antal år: =(A2/D2)/12.",
                    )

    else:
        typ = random.choice(['manadskostnad_1', 'manadskostnad_2', 'snabblan'])
        if typ in ['manadskostnad_1', 'manadskostnad_2']:
            p = random.choice([
                {"K": 60000, "ar": 5, "amort": 1000, "rantor": [3, 6, 9]},
                {"K": 120000, "ar": 5, "amort": 2000, "rantor": [3, 6, 9]},
                {"K": 72000, "ar": 3, "amort": 2000, "rantor": [3, 4, 5, 6]},
            ])
            ranta = random.choice(p["rantor"])
            avgift = random.choice([25, 35, 45])
            if typ == 'manadskostnad_1':
                ranta_man = _avrunda_heltal((p["K"] * (ranta / 100)) / 12)
                svar = p["amort"] + ranta_man + avgift
                return Uppgift(
                    info_box_text=(
                        f"Du köper en bil för {formatera_kr(p['K'])}\xa0kr på avbetalning. "
                        f"Lånet har rak amortering över {p['ar']}\xa0år och en årsränta på {ranta}\xa0%. "
                        f"Banken tar också ut en aviseringsavgift på {avgift}\xa0kr/månad."
                    ),
                    info_box_style="blue",
                    fraga="Vad blir din TOTALA månadskostnad den första månaden? (Svara i hela kronor)",
                    ratt_svar=svar,
                    input_typ="text",
                    svarstyp="int",
                    suffix="kr",
                    losningsforslag=(
                        f"Amortering: {formatera_kr(p['K'])} / ({p['ar']} · 12) = {formatera_kr(p['amort'])}\xa0kr. "
                        f"Ränta månad 1: {formatera_kr(p['K'])} · {_fmt(ranta / 100)} / 12 = {formatera_kr(ranta_man)}\xa0kr. "
                        f"Totalt med avgift: {formatera_kr(p['amort'])} + {formatera_kr(ranta_man)} + {avgift} = {formatera_kr(svar)}\xa0kr."
                    ),
                )
            else:
                kvarvarande_skuld = p["K"] - p["amort"]
                ranta_man_exakt = (kvarvarande_skuld * (ranta / 100)) / 12
                tot_exakt = p["amort"] + ranta_man_exakt + avgift
                svar = _avrunda_heltal(tot_exakt)
                return Uppgift(
                    info_box_text=(
                        f"Du tar ett lån på {formatera_kr(p['K'])}\xa0kr med rak amortering över {p['ar']}\xa0år "
                        f"och en årsränta på {ranta}\xa0%. Aviseringsavgiften är {avgift}\xa0kr/månad."
                    ),
                    info_box_style="blue",
                    fraga="När du ska betala din ANDRA faktura har lånet minskat. Vad blir din TOTALA månadskostnad den andra månaden? (Svara avrundat till hela kronor)",
                    ratt_svar=svar,
                    input_typ="text",
                    svarstyp="int",
                    suffix="kr",
                    losningsforslag=(
                        f"Amorteringen är {formatera_kr(p['amort'])}\xa0kr/månad, så efter första betalningen är skulden "
                        f"{formatera_kr(kvarvarande_skuld)}\xa0kr. "
                        f"Räntan månad 2 blir {formatera_kr(kvarvarande_skuld)} · {_fmt(ranta / 100)} / 12 = {_fmt(ranta_man_exakt, 2)}\xa0kr. "
                        f"Totalt: {formatera_kr(p['amort'])} + {_fmt(ranta_man_exakt, 2)} + {avgift} = {_fmt(tot_exakt, 2)} ≈ {formatera_kr(svar)}\xa0kr."
                    ),
                )
        elif typ == 'snabblan':
            kapital = random.choice([3000, 4000, 5000, 8000])
            manadsranta = random.choice([2, 3, 4, 5])
            upplagg = random.choice([295, 395, 495])
            avi = random.choice([35, 45, 55])
            ranta_kr = _avrunda_heltal(kapital * (manadsranta / 100))
            svar = kapital + ranta_kr + upplagg + avi
            return Uppgift(
                info_box_text=(
                    f"Du tar ett snabblån på {formatera_kr(kapital)}\xa0kr som ska betalas tillbaka i sin helhet efter exakt en månad. "
                    f"Uppläggningsavgiften är {upplagg}\xa0kr, aviseringsavgiften {avi}\xa0kr och månadsräntan är {manadsranta}\xa0%."
                ),
                info_box_style="blue",
                fraga="Hur mycket måste du totalt betala tillbaka när månaden är slut? (Svara i kr)",
                ratt_svar=svar,
                input_typ="text",
                svarstyp="int",
                suffix="kr",
                losningsforslag=(
                    f"Månadsräntan är {formatera_kr(kapital)} · {_fmt(manadsranta / 100)} = {formatera_kr(ranta_kr)}\xa0kr. "
                    f"Totalt att betala tillbaka: {formatera_kr(kapital)} + {formatera_kr(ranta_kr)} + {upplagg} + {avi} = {formatera_kr(svar)}\xa0kr."
                ),
            )


def skapa_ff_uppgift(niva):
    if niva not in (1, 2):
        raise ValueError(f"Ogiltig nivå: {niva}. Förväntade 1 eller 2.")

    if niva == 1:
        typ = random.choice([
            'berakna_ff',
            'nytt_pris',
            'hitta_procent',
            'hitta_gammalt',
            'flera_steg_pris',
            'flera_steg_total_procent',
            'flera_steg_baklanges',
            'samma_ff_varde',
            'samma_ff_total_procent',
        ])
        if typ == 'berakna_ff':
            riktning = random.choice(['ökar', 'minskar'])
            procent = round(random.uniform(1.5, 80.5), 1) if random.choice([True, False]) else random.randint(5, 80)
            ff = round(1 + (procent / 100) if riktning == 'ökar' else 1 - (procent / 100), 4)
            ny_proc = round(100 + procent if riktning == 'ökar' else 100 - procent, 1)
            tecken = "+" if riktning == 'ökar' else "-"
            return Uppgift(
                info_box_text=f"Ett pris {riktning} med {_fmt(procent)}\xa0%.",
                info_box_style="green",
                fraga="Vad blir förändringsfaktorn? (Svara med decimaltal)",
                ratt_svar=ff,
                input_typ="text",
                svarstyp="float",
                losningsforslag=f"100\xa0% {tecken} {_fmt(procent)}\xa0% = {_fmt(ny_proc)}\xa0%. Dela med 100 så får du förändringsfaktorn {_fmt(ff)}.",
            )
        elif typ == 'hitta_procent':
            riktning = random.choice(['ökar', 'minskar'])
            procent = round(random.uniform(1.5, 95.5), 1) if random.choice([True, False]) else random.randint(5, 95)
            ff = round(1 + (procent / 100) if riktning == 'ökar' else 1 - (procent / 100), 4)
            if riktning == 'ökar':
                forklaring = f"Förändringsfaktorn {_fmt(ff)} är större än 1. ({_fmt(ff)} - 1) · 100 = +{_fmt(procent)}\xa0%, alltså en ökning med {_fmt(procent)}\xa0%."
            else:
                forklaring = f"Förändringsfaktorn {_fmt(ff)} är mindre än 1. (1 - {_fmt(ff)}) · 100 = {_fmt(procent)}\xa0%, alltså en sänkning (-{_fmt(procent)}\xa0%)."
            return Uppgift(
                info_box_text=f"En förändringsfaktor är {_fmt(ff)}.",
                info_box_style="green",
                fraga="Vilken procentuell förändring motsvarar detta? (En sänkning svaras med minus, t.ex. -12,5)",
                ratt_svar=procent if riktning == 'ökar' else -procent,
                input_typ="text",
                svarstyp="procent",
                suffix="%",
                losningsforslag=forklaring,
            )
        elif typ == 'nytt_pris':
            startpris = random.choice([200, 400, 800, 1000, 1200, 1600, 2000])
            riktning = random.choice(['höjs', 'sänks'])
            procent = random.choice([10, 15, 20, 25, 30, 40, 50, 12.5])
            ff = round(1 + procent / 100, 4) if riktning == 'höjs' else round(1 - procent / 100, 4)
            nytt = _avrunda_heltal(startpris * ff)
            return Uppgift(
                info_box_text=f"En vara kostar {formatera_kr(startpris)}\xa0kr. Priset {riktning} med {_fmt(procent)}\xa0%.",
                info_box_style="green",
                fraga="Vad blir det nya priset? (Svara i hela kronor)",
                ratt_svar=nytt,
                input_typ="text",
                svarstyp="int",
                suffix="kr",
                losningsforslag=f"Förändringsfaktorn är {_fmt(ff)}. Multiplicera startpriset med förändringsfaktorn: {formatera_kr(startpris)} · {_fmt(ff)} = {formatera_kr(nytt)}\xa0kr.",
            )
        elif typ == 'hitta_gammalt':
            gammalt_pris = random.choice([400, 500, 800, 1000, 1200, 1500, 2000])
            procent = random.choice([10, 20, 25, 30, 40, 50])
            riktning = random.choice(['höjs', 'sänks'])
            ff = round(1 + procent / 100, 4) if riktning == 'höjs' else round(1 - procent / 100, 4)
            nytt_pris = _avrunda_heltal(gammalt_pris * ff)
            return Uppgift(
                info_box_text=f"Efter att priset på en vara {riktning} med {procent}\xa0% kostar den nu {formatera_kr(nytt_pris)}\xa0kr.",
                info_box_style="green",
                fraga="Vad kostade varan från början? (Svara i hela kronor)",
                ratt_svar=gammalt_pris,
                input_typ="text",
                svarstyp="int",
                suffix="kr",
                losningsforslag=f"Förändringsfaktorn är {_fmt(ff)}. Dividera det nya priset med förändringsfaktorn: {formatera_kr(nytt_pris)} / {_fmt(ff)} = {formatera_kr(gammalt_pris)}\xa0kr.",
            )
        elif typ == 'flera_steg_pris':
            if random.choice([True, False]):
                startpris = random.choice([400, 500, 600, 800, 1000, 1200, 1500, 2000])
                p1 = random.choice([10, 20, 25, 30])
                p2 = random.choice([10, 15, 20])
                f1 = round(1 - p1 / 100, 4)
                f2 = round(1 - p2 / 100, 4)
                exakt = startpris * f1 * f2
                slutpris = _avrunda_heltal(exakt)
                info = f"En vinterjacka kostar {formatera_kr(startpris)}\xa0kr. På rean sänks priset först med {p1}\xa0%. Som medlem får du sedan ytterligare {p2}\xa0% rabatt på det redan sänkta priset."
                fraga = "Vad får du betala för jackan? (Svara avrundat till hela kronor)"
            else:
                startpris = random.choice([500, 800, 1000, 1200, 1500, 2000, 2500])
                r1, r2 = random.choice([('höjs', 'sänks'), ('sänks', 'höjs'), ('höjs', 'höjs')])
                p1 = random.choice([10, 15, 20, 25])
                p2 = random.choice([10, 15, 20, 25])
                f1 = round(1 + p1 / 100 if r1 == 'höjs' else 1 - p1 / 100, 4)
                f2 = round(1 + p2 / 100 if r2 == 'höjs' else 1 - p2 / 100, 4)
                exakt = startpris * f1 * f2
                slutpris = _avrunda_heltal(exakt)
                info = f"En vara kostar {formatera_kr(startpris)}\xa0kr. Priset {r1} först med {p1}\xa0% och {r2} därefter med {p2}\xa0%."
                fraga = "Vad blir det nya priset efter båda ändringarna? (Svara avrundat till hela kronor)"
            tecken = "=" if abs(exakt - slutpris) < 1e-9 else "≈"
            return Uppgift(
                info_box_text=info,
                info_box_style="green",
                fraga=fraga,
                ratt_svar=slutpris,
                input_typ="text",
                svarstyp="int",
                suffix="kr",
                undertext="Räkna med förändringsfaktorerna i följd.",
                losningsforslag=f"Förändringsfaktorerna är {_fmt(f1)} och {_fmt(f2)}. Multiplicera i följd: {formatera_kr(startpris)} · {_fmt(f1)} · {_fmt(f2)} {tecken} {formatera_kr(slutpris)}\xa0kr.",
            )
        elif typ == 'flera_steg_total_procent':
            kombinationer = [
                ('ökar', 25, 'minskar', 20),
                ('minskar', 20, 'ökar', 25),
                ('ökar', 20, 'minskar', 20),
                ('ökar', 10, 'minskar', 10),
                ('ökar', 20, 'ökar', 10),
                ('minskar', 20, 'minskar', 10),
                ('ökar', 50, 'minskar', 20),
                ('ökar', 25, 'minskar', 40),
                ('minskar', 20, 'ökar', 50),
            ]
            r1, p1, r2, p2 = random.choice(kombinationer)
            f1 = round(1 + p1 / 100 if r1 == 'ökar' else 1 - p1 / 100, 4)
            f2 = round(1 + p2 / 100 if r2 == 'ökar' else 1 - p2 / 100, 4)
            tot_ff = round(f1 * f2, 4)
            tot_proc = _avrunda_heltal((tot_ff - 1) * 100)
            if tot_proc == 0:
                tolkning = "det motsvarar 0\xa0% (värdet är tillbaka på startvärdet)."
            elif tot_proc > 0:
                tolkning = f"det motsvarar en total ökning med {tot_proc}\xa0%."
            else:
                tolkning = f"det motsvarar en total minskning med {abs(tot_proc)}\xa0% (svaras {tot_proc})."
            return Uppgift(
                info_box_text=f"Värdet på en fond {r1} först med {p1}\xa0% under ett år och {r2} sedan med {p2}\xa0% året efter.",
                info_box_style="green",
                fraga="Med hur många procent har värdet förändrats totalt? (Svara med minus om det har minskat, t.ex. -4)",
                ratt_svar=tot_proc,
                input_typ="text",
                svarstyp="procent",
                suffix="%",
                undertext="Multiplicera de två förändringsfaktorerna med varandra.",
                losningsforslag=f"Den sammanlagda förändringsfaktorn är {_fmt(f1)} · {_fmt(f2)} = {_fmt(tot_ff)}, och {tolkning}",
            )
        elif typ == 'flera_steg_baklanges':
            gammalt_pris = random.choice([500, 800, 1000, 1200, 1500, 2000, 2500, 4000, 5000])
            kombinationer = [
                ('höjs', 10, 'sänks', 20),
                ('sänks', 20, 'sänks', 10),
                ('höjs', 20, 'sänks', 25),
                ('sänks', 25, 'höjs', 20),
                ('höjs', 10, 'höjs', 20),
                ('höjs', 50, 'sänks', 20),
            ]
            r1, p1, r2, p2 = random.choice(kombinationer)
            f1 = round(1 + p1 / 100 if r1 == 'höjs' else 1 - p1 / 100, 4)
            f2 = round(1 + p2 / 100 if r2 == 'höjs' else 1 - p2 / 100, 4)
            tot_ff = round(f1 * f2, 4)
            nytt_pris = _avrunda_heltal(gammalt_pris * tot_ff)
            return Uppgift(
                info_box_text=f"Efter att priset på en vara {r1} med {p1}\xa0% och därefter {r2} med {p2}\xa0% kostar den nu {formatera_kr(nytt_pris)}\xa0kr.",
                info_box_style="green",
                fraga="Vad kostade varan från början? (Svara i hela kronor)",
                ratt_svar=gammalt_pris,
                input_typ="text",
                svarstyp="int",
                suffix="kr",
                undertext="Räkna ut den totala förändringsfaktorn och dividera det nya priset med den.",
                losningsforslag=f"Den sammanlagda förändringsfaktorn är {_fmt(f1)} · {_fmt(f2)} = {_fmt(tot_ff)}. Dividera det nya priset med förändringsfaktorn: {formatera_kr(nytt_pris)} / {_fmt(tot_ff)} = {formatera_kr(gammalt_pris)}\xa0kr.",
            )
        elif typ == 'samma_ff_varde':
            if random.choice([True, False]):
                kapital = random.choice([5000, 10000, 15000, 20000, 25000, 50000])
                ranta = random.choice([2, 2.5, 3, 3.5, 4, 5])
                ar = random.choice([3, 4, 5, 6])
                ff = round(1 + ranta / 100, 4)
                slutvarde = _avrunda_heltal(kapital * (ff ** ar))
                info = f"Du sätter in {formatera_kr(kapital)}\xa0kr på ett sparkonto med {_fmt(ranta)}\xa0% årsränta. Du gör inga insättningar eller uttag."
                fraga = f"Hur mycket pengar finns på kontot efter {ar}\xa0år? (Svara avrundat till hela kronor)"
                forklaring = f"Förändringsfaktorn varje år är {_fmt(ff)}. Efter {ar}\xa0år blir beloppet {formatera_kr(kapital)} · {_fmt(ff)}^{ar} ≈ {formatera_kr(slutvarde)}\xa0kr."
            else:
                foremal, prislista = random.choice([
                    ("moped", [15000, 20000, 25000, 30000]),
                    ("elcykel", [15000, 20000, 25000, 30000]),
                    ("dator", [12000, 15000, 20000, 25000]),
                    ("begagnad bil", [50000, 80000, 100000, 120000]),
                ])
                startvarde = random.choice(prislista)
                minskning = random.choice([10, 12, 15, 20])
                ar = random.choice([3, 4, 5])
                ff = round(1 - minskning / 100, 4)
                slutvarde = _avrunda_heltal(startvarde * (ff ** ar))
                info = f"Du köper en {foremal} för {formatera_kr(startvarde)}\xa0kr. Värdet minskar med i genomsnitt {minskning}\xa0% per år."
                fraga = f"Vad är värdet efter {ar}\xa0år? (Svara avrundat till hela kronor)"
                forklaring = f"Förändringsfaktorn varje år är {_fmt(ff)}. Efter {ar}\xa0år är värdet {formatera_kr(startvarde)} · {_fmt(ff)}^{ar} ≈ {formatera_kr(slutvarde)}\xa0kr."
            return Uppgift(
                info_box_text=info,
                info_box_style="green",
                fraga=fraga,
                ratt_svar=slutvarde,
                input_typ="text",
                svarstyp="int",
                suffix="kr",
                undertext="Använd miniräknare och räkna med upprepad förändringsfaktor.",
                losningsforslag=forklaring,
            )
        elif typ == 'samma_ff_total_procent':
            if random.choice([True, False]):
                p = random.choice([2, 2.5, 3, 4, 5, 6, 8, 10])
                ar = random.choice([3, 4, 5])
                ff = round(1 + p / 100, 4)
                tot_ff = ff ** ar
                tot_proc = _avrunda((tot_ff - 1) * 100, 1)
                info = f"Hyran för en lägenhet höjs med {_fmt(p)}\xa0% varje år under {ar}\xa0år."
                fraga = f"Med hur många procent har hyran ökat totalt under dessa {ar}\xa0år? (Svara med en decimal)"
                forklaring = f"Förändringsfaktorn är {_fmt(ff)} varje år. Efter {ar}\xa0år är den totala förändringsfaktorn {_fmt(ff)}^{ar} ≈ {_fmt(tot_ff)}, vilket motsvarar en ökning med {_fmt(tot_proc)}\xa0%."
            else:
                p = random.choice([10, 15, 20, 25])
                ar = random.choice([3, 4])
                ff = round(1 - p / 100, 4)
                tot_ff = ff ** ar
                tot_proc = _avrunda((1 - tot_ff) * 100, 1)
                info = f"Värdet på en maskin minskar med {p}\xa0% varje år under {ar}\xa0år."
                fraga = f"Med hur många procent har värdet minskat totalt efter {ar}\xa0år? (Svara med en decimal)"
                forklaring = f"Förändringsfaktorn är {_fmt(ff)} varje år. Efter {ar}\xa0år är den totala förändringsfaktorn {_fmt(ff)}^{ar} ≈ {_fmt(tot_ff)}, vilket motsvarar en minskning med {_fmt(tot_proc)}\xa0%."
            return Uppgift(
                info_box_text=info,
                info_box_style="green",
                fraga=fraga,
                ratt_svar=tot_proc,
                input_typ="text",
                svarstyp="procent",
                suffix="%",
                undertext="Beräkna först den totala förändringsfaktorn för hela perioden.",
                losningsforslag=forklaring,
            )

    else:  # Nivå 2 (anpassad till Ma1: högst kvadratrötter)
        typ = random.choice([
            'upprepad_baklanges',
            'arlig_forandring_2ar',
            'kompenserande_forandring',
            'hitta_okant_steg2',
            'ff_over_100_procent',
            'moms_baklanges',
        ])

        if typ == 'upprepad_baklanges':
            if random.choice([True, False]):
                startvarde, p, ar = random.choice([
                    (10000, 10, 3), (20000, 10, 3), (50000, 10, 3),
                    (10000, 10, 4), (10000, 20, 3), (25000, 20, 3),
                    (40000, 5, 2), (25000, 4, 2), (50000, 6, 2),
                    (20000, 8, 2), (25000, 8, 2), (50000, 12, 2),
                ])
                ff = round(1 + p / 100, 4)
                slutvarde = _avrunda_heltal(startvarde * (ff ** ar))
                info = (
                    f"Värdet på en aktiefond har ökat med {p}\xa0% varje år under {ar}\xa0år. "
                    f"Idag är fonden värd {formatera_kr(slutvarde)}\xa0kr."
                )
                fraga = f"Hur mycket var fonden värd för {ar}\xa0år sedan? (Svara i hela kronor)"
                forklaring = (
                    f"Den årliga förändringsfaktorn är {_fmt(ff)}. Ställ upp ekvationen x · {_fmt(ff)}^{ar} = {formatera_kr(slutvarde)}. "
                    f"Dividera med {_fmt(ff)}^{ar}: {formatera_kr(slutvarde)} / {_fmt(ff)}^{ar} = {formatera_kr(startvarde)}\xa0kr."
                )
            else:
                startvarde, p, ar = random.choice([
                    (50000, 20, 3), (100000, 20, 3), (100000, 10, 3),
                    (80000, 10, 3), (100000, 20, 4), (100000, 10, 4),
                    (40000, 15, 2), (80000, 15, 2), (100000, 15, 2),
                ])
                ff = round(1 - p / 100, 4)
                slutvarde = _avrunda_heltal(startvarde * (ff ** ar))
                info = (
                    f"En bil har minskat i värde med {p}\xa0% varje år under {ar}\xa0år. "
                    f"Idag är bilen värd {formatera_kr(slutvarde)}\xa0kr."
                )
                fraga = "Vad kostade bilen från början? (Svara i hela kronor)"
                forklaring = (
                    f"Den årliga förändringsfaktorn är {_fmt(ff)}. Ställ upp ekvationen x · {_fmt(ff)}^{ar} = {formatera_kr(slutvarde)}. "
                    f"Dividera med {_fmt(ff)}^{ar}: {formatera_kr(slutvarde)} / {_fmt(ff)}^{ar} = {formatera_kr(startvarde)}\xa0kr."
                )
            return Uppgift(
                info_box_text=info,
                info_box_style="green",
                fraga=fraga,
                ratt_svar=startvarde,
                input_typ="text",
                svarstyp="int",
                suffix="kr",
                undertext="Ställ upp ett uttryck med startvärdet x och dividera med den totala förändringsfaktorn.",
                losningsforslag=forklaring,
            )

        elif typ == 'arlig_forandring_2ar':
            if random.choice([True, False]):
                if random.choice([True, False]):
                    startvarde = random.choice([10000, 20000, 40000, 50000, 100000])
                    p = random.choice([5, 6, 8, 10, 12, 15, 20, 25])
                    ff = round(1 + p / 100, 4)
                    tot_ff = round(ff ** 2, 4)
                    slutvarde = _avrunda_heltal(startvarde * tot_ff)
                    info = (
                        f"En insättning på {formatera_kr(startvarde)}\xa0kr växer till {formatera_kr(slutvarde)}\xa0kr på 2\xa0år. "
                        f"Anta att den procentuella ökningen varit lika stor båda åren."
                    )
                    fraga = "Med hur många procent ökade värdet varje år?"
                    forklaring = (
                        f"Den totala förändringsfaktorn för 2\xa0år är {formatera_kr(slutvarde)} / {formatera_kr(startvarde)} = {_fmt(tot_ff)}. "
                        f"Lös x² = {_fmt(tot_ff)} genom att ta kvadratroten: x = √{_fmt(tot_ff)} = {_fmt(ff)}, vilket motsvarar en ökning med {p}\xa0% per år."
                    )
                else:
                    startvarde = random.choice([20000, 40000, 50000, 80000, 100000])
                    p = random.choice([5, 10, 12, 15, 20, 25])
                    ff = round(1 - p / 100, 4)
                    tot_ff = round(ff ** 2, 4)
                    slutvarde = _avrunda_heltal(startvarde * tot_ff)
                    info = (
                        f"En maskin som kostade {formatera_kr(startvarde)}\xa0kr är efter 2\xa0år värd {formatera_kr(slutvarde)}\xa0kr. "
                        f"Anta att värdet har minskat med lika många procent varje år."
                    )
                    fraga = "Med hur många procent minskade värdet varje år?"
                    forklaring = (
                        f"Den totala förändringsfaktorn för 2\xa0år är {formatera_kr(slutvarde)} / {formatera_kr(startvarde)} = {_fmt(tot_ff)}. "
                        f"Lös x² = {_fmt(tot_ff)} genom att ta kvadratroten: x = √{_fmt(tot_ff)} = {_fmt(ff)}, vilket motsvarar en minskning med {p}\xa0% per år."
                    )
            else:
                if random.choice([True, False]):
                    p = random.choice([5, 8, 10, 12, 15, 20, 25, 30])
                    ff = round(1 + p / 100, 4)
                    tot_ff = round(ff ** 2, 4)
                    tot_proc = round((tot_ff - 1) * 100, 2)
                    info = (
                        f"Under 2\xa0år har priset på en vara ökat med totalt {_fmt(tot_proc)}\xa0%. "
                        f"Anta att den procentuella ökningen var lika stor båda åren."
                    )
                    fraga = "Med hur många procent ökade priset varje år?"
                    forklaring = (
                        f"Den totala förändringsfaktorn är {_fmt(tot_ff)}. "
                        f"Eftersom ökningen sker i 2 lika stora steg gäller x² = {_fmt(tot_ff)}, alltså x = √{_fmt(tot_ff)} = {_fmt(ff)}. "
                        f"Priset ökade alltså med {p}\xa0% per år."
                    )
                else:
                    p = random.choice([5, 10, 15, 20, 25, 30])
                    ff = round(1 - p / 100, 4)
                    tot_ff = round(ff ** 2, 4)
                    tot_proc = round((1 - tot_ff) * 100, 2)
                    info = (
                        f"Under 2\xa0år har värdet på en båt minskat med totalt {_fmt(tot_proc)}\xa0%. "
                        f"Anta att den procentuella minskningen var lika stor båda åren."
                    )
                    fraga = "Med hur många procent minskade värdet varje år?"
                    forklaring = (
                        f"Den totala förändringsfaktorn är 1 - {_fmt(tot_proc / 100)} = {_fmt(tot_ff)}. "
                        f"Lös x² = {_fmt(tot_ff)}: x = √{_fmt(tot_ff)} = {_fmt(ff)}, vilket motsvarar en minskning med {p}\xa0% per år."
                    )
            return Uppgift(
                info_box_text=info,
                info_box_style="green",
                fraga=fraga,
                ratt_svar=p,
                input_typ="text",
                svarstyp="procent",
                suffix="%",
                undertext="Teckna den totala förändringsfaktorn för 2 år och använd kvadratrot.",
                losningsforslag=forklaring,
            )

        elif typ == 'kompenserande_forandring':
            r1, p1, r2, p2, exakt = random.choice([
                ('sänks', 20, 'höjas', 25, True),
                ('sänks', 50, 'höjas', 100, True),
                ('sänks', 60, 'höjas', 150, True),
                ('sänks', 75, 'höjas', 300, True),
                ('höjs', 25, 'sänkas', 20, True),
                ('höjs', 100, 'sänkas', 50, True),
                ('höjs', 150, 'sänkas', 60, True),
                ('sänks', 25, 'höjas', 33.3, False),
                ('sänks', 30, 'höjas', 42.9, False),
                ('sänks', 10, 'höjas', 11.1, False),
                ('höjs', 20, 'sänkas', 16.7, False),
                ('höjs', 50, 'sänkas', 33.3, False),
                ('höjs', 40, 'sänkas', 28.6, False),
            ])
            f1 = round(1 - p1 / 100 if r1 == 'sänks' else 1 + p1 / 100, 4)
            f2 = 1 / f1
            avrundningstext = "(Svara i hela procent)" if exakt else "(Svara avrundat till en decimal)"
            tecken = "=" if exakt else "≈"
            return Uppgift(
                info_box_text=f"Priset på en vara {r1} först med {p1}\xa0%.",
                info_box_style="green",
                fraga=f"Med hur många procent måste det nya priset {r2} för att komma tillbaka till det ursprungliga priset? {avrundningstext}",
                ratt_svar=p2,
                input_typ="text",
                svarstyp="procent",
                suffix="%",
                undertext="Den totala förändringsfaktorn ska bli 1.",
                losningsforslag=(
                    f"Den första förändringsfaktorn är {_fmt(f1)}. För att komma tillbaka till 1 löser vi {_fmt(f1)} · f₂ = 1, "
                    f"vilket ger f₂ = 1 / {_fmt(f1)} {tecken} {_fmt(f2, 3)}. Det motsvarar att priset måste {r2} med {_fmt(p2)}\xa0%."
                ),
            )

        elif typ == 'hitta_okant_steg2':
            r1, p1, r2, p2 = random.choice([
                ('ökar', 25, 'minskar', 12),
                ('ökar', 25, 'ökar', 12),
                ('ökar', 25, 'minskar', 28),
                ('ökar', 20, 'ökar', 15),
                ('ökar', 20, 'minskar', 25),
                ('minskar', 20, 'ökar', 35),
                ('minskar', 20, 'ökar', 40),
                ('minskar', 20, 'minskar', 15),
                ('ökar', 50, 'minskar', 24),
                ('ökar', 50, 'minskar', 40),
                ('minskar', 25, 'ökar', 20),
                ('minskar', 25, 'ökar', 40),
            ])
            f1 = round(1 + p1 / 100 if r1 == 'ökar' else 1 - p1 / 100, 4)
            f2 = round(1 + p2 / 100 if r2 == 'ökar' else 1 - p2 / 100, 4)
            tot_ff = round(f1 * f2, 4)
            tot_proc = _avrunda_heltal((tot_ff - 1) * 100)
            if tot_proc > 0:
                tot_text = f"ökat med totalt {tot_proc}\xa0%"
            else:
                tot_text = f"minskat med totalt {abs(tot_proc)}\xa0%"
            svar = p2 if r2 == 'ökar' else -p2
            return Uppgift(
                info_box_text=(
                    f"Värdet på en aktie {r1} först med {p1}\xa0% under år\xa01. "
                    f"Efter år\xa02 har värdet {tot_text} jämfört med startvärdet."
                ),
                info_box_style="green",
                fraga="Med hur många procent förändrades värdet under år 2? (En minskning svaras med minus, t.ex. -15)",
                ratt_svar=svar,
                input_typ="text",
                svarstyp="procent",
                suffix="%",
                undertext="Ställ upp ekvationen f₁ · f₂ = total förändringsfaktor.",
                losningsforslag=(
                    f"Första årets förändringsfaktor är {_fmt(f1)} och den totala förändringsfaktorn är {_fmt(tot_ff)}. "
                    f"Då blir andra årets förändringsfaktor f₂ = {_fmt(tot_ff)} / {_fmt(f1)} = {_fmt(f2)}, "
                    f"vilket motsvarar {'+' if svar > 0 else ''}{svar}\xa0%."
                ),
            )

        elif typ == 'ff_over_100_procent':
            subtyp = random.choice(['tolka_stor_ff', 'berakna_stor_ff', 'baklanges_stor_okning'])
            if subtyp == 'tolka_stor_ff':
                ff = random.choice([2.0, 2.15, 2.25, 2.4, 2.5, 2.75, 3.0, 3.2, 3.5, 4.0])
                procent = _avrunda_heltal((ff - 1) * 100)
                return Uppgift(
                    info_box_text=f"Värdet på ett företag förändras med förändringsfaktorn {_fmt(ff)}.",
                    info_box_style="green",
                    fraga="Med hur många procent har värdet ökat?",
                    ratt_svar=procent,
                    input_typ="text",
                    svarstyp="procent",
                    suffix="%",
                    losningsforslag=(
                        f"Dra bort 1 (som motsvarar 100\xa0% från början) och multiplicera med 100: "
                        f"({_fmt(ff)} - 1) · 100 = {procent}\xa0%."
                    ),
                )
            elif subtyp == 'berakna_stor_ff':
                procent = random.choice([110, 125, 140, 150, 175, 200, 225, 250, 300, 350])
                ff = round(1 + procent / 100, 4)
                return Uppgift(
                    info_box_text=f"Priset på ett samlarobjekt ökar med {procent}\xa0%.",
                    info_box_style="green",
                    fraga="Vad blir förändringsfaktorn? (Svara med decimaltal)",
                    ratt_svar=ff,
                    input_typ="text",
                    svarstyp="float",
                    losningsforslag=(
                        f"100\xa0% + {procent}\xa0% = {100 + procent}\xa0%. "
                        f"Dela med 100 så får du förändringsfaktorn {_fmt(ff)}."
                    ),
                )
            else:
                startpris = random.choice([200, 400, 500, 800, 1000, 1200, 2000])
                procent = random.choice([125, 150, 200, 250, 300])
                ff = round(1 + procent / 100, 4)
                nytt_pris = _avrunda_heltal(startpris * ff)
                return Uppgift(
                    info_box_text=f"Efter att värdet på en tavla ökat med {procent}\xa0% är den nu värd {formatera_kr(nytt_pris)}\xa0kr.",
                    info_box_style="green",
                    fraga="Vad var tavlan värd från början? (Svara i hela kronor)",
                    ratt_svar=startpris,
                    input_typ="text",
                    svarstyp="int",
                    suffix="kr",
                    losningsforslag=(
                        f"En ökning med {procent}\xa0% ger förändringsfaktorn {_fmt(ff)}. "
                        f"Dividera det nya värdet med förändringsfaktorn: {formatera_kr(nytt_pris)} / {_fmt(ff)} = {formatera_kr(startpris)}\xa0kr."
                    ),
                )

        elif typ == 'moms_baklanges':
            moms, vara, priser = random.choice([
                (25, random.choice(["en cykel", "en jacka", "en tv", "en soffa"]), [400, 600, 800, 1200, 1600, 2000, 2400, 3200, 4000]),
                (12, random.choice(["en matkasse", "en restaurangnota", "en cateringbeställning"]), [250, 500, 750, 1000, 1500, 2000]),
                (6, random.choice(["en kursbok", "en konsertbiljett", "ett terminskort på bussen"]), [200, 250, 300, 400, 500, 1000]),
            ])
            pris_exkl = random.choice(priser)
            ff = round(1 + moms / 100, 4)
            pris_inkl = _avrunda_heltal(pris_exkl * ff)
            moms_kr = pris_inkl - pris_exkl

            if random.choice([True, False]):
                return Uppgift(
                    info_box_text=f"Du köper {vara} för {formatera_kr(pris_inkl)}\xa0kr inklusive {moms}\xa0% moms.",
                    info_box_style="green",
                    fraga="Vad är priset exklusive moms? (Svara i hela kronor)",
                    ratt_svar=pris_exkl,
                    input_typ="text",
                    svarstyp="int",
                    suffix="kr",
                    losningsforslag=(
                        f"Priset inklusive {moms}\xa0% moms motsvarar förändringsfaktorn {_fmt(ff)}. "
                        f"Dividera med {_fmt(ff)}: {formatera_kr(pris_inkl)} / {_fmt(ff)} = {formatera_kr(pris_exkl)}\xa0kr."
                    ),
                )
            else:
                return Uppgift(
                    info_box_text=f"Du köper {vara} för {formatera_kr(pris_inkl)}\xa0kr inklusive {moms}\xa0% moms.",
                    info_box_style="green",
                    fraga="Hur många kronor av priset utgörs av moms? (Svara i hela kronor)",
                    ratt_svar=moms_kr,
                    input_typ="text",
                    svarstyp="int",
                    suffix="kr",
                    losningsforslag=(
                        f"Räkna först ut priset exklusive moms: {formatera_kr(pris_inkl)} / {_fmt(ff)} = {formatera_kr(pris_exkl)}\xa0kr. "
                        f"Momsen är skillnaden: {formatera_kr(pris_inkl)} - {formatera_kr(pris_exkl)} = {formatera_kr(moms_kr)}\xa0kr."
                    ),
                )


def _bygg_indextabell_html(ar_lista, index_lista):
    """Bygger en tydlig indextabell med årtal och indextal."""
    html = """
    <div style="overflow-x: auto; margin-top: 10px; margin-bottom: 18px;">
        <table style="width: 100%; border-collapse: collapse; font-family: sans-serif; font-size: 15px; background-color: white; color: black; border: 1px solid #ccc; text-align: center;">
            <thead>
                <tr style="background-color: #f1f3f4; border-bottom: 2px solid #ccc;">
                    <th style="padding: 8px 12px; border: 1px solid #ccc; text-align: left; color: black;">År</th>
    """
    for ar in ar_lista:
        html += f'<th style="padding: 8px 12px; border: 1px solid #ccc; color: black;">{ar}</th>'
    html += """
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td style="padding: 8px 12px; border: 1px solid #ccc; font-weight: bold; text-align: left; background-color: #f8f9fa; color: black;">Index</td>
    """
    for idx in index_lista:
        html += f'<td style="padding: 8px 12px; border: 1px solid #ccc; color: black;">{idx}</td>'
    html += """
                </tr>
            </tbody>
        </table>
    </div>
    """
    return html


def skapa_index_uppgift(niva):
    if niva not in (1, 2):
        raise ValueError(f"Ogiltig nivå: {niva}. Förväntade 1 eller 2.")

    varor = [
        "prisindex för livsmedel",
        "konsumentprisindex (KPI)",
        "prisindex för byggmaterial",
        "prisindex för drivmedel",
        "prisindex för kollektivtrafik",
    ]
    if niva == 1:
        typ = random.choice(['index_berakna', 'index_nytt_varde', 'index_procentuell_forandring'])
        if typ == 'index_berakna':
            start_ar = random.randint(2018, 2021)
            senare_ar = start_ar + random.randint(2, 4)
            giltiga_par = [
                (p0, idx)
                for p0 in [50, 100, 200, 250, 400, 500]
                for idx in [110, 120, 125, 130, 140, 150]
                if (p0 * idx) % 100 == 0
            ]
            P0, idx_val = random.choice(giltiga_par)
            P1 = (P0 * idx_val) // 100
            return Uppgift(
                info_box_text=f"År {start_ar} (basår) kostade en vara {formatera_kr(P0)}\xa0kr. År {senare_ar} kostar samma vara {formatera_kr(P1)}\xa0kr.",
                info_box_style="green",
                fraga=f"Vilket index har varan år {senare_ar}? (Svara med ett heltal)",
                ratt_svar=idx_val,
                input_typ="text",
                svarstyp="int",
                losningsforslag=f"Dela det nya priset med basårets pris och multiplicera med 100: ({formatera_kr(P1)} / {formatera_kr(P0)}) · 100 = {idx_val}.",
            )
        elif typ == 'index_nytt_varde':
            start_ar = random.randint(2018, 2020)
            ar_lista = [start_ar + k for k in range(5)]
            P0 = random.choice([100, 200, 500, 1000, 2000, 5000])
            idx_val = random.choice([112, 115, 120, 130, 140, 150])
            P1 = (P0 * idx_val) // 100
            mal_pos = random.randint(2, 4)
            index_lista = [100]
            for k in range(1, 5):
                if k == mal_pos:
                    index_lista.append(idx_val)
                elif k < mal_pos:
                    index_lista.append(_avrunda_heltal(100 + (idx_val - 100) * (k / mal_pos)))
                else:
                    index_lista.append(index_lista[-1] + random.randint(4, 10))
            tabell = _bygg_indextabell_html(ar_lista, index_lista)
            vara = random.choice(varor)
            return Uppgift(
                info_box_text=f"Tabellen visar {vara} (basår {start_ar}). En vara kostade {formatera_kr(P0)}\xa0kr år {start_ar}.",
                info_box_style="green",
                html_table=tabell,
                fraga=f"Vad kostar varan år {ar_lista[mal_pos]}? (Svara i kr)",
                ratt_svar=P1,
                input_typ="text",
                svarstyp="int",
                suffix="kr",
                losningsforslag=f"Läs av index för år {ar_lista[mal_pos]} i tabellen ({idx_val}). Förändringsfaktorn är {idx_val}/100 = {_fmt(idx_val / 100)}, så priset blir {formatera_kr(P0)} · {_fmt(idx_val / 100)} = {formatera_kr(P1)}\xa0kr.",
            )
        elif typ == 'index_procentuell_forandring':
            start_ar = random.randint(2018, 2020)
            ar_lista = [start_ar + k for k in range(5)]
            pos1, pos2 = sorted(random.sample([0, 1, 2, 3, 4], 2))
            if pos1 == 0:
                i1 = 100
                ans = random.choice(range(5, 65, 5))
                i2 = 100 + ans
            else:
                giltiga_par = [
                    (val_1, p_okning, (val_1 * (100 + p_okning)) // 100)
                    for val_1 in [110, 120, 125, 130, 140, 150, 160, 180, 200]
                    for p_okning in range(5, 65, 5)
                    if (val_1 * (100 + p_okning)) % 100 == 0
                ]
                i1, ans, i2 = random.choice(giltiga_par)
            index_lista = [0] * 5
            index_lista[0] = 100
            index_lista[pos1] = i1
            index_lista[pos2] = i2
            for k in range(1, pos1):
                index_lista[k] = _avrunda_heltal(100 + (i1 - 100) * (k / pos1))
            for k in range(pos1 + 1, pos2):
                index_lista[k] = _avrunda_heltal(i1 + (i2 - i1) * ((k - pos1) / (pos2 - pos1)))
            for k in range(pos2 + 1, 5):
                index_lista[k] = index_lista[k - 1] + random.randint(4, 12)
            tabell = _bygg_indextabell_html(ar_lista, index_lista)
            vara = random.choice(varor)
            ar_1, ar_2 = ar_lista[pos1], ar_lista[pos2]
            return Uppgift(
                info_box_text=f"Tabellen visar {vara} mellan åren {ar_lista[0]} och {ar_lista[-1]} (basår {ar_lista[0]}).",
                info_box_style="green",
                html_table=tabell,
                fraga=f"Med hur många procent har index ökat från år {ar_1} till år {ar_2}?",
                ratt_svar=ans,
                input_typ="text",
                svarstyp="procent",
                suffix="%",
                losningsforslag=f"Läs av värdena i tabellen: år {ar_1} var index {i1} och år {ar_2} var index {i2}. Förändringsfaktorn är {i2} / {i1} = {_fmt(i2 / i1)}, vilket motsvarar en ökning med {ans}\xa0%.",
            )
    else:  # Nivå 2
        typ = random.choice(['index_byta_basar', 'index_reallon'])
        if typ == 'index_byta_basar':
            start_ar = random.randint(2019, 2021)
            ar_lista = [start_ar + k for k in range(4)]
            komb = [
                (120, 144, 120),
                (120, 150, 125),
                (125, 150, 120),
                (140, 168, 120),
                (150, 180, 120),
                (150, 195, 130),
            ]
            old_i2, old_i3, new_i3 = random.choice(komb)
            index_lista = [100, old_i2, old_i3, old_i3 + random.randint(6, 15)]
            tabell = _bygg_indextabell_html(ar_lista, index_lista)
            return Uppgift(
                info_box_text=f"Tabellen visar en indexserie med {ar_lista[0]} som basår. Man bestämmer sig sedan för att byta basår till år {ar_lista[1]}.",
                info_box_style="green",
                html_table=tabell,
                fraga=f"Vilket index får år {ar_lista[2]} i den nya tabellen?",
                ratt_svar=new_i3,
                input_typ="text",
                svarstyp="int",
                losningsforslag=f"Dela det gamla indextalet för år {ar_lista[2]} ({old_i3}) med det nya basårets index för år {ar_lista[1]} ({old_i2}) och multiplicera med 100: ({old_i3} / {old_i2}) · 100 = {new_i3}.",
            )
        elif typ == 'index_reallon':
            ar_1 = random.randint(2016, 2019)
            ar_2 = ar_1 + random.randint(3, 5)
            kpi = random.choice([110, 120, 125, 140, 150])
            lon_faktor = random.choice([1.05, 1.1, 1.15, 1.2])
            base_lon = random.choice([20000, 24000, 28000, 30000, 32000, 36000, 40000])
            new_lon = _avrunda_heltal(base_lon * (kpi / 100) * lon_faktor)
            reallon = _avrunda_heltal(new_lon * 100 / kpi)
            return Uppgift(
                info_box_text=f"År {ar_1} är KPI 100 och din månadslön är {formatera_kr(base_lon)}\xa0kr. År {ar_2} är KPI {kpi} och din lön har ökat till {formatera_kr(new_lon)}\xa0kr.",
                info_box_style="green",
                fraga=f"Vad är din lön år {ar_2} omräknad till penningvärdet för år {ar_1} (så kallad reallön)? (Svara i hela kronor)",
                ratt_svar=reallon,
                input_typ="text",
                svarstyp="int",
                suffix="kr",
                losningsforslag=f"Dividera lönen år {ar_2} med KPI och multiplicera med 100: ({formatera_kr(new_lon)} / {kpi}) · 100 = {formatera_kr(reallon)}\xa0kr.",
            )


def skapa_procent_vs_enheter_uppgift(niva=1):
    if niva not in (1, 2):
        raise ValueError(f"Ogiltig nivå: {niva}. Förväntade 1 eller 2.")

    if niva == 1:
        typ = random.choice(['rantehojning', 'valbarometern', 'batteriladdning', 'skattesankning'])
        if typ == 'rantehojning':
            start, hojning_enheter = random.choice([
                (1.5, 1.5), (2.0, 0.5), (2.0, 1.0), (2.0, 1.5),
                (2.5, 0.5), (2.5, 1.0), (2.5, 1.5), (3.0, 1.5), (4.0, 1.0),
            ])
            ny_ranta = round(start + hojning_enheter, 1)
            relativ = _avrunda_heltal((hojning_enheter / start) * 100)
            fraga_typ = random.choice(['enheter', 'procent'])
            info = f"Banken höjer räntan på ditt bolån från {_fmt(start)}\xa0% till {_fmt(ny_ranta)}\xa0%."
            if fraga_typ == 'enheter':
                return Uppgift(
                    info_box_text=info,
                    info_box_style="blue",
                    fraga="Med hur många procentenheter har räntan höjts?",
                    ratt_svar=hojning_enheter,
                    input_typ="text",
                    svarstyp="float",
                    suffix="procentenheter",
                    losningsforslag=(
                        f"Skillnaden i procentenheter fås genom subtraktion: "
                        f"{_fmt(ny_ranta)} - {_fmt(start)} = {_enheter_str(hojning_enheter)}."
                    ),
                )
            else:
                return Uppgift(
                    info_box_text=info,
                    info_box_style="blue",
                    fraga="Med hur många procent har din räntekostnad ökat?",
                    ratt_svar=relativ,
                    input_typ="text",
                    svarstyp="int",
                    suffix="%",
                    losningsforslag=(
                        f"Dela ökningen med det gamla värdet: "
                        f"{_fmt(hojning_enheter)} / {_fmt(start)} = {_fmt(hojning_enheter / start)}, vilket motsvarar {relativ}\xa0%."
                    ),
                )
        elif typ == 'valbarometern':
            start = random.choice([4.0, 5.0, 8.0, 10.0])
            diff = random.choice([1.0, 2.0])
            riktning = random.choice(['ökar', 'minskar'])
            nytt = round(start + diff, 1) if riktning == 'ökar' else round(start - diff, 1)
            relativ = round((diff / start) * 100, 1)

            utfall = random.choice([
                'bara_partiledaren',
                'bara_motstandaren',
                'bada_ratt',
                'bada_fel',
            ])
            partiledare_ratt = utfall in ('bara_partiledaren', 'bada_ratt')
            motstandare_ratt = utfall in ('bara_motstandaren', 'bada_ratt')

            if riktning == 'ökar':
                inledning = (
                    f"Ett politiskt parti ökar sitt väljarstöd från {_fmt(start)}\xa0% till {_fmt(nytt)}\xa0% i en ny mätning."
                )
                pl_citat = (
                    f"Fantastiskt! Vårt stöd har ökat med {_fmt(relativ)}\xa0%!"
                    if partiledare_ratt
                    else f"Fantastiskt! Vårt stöd har ökat med {_enheter_str(relativ)}!"
                )
                ms_citat = (
                    f"Ta det lugnt, ni har faktiskt bara ökat med {_enheter_str(diff)}."
                    if motstandare_ratt
                    else f"Vilken överdrift, ni har ju bara ökat med {_fmt(diff)}\xa0%."
                )
                riktning_subst = "ökning"
            else:
                inledning = (
                    f"Ett politiskt parti tappar väljarstöd och går från {_fmt(start)}\xa0% till {_fmt(nytt)}\xa0% i en ny mätning."
                )
                pl_citat = (
                    f"Det är ingen kris, vi har faktiskt bara tappat {_enheter_str(diff)}."
                    if partiledare_ratt
                    else f"Det är ingen kris, vi har ju bara tappat {_fmt(diff)}\xa0%."
                )
                ms_citat = (
                    f"Ingen kris? Ert stöd har faktiskt minskat med {_fmt(relativ)}\xa0%!"
                    if motstandare_ratt
                    else f"Ingen kris? Ni har ju rasat med {_enheter_str(relativ)}!"
                )
                riktning_subst = "minskning"

            info = (
                f"{inledning}<br><br>"
                f"Partiledaren säger i en intervju: <i>'{pl_citat}'</i><br><br>"
                f"En politisk motståndare kommenterar i ett inlägg: <i>'{ms_citat}'</i>"
            )

            ratt_map = {
                'bara_partiledaren': "Bara partiledaren",
                'bara_motstandaren': "Bara den politiska motståndaren",
                'bada_ratt': "Båda har rätt",
                'bada_fel': "Båda har fel",
            }
            ratt = ratt_map[utfall]
            alts = [
                "Bara partiledaren",
                "Bara den politiska motståndaren",
                "Båda har rätt",
                "Båda har fel",
            ]

            bas_forklaring = (
                f"Förändringen är {_enheter_str(diff)} (skillnaden mellan {_fmt(start)}\xa0% och {_fmt(nytt)}\xa0%), "
                f"vilket motsvarar en relativ {riktning_subst} på {_fmt(diff)} / {_fmt(start)} = {_fmt(diff / start)}, alltså {_fmt(relativ)}\xa0%."
            )
            utfall_forklaring = {
                'bara_partiledaren': "Bara partiledaren använder rätt enhet; motståndaren blandar ihop procent och procentenheter.",
                'bara_motstandaren': "Bara motståndaren använder rätt enhet; partiledaren blandar ihop procent och procentenheter.",
                'bada_ratt': "Båda har rätt – de beskriver samma förändring, men den ene i procent och den andre i procentenheter.",
                'bada_fel': "Båda har fel eftersom båda blandar ihop procent och procentenheter.",
            }[utfall]

            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga="Vem uttrycker sig matematiskt korrekt?",
                ratt_svar=ratt,
                alternativ=alts,
                input_typ="radio",
                svarstyp="string",
                losningsforslag=f"{bas_forklaring} {utfall_forklaring}",
            )
        elif typ == 'batteriladdning':
            start = random.choice([10, 20, 25, 40])
            okning = random.choice([20, 30, 40, 50])
            nytt = start + okning
            relativ = _avrunda_heltal((okning / start) * 100)
            info = f"Du sätter din mobil på laddning. Batterinivån går från {start}\xa0% till {nytt}\xa0%."
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga="Hur stor är den procentuella (relativa) ökningen av din batterinivå?",
                ratt_svar=relativ,
                input_typ="text",
                svarstyp="int",
                suffix="%",
                losningsforslag=(
                    f"Batterinivån ökar med {nytt} - {start} = {okning}\xa0procentenheter. "
                    f"Den relativa ökningen är {okning} / {start} = {_fmt(okning / start)}, vilket motsvarar {relativ}\xa0%."
                ),
            )
        elif typ == 'skattesankning':
            ny = random.choice([30.0, 31.5, 32.0, 33.5])
            sankning = random.choice([0.5, 1.0, 1.5])
            gammal = round(ny + sankning, 1)
            info = f"Din kommun beslutar sig för att sänka kommunalskatten med {_enheter_str(sankning)}. Efter sänkningen är skatten {_fmt(ny)}\xa0%."
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga="Vad var kommunalskatten innan sänkningen?",
                ratt_svar=gammal,
                input_typ="text",
                svarstyp="float",
                suffix="%",
                losningsforslag=(
                    f"Eftersom sänkningen anges i procentenheter adderar du direkt: "
                    f"{_fmt(ny)} + {_fmt(sankning)} = {_fmt(gammal)}\xa0%."
                ),
            )
    else:  # Nivå 2
        typ = random.choice(['baklanges', 'flersteg', 'jamforelse', 'indexfalla'])
        if typ == 'baklanges':
            start, okning_enheter = random.choice([
                (4.0, 1.0), (4.0, 2.0), (5.0, 1.0), (5.0, 1.5),
                (5.0, 2.0), (6.0, 1.5), (8.0, 2.0), (10.0, 1.5), (10.0, 2.0),
            ])
            relativ_proc = _avrunda_heltal((okning_enheter / start) * 100)
            info = (
                f"Ett politiskt parti ökar sitt väljarstöd med {_enheter_str(okning_enheter)} i den senaste mätningen.<br><br>"
                f"Partiledaren är väldigt nöjd, eftersom detta motsvarar en relativ ökning av deras väljarstöd med exakt {relativ_proc}\xa0%."
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga="Vad var partiets väljarstöd (i procent) INNAN ökningen?",
                ratt_svar=start,
                input_typ="text",
                svarstyp="float",
                suffix="%",
                losningsforslag=(
                    f"Ökningen {_enheter_str(okning_enheter)} motsvarar {relativ_proc}\xa0% av det gamla stödet. "
                    f"Dela delen med andelen: {_fmt(okning_enheter)} / {_fmt(relativ_proc / 100)} = {_fmt(start)}\xa0%."
                ),
            )
        elif typ == 'flersteg':
            start = random.choice([3.0, 4.0, 5.0])
            relativ_okning = random.choice([20, 25, 50])
            ny_ranta_1 = round(start * (1 + relativ_okning / 100.0), 4)
            sankning_enheter = random.choice([0.5, 1.0])
            slut_ranta = round(ny_ranta_1 - sankning_enheter, 2)
            info = (
                f"En bank har en bolåneränta på {_fmt(start)}\xa0%. Först höjer de räntan med {relativ_okning}\xa0% (en relativ höjning). "
                f"Ett halvår senare sänker de den nya räntan med {_enheter_str(sankning_enheter)}."
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga="Vad är den nya räntan efter båda ändringarna?",
                ratt_svar=slut_ranta,
                input_typ="text",
                svarstyp="float",
                suffix="%",
                losningsforslag=(
                    f"Steg 1 (relativ höjning): {_fmt(start)} · {_fmt(1 + relativ_okning / 100)} = {_fmt(ny_ranta_1)}\xa0%. "
                    f"Steg 2 (sänkning i procentenheter): {_fmt(ny_ranta_1)} - {_fmt(sankning_enheter)} = {_fmt(slut_ranta)}\xa0%."
                ),
            )
        elif typ == 'jamforelse':
            giltiga = [
                (sA, rA, sB, oB)
                for sA, rA in [(20, 40), (20, 50), (20, 60), (25, 40), (25, 60)]
                for sB in [30, 40]
                for oB in [4, 5, 6]
                if _avrunda_heltal(sA * (1 + rA / 100.0)) != sB + oB
            ]
            start_A, relativ_okning_A, start_B, okning_enheter_B = random.choice(giltiga)
            ny_A = _avrunda_heltal(start_A * (1 + relativ_okning_A / 100.0))
            ny_B = start_B + okning_enheter_B
            diff = abs(ny_A - ny_B)
            info = (
                f"På en skola cyklar {start_A}\xa0% av tjejerna och {start_B}\xa0% av killarna till skolan.<br><br>"
                f"Efter en kampanj för bättre hälsa ökar andelen tjejer som cyklar med {relativ_okning_A}\xa0% (relativ ökning). "
                f"Samtidigt ökar andelen killar som cyklar med {_enheter_str(okning_enheter_B)}."
            )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga="Vad är skillnaden i procentenheter mellan tjejernas och killarnas nya andelar?",
                ratt_svar=diff,
                input_typ="text",
                svarstyp="int",
                suffix="procentenheter",
                losningsforslag=(
                    f"Tjejernas nya andel: {start_A} · {_fmt(1 + relativ_okning_A / 100)} = {ny_A}\xa0%. "
                    f"Killarnas nya andel: {start_B} + {okning_enheter_B} = {ny_B}\xa0%. "
                    f"Skillnaden är |{ny_A} - {ny_B}| = {_enheter_str(diff)}."
                ),
            )
        elif typ == 'indexfalla':
            start_index, okning_enheter = random.choice([
                (150, 6), (150, 9), (150, 12), (150, 15),
                (200, 6), (200, 8), (200, 10), (200, 14),
                (250, 10), (250, 15), (250, 20),
            ])
            nytt_index = start_index + okning_enheter
            faktisk_proc = _avrunda_heltal((okning_enheter / start_index) * 100)
            info = f"Prisindex för en kaffemaskin har gått från {start_index} till {nytt_index}. En butiksägare påstår att maskinens pris har ökat med {okning_enheter}\xa0% eftersom {nytt_index} - {start_index} = {okning_enheter}."
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga="Butiksägaren räknar fel. Vad är den faktiska procentuella prishöjningen?",
                ratt_svar=faktisk_proc,
                input_typ="text",
                svarstyp="int",
                suffix="%",
                losningsforslag=(
                    f"Dela förändringen med startindex: {okning_enheter} / {start_index} = {_fmt(okning_enheter / start_index)}, "
                    f"vilket motsvarar en prishöjning på {faktisk_proc}\xa0%."
                ),
            )
