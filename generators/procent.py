import random
from models import Uppgift
from utils import formatera_kr


def skapa_lan_uppgift(niva):
    if niva == 1:
        typ = random.choice(['arsranta', 'manadsranta', 'rak_amortering', 'kalkylblad_varde', 'kalkylblad_formel'])
        if typ == 'arsranta':
            kapital = random.choice([15000, 20000, 35000, 50000, 80000, 150000])
            ranta = random.choice([3, 4, 5, 6, 7, 8])
            return Uppgift(
                info_box_text=f"Du lånar {formatera_kr(kapital)}\xa0kr av banken med en årsränta på {ranta}\xa0%.",
                info_box_style="blue",
                fraga="Hur mycket får du betala i ränta under det första året? (Svara i kr)",
                ratt_svar=int(round(kapital * (ranta / 100))),
                input_typ="text", svarstyp="int", suffix="kr"
            )
        elif typ == 'manadsranta':
            kapital = random.choice([12000, 24000, 36000, 60000, 120000])
            ranta = random.choice([3, 4, 5, 6, 7, 8])
            return Uppgift(
                info_box_text=f"Du tar ett lån på {formatera_kr(kapital)}\xa0kr. Årsräntan är {ranta}\xa0%.",
                info_box_style="blue",
                fraga="Hur stor blir räntekostnaden för den allra första månaden? (Svara i kr)",
                ratt_svar=int(round((kapital * (ranta / 100)) / 12)),
                input_typ="text", svarstyp="int", suffix="kr"
            )
        elif typ == 'rak_amortering':
            ar = random.choice([2, 3, 4, 5, 10])
            amort = random.choice([500, 1000, 1500, 2000, 2500])
            return Uppgift(
                info_box_text=f"Du lånar {formatera_kr(amort * ar * 12)}\xa0kr som ska betalas tillbaka med rak amortering under {ar}\xa0år.",
                info_box_style="blue",
                fraga="Hur mycket ska du amortera varje månad? (Svara i kr)",
                ratt_svar=amort,
                input_typ="text", svarstyp="int", suffix="kr"
            )
        elif typ in ['kalkylblad_varde', 'kalkylblad_formel']:
            p_komb = random.choice([(60000, 5), (120000, 5), (120000, 10), (240000, 10), (240000, 20)])
            kapital, ar = p_komb
            ranta = random.choice([3, 4, 5, 6])
            amort = int(kapital / (ar * 12))
            manadsranta_kr = int(round(kapital * (ranta / 100) / 12))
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
                        info_box_text="Titta på kalkylarket nedan:", info_box_style="blue",
                        html_table=tabell_html,
                        fraga="I cell C2 skriver du in formeln: `=A2*B2/12`. Vilket värde kommer att visas i cell C2 när du trycker på Enter? (Svara i kr)",
                        ratt_svar=manadsranta_kr, input_typ="text", svarstyp="int", suffix="kr"
                    )
                elif subtyp == 'E2_tot':
                    return Uppgift(
                        info_box_text=f"Titta på kalkylarket nedan. Tänk dig att du redan har räknat ut att räntekostnaden i cell C2 blev {formatera_kr(manadsranta_kr)}\xa0kr.",
                        info_box_style="blue", html_table=tabell_html,
                        fraga="I cell E2 skriver du in formeln: `=C2+D2`. Vilket värde kommer att visas i cell E2? (Svara i kr)",
                        ratt_svar=manadsranta_kr + amort, input_typ="text", svarstyp="int", suffix="kr"
                    )
                elif subtyp == 'D2_amort':
                    return Uppgift(
                        info_box_text="Titta på kalkylarket nedan:", info_box_style="blue",
                        html_table=tabell_html,
                        fraga="Lånet ska betalas tillbaka med samma summa varje månad under den tid som står i cell F2. Hur stor blir amorteringen per månad? (Svara i kr)",
                        ratt_svar=amort, input_typ="text", svarstyp="int", suffix="kr"
                    )
                elif subtyp == 'tid_manader':
                    return Uppgift(
                        info_box_text="Titta på kalkylarket nedan:", info_box_style="blue",
                        html_table=tabell_html,
                        fraga="Om du amorterar det belopp som står i cell D2 varje månad, hur många MÅNADER kommer det ta innan hela lånet är noll?",
                        ratt_svar=ar * 12, input_typ="text", svarstyp="int", suffix="månader"
                    )
            elif typ == 'kalkylblad_formel':
                if subtyp == 'C2_ranta':
                    return Uppgift(
                        info_box_text="Titta på kalkylarket nedan:", info_box_style="blue",
                        html_table=tabell_html,
                        fraga="Vilken formel ska du skriva in i cell C2 för att kalkylarket ska räkna ut räntekostnaden för en månad?",
                        ratt_svar_lista=[
                            '=a2*b2/12', '=b2*a2/12', '=a2*(b2/100)/12', '=(a2*b2)/12',
                            '=a2/12*b2', '=b2/12*a2', '=a2*b2/100/12', '=(a2*b2/100)/12',
                            '=b2*a2/100/12', '=a2*(b2/12)', '=(a2/12)*b2', '=(b2/12)*a2'
                        ],
                        ratt_svar_visning="=A2*B2/12", ratt_svar="=A2*B2/12",
                        input_typ="text", svarstyp="kalkyl_formel"
                    )
                elif subtyp == 'E2_tot':
                    return Uppgift(
                        info_box_text="Titta på kalkylarket nedan:", info_box_style="blue",
                        html_table=tabell_html,
                        fraga="Vilken formel ska du skriva in i cell E2 för att kalkylarket ska räkna ut den totala månadskostnaden?",
                        ratt_svar_lista=['=c2+d2', '=d2+c2'],
                        ratt_svar_visning="=C2+D2", ratt_svar="=C2+D2",
                        input_typ="text", svarstyp="kalkyl_formel"
                    )
                elif subtyp == 'D2_amort':
                    return Uppgift(
                        info_box_text="Titta på kalkylarket nedan:", info_box_style="blue",
                        html_table=tabell_html,
                        fraga="Vilken formel ska du skriva in i cell D2 för att räkna ut amorteringen per månad? Tänk på att löptiden i F2 anges i år.",
                        ratt_svar_lista=[
                            '=a2/(f2*12)', '=a2/(12*f2)', '=(a2/f2)/12',
                            '=(a2/12)/f2', '=a2/f2/12', '=a2/12/f2'
                        ],
                        ratt_svar_visning="=A2/(F2*12)", ratt_svar="=A2/(F2*12)",
                        input_typ="text", svarstyp="kalkyl_formel"
                    )
                elif subtyp == 'tid_manader':
                    return Uppgift(
                        info_box_text="Titta på kalkylarket nedan:", info_box_style="blue",
                        html_table=tabell_html,
                        fraga="Du vill räkna ut hur många MÅNADER det tar att betala av hela lånet om du amorterar det belopp som står i cell D2. Vilken formel använder du?",
                        ratt_svar_lista=['=a2/d2'],
                        ratt_svar_visning="=A2/D2", ratt_svar="=A2/D2",
                        input_typ="text", svarstyp="kalkyl_formel"
                    )
                elif subtyp == 'F2_tid_ar':
                    return Uppgift(
                        info_box_text="Titta på kalkylarket nedan:", info_box_style="blue",
                        html_table=tabell_html,
                        fraga="Vilken formel kan du skriva i cell F2 för att räkna ut hur många ÅR lånet ska betalas tillbaka på, om du amorterar det belopp som står i D2 varje månad?",
                        ratt_svar_lista=[
                            '=(a2/d2)/12', '=a2/(d2*12)', '=(a2/12)/d2',
                            '=a2/d2/12', '=a2/12/d2', '=a2/(12*d2)'
                        ],
                        ratt_svar_visning="=(A2/D2)/12", ratt_svar="=(A2/D2)/12",
                        input_typ="text", svarstyp="kalkyl_formel"
                    )
    else:
        typ = random.choice(['manadskostnad_1', 'manadskostnad_2', 'snabblan'])
        if typ in ['manadskostnad_1', 'manadskostnad_2']:
            p = random.choice([
                {"K": 60000, "ar": 5, "amort": 1000, "rantor": [3, 6, 9]},
                {"K": 120000, "ar": 5, "amort": 2000, "rantor": [3, 6, 9]},
                {"K": 72000, "ar": 3, "amort": 2000, "rantor": [3, 4, 5, 6]}
            ])
            ranta = random.choice(p["rantor"])
            avgift = random.choice([25, 35, 45])
            if typ == 'manadskostnad_1':
                svar = int(round(p["amort"] + (p["K"] * (ranta / 100)) / 12 + avgift))
                return Uppgift(
                    info_box_text=f"Du köper en bil för {formatera_kr(p['K'])}\xa0kr på avbetalning. Lånet har rak amortering över {p['ar']}\xa0år och en årsränta på {ranta}\xa0%. Banken tar också ut en aviseringsavgift på {avgift}\xa0kr/månad.",
                    info_box_style="blue",
                    fraga="Vad blir din TOTALA månadskostnad den första månaden? (Svara i hela kronor)",
                    ratt_svar=svar, input_typ="text", svarstyp="int", suffix="kr"
                )
            else:
                svar = int(round(p["amort"] + ((p["K"] - p["amort"]) * (ranta / 100)) / 12 + avgift))
                return Uppgift(
                    info_box_text=f"Du tar ett lån på {formatera_kr(p['K'])}\xa0kr med rak amortering över {p['ar']}\xa0år och en årsränta på {ranta}\xa0%. Aviseringsavgiften är {avgift}\xa0kr/månad.",
                    info_box_style="blue",
                    fraga="När du ska betala din ANDRA faktura har lånet minskat. Vad blir din TOTALA månadskostnad den andra månaden? (Svara avrundat till hela kronor)",
                    ratt_svar=svar, input_typ="text", svarstyp="int", suffix="kr"
                )
        elif typ == 'snabblan':
            kapital = random.choice([3000, 4000, 5000, 8000])
            manadsranta = random.choice([2, 3, 4, 5])
            upplagg = random.choice([295, 395, 495])
            avi = random.choice([35, 45, 55])
            return Uppgift(
                info_box_text=f"Du tar ett snabblån på {formatera_kr(kapital)}\xa0kr som ska betalas tillbaka i sin helhet efter exakt en månad. Uppläggningsavgiften är {upplagg}\xa0kr, aviseringsavgiften {avi}\xa0kr och månadsräntan är {manadsranta}\xa0%.",
                info_box_style="blue",
                fraga="Hur mycket måste du totalt betala tillbaka när månaden är slut? (Svara i kr)",
                ratt_svar=int(round(kapital + kapital * (manadsranta / 100) + upplagg + avi)),
                input_typ="text", svarstyp="int", suffix="kr"
            )


def skapa_ff_uppgift(niva):
    fmt = lambda v: f"{round(v, 4):g}".replace(".", ",")
    if niva == 1:
        typ = random.choice([
            'berakna_ff',
            'nytt_pris',
            'hitta_procent',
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
                info_box_text=f"Ett pris {riktning} med {fmt(procent)}\xa0%.",
                info_box_style="green",
                fraga="Vad blir förändringsfaktorn? (Svara med decimaltal)",
                ratt_svar=ff,
                input_typ="text",
                svarstyp="float",
                losningsforslag=f"100\xa0% {tecken} {fmt(procent)}\xa0% = {fmt(ny_proc)}\xa0%. Dela med 100 så får du förändringsfaktorn {fmt(ff)}.",
            )
        elif typ == 'hitta_procent':
            riktning = random.choice(['ökar', 'minskar'])
            procent = round(random.uniform(1.5, 95.5), 1) if random.choice([True, False]) else random.randint(5, 95)
            ff = round(1 + (procent / 100) if riktning == 'ökar' else 1 - (procent / 100), 4)
            if riktning == 'ökar':
                forklaring = f"Förändringsfaktorn {fmt(ff)} är större än 1. ({fmt(ff)} - 1) · 100 = +{fmt(procent)}\xa0%, alltså en ökning med {fmt(procent)}\xa0%."
            else:
                forklaring = f"Förändringsfaktorn {fmt(ff)} är mindre än 1. (1 - {fmt(ff)}) · 100 = {fmt(procent)}\xa0%, alltså en sänkning (-{fmt(procent)}\xa0%)."
            return Uppgift(
                info_box_text=f"En förändringsfaktor är {fmt(ff)}.",
                info_box_style="green",
                fraga="Vilken procentuell förändring motsvarar detta? (En sänkning svaras med minus, t.ex. -12,5)",
                ratt_svar=procent if riktning == 'ökar' else -procent,
                input_typ="text",
                svarstyp="procent",
                losningsforslag=forklaring,
            )
        elif typ == 'nytt_pris':
            startpris = random.choice([100, 200, 250, 400, 500, 800, 1000, 1500])
            riktning = random.choice(['höjs', 'sänks'])
            procent = random.choice([10, 15, 20, 25, 30, 40, 50, 12.5])
            ff = round(1 + procent / 100, 4) if riktning == 'höjs' else round(1 - procent / 100, 4)
            nytt = int(round(startpris * ff))
            return Uppgift(
                info_box_text=f"En vara kostar {formatera_kr(startpris)}\xa0kr. Priset {riktning} med {fmt(procent)}\xa0%.",
                info_box_style="green",
                fraga="Vad blir det nya priset? (Svara i hela kronor)",
                ratt_svar=nytt,
                input_typ="text",
                svarstyp="int",
                suffix="kr",
                losningsforslag=f"Förändringsfaktorn är {fmt(ff)}. Multiplicera startpriset med förändringsfaktorn: {formatera_kr(startpris)} · {fmt(ff)} = {formatera_kr(nytt)}\xa0kr.",
            )
        elif typ == 'flera_steg_pris':
            if random.choice([True, False]):
                startpris = random.choice([400, 500, 600, 800, 1000, 1200, 1500, 2000])
                p1 = random.choice([10, 20, 25, 30])
                p2 = random.choice([10, 15, 20])
                f1 = round(1 - p1 / 100, 4)
                f2 = round(1 - p2 / 100, 4)
                slutpris = int(round(startpris * f1 * f2))
                info = f"En vinterjacka kostar {formatera_kr(startpris)}\xa0kr. På rean sänks priset först med {p1}\xa0%. Som medlem får du sedan ytterligare {p2}\xa0% rabatt på det redan sänkta priset."
                fraga = "Vad får du betala för jackan? (Svara avrundat till hela kronor)"
            else:
                startpris = random.choice([500, 800, 1000, 1200, 1500, 2000, 2500])
                r1, r2 = random.choice([('höjs', 'sänks'), ('sänks', 'höjs'), ('höjs', 'höjs')])
                p1 = random.choice([10, 15, 20, 25])
                p2 = random.choice([10, 15, 20, 25])
                f1 = round(1 + p1 / 100 if r1 == 'höjs' else 1 - p1 / 100, 4)
                f2 = round(1 + p2 / 100 if r2 == 'höjs' else 1 - p2 / 100, 4)
                slutpris = int(round(startpris * f1 * f2))
                info = f"En vara kostar {formatera_kr(startpris)}\xa0kr. Priset {r1} först med {p1}\xa0% och {r2} därefter med {p2}\xa0%."
                fraga = "Vad blir det nya priset efter båda ändringarna? (Svara avrundat till hela kronor)"
            return Uppgift(
                info_box_text=info,
                info_box_style="green",
                fraga=fraga,
                ratt_svar=slutpris,
                input_typ="text",
                svarstyp="int",
                suffix="kr",
                undertext="Räkna med förändringsfaktorerna i följd.",
                losningsforslag=f"Förändringsfaktorerna är {fmt(f1)} och {fmt(f2)}. Multiplicera i följd: {formatera_kr(startpris)} · {fmt(f1)} · {fmt(f2)} = {formatera_kr(slutpris)}\xa0kr.",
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
            tot_proc = int(round((tot_ff - 1) * 100))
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
                undertext="Multiplicera de två förändringsfaktorerna med varandra.",
                losningsforslag=f"Den sammanlagda förändringsfaktorn är {fmt(f1)} · {fmt(f2)} = {fmt(tot_ff)}, och {tolkning}",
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
            nytt_pris = int(round(gammalt_pris * tot_ff))
            return Uppgift(
                info_box_text=f"Efter att priset på en vara {r1} med {p1}\xa0% och därefter {r2} med {p2}\xa0% kostar den nu {formatera_kr(nytt_pris)}\xa0kr.",
                info_box_style="green",
                fraga="Vad kostade varan från början? (Svara i hela kronor)",
                ratt_svar=gammalt_pris,
                input_typ="text",
                svarstyp="int",
                suffix="kr",
                undertext="Räkna ut den totala förändringsfaktorn och dividera det nya priset med den.",
                losningsforslag=f"Den sammanlagda förändringsfaktorn är {fmt(f1)} · {fmt(f2)} = {fmt(tot_ff)}. Dividera det nya priset med förändringsfaktorn: {formatera_kr(nytt_pris)} / {fmt(tot_ff)} = {formatera_kr(gammalt_pris)}\xa0kr.",
            )
        elif typ == 'samma_ff_varde':
            if random.choice([True, False]):
                kapital = random.choice([5000, 10000, 15000, 20000, 25000, 50000])
                ranta = random.choice([2, 2.5, 3, 3.5, 4, 5])
                ar = random.choice([3, 4, 5, 6])
                ff = round(1 + ranta / 100, 4)
                slutvarde = int(round(kapital * (ff ** ar)))
                info = f"Du sätter in {formatera_kr(kapital)}\xa0kr på ett sparkonto med {fmt(ranta)}\xa0% årsränta. Du gör inga insättningar eller uttag."
                fraga = f"Hur mycket pengar finns på kontot efter {ar}\xa0år? (Svara avrundat till hela kronor)"
                forklaring = f"Förändringsfaktorn varje år är {fmt(ff)}. Efter {ar}\xa0år blir beloppet {formatera_kr(kapital)} · {fmt(ff)}^{ar} ≈ {formatera_kr(slutvarde)}\xa0kr."
            else:
                startvarde = random.choice([15000, 20000, 30000, 50000, 80000, 120000])
                minskning = random.choice([10, 12, 15, 20])
                ar = random.choice([3, 4, 5])
                ff = round(1 - minskning / 100, 4)
                slutvarde = int(round(startvarde * (ff ** ar)))
                foremal = random.choice(["moped", "begagnad bil", "elcykel", "datorutrustning"])
                info = f"Du köper en {foremal} för {formatera_kr(startvarde)}\xa0kr. Värdet minskar med i genomsnitt {minskning}\xa0% per år."
                fraga = f"Vad är värdet efter {ar}\xa0år? (Svara avrundat till hela kronor)"
                forklaring = f"Förändringsfaktorn varje år är {fmt(ff)}. Efter {ar}\xa0år är värdet {formatera_kr(startvarde)} · {fmt(ff)}^{ar} ≈ {formatera_kr(slutvarde)}\xa0kr."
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
                tot_proc = round((tot_ff - 1) * 100, 1)
                info = f"Hyran för en lägenhet höjs med {fmt(p)}\xa0% varje år under {ar}\xa0år."
                fraga = f"Med hur många procent har hyran ökat totalt under dessa {ar}\xa0år? (Svara med en decimal)"
                forklaring = f"Förändringsfaktorn är {fmt(ff)} varje år. Efter {ar}\xa0år är den totala förändringsfaktorn {fmt(ff)}^{ar} ≈ {fmt(tot_ff)}, vilket motsvarar en ökning med {fmt(tot_proc)}\xa0%."
            else:
                p = random.choice([10, 15, 20, 25])
                ar = random.choice([3, 4])
                ff = round(1 - p / 100, 4)
                tot_ff = ff ** ar
                tot_proc = round((1 - tot_ff) * 100, 1)
                info = f"Värdet på en maskin minskar med {p}\xa0% varje år under {ar}\xa0år."
                fraga = f"Med hur många procent har värdet minskat totalt efter {ar}\xa0år? (Svara med en decimal)"
                forklaring = f"Förändringsfaktorn är {fmt(ff)} varje år. Efter {ar}\xa0år är den totala förändringsfaktorn {fmt(ff)}^{ar} ≈ {fmt(tot_ff)}, vilket motsvarar en minskning med {fmt(tot_proc)}\xa0%."
            return Uppgift(
                info_box_text=info,
                info_box_style="green",
                fraga=fraga,
                ratt_svar=tot_proc,
                input_typ="text",
                svarstyp="procent",
                undertext="Beräkna först den totala förändringsfaktorn för hela perioden.",
                losningsforslag=forklaring,
            )
    else:
        typ = random.choice(['hitta_gammalt', 'upprepad_procent'])
        if typ == 'hitta_gammalt':
            gammalt_pris = random.choice([400, 500, 800, 1000, 1200, 1500, 2000])
            procent = random.choice([10, 20, 25, 30, 40, 50])
            riktning = random.choice(['höjs', 'sänks'])
            ff = round(1 + procent / 100, 4) if riktning == 'höjs' else round(1 - procent / 100, 4)
            nytt_pris = int(round(gammalt_pris * ff))
            return Uppgift(
                info_box_text=f"Efter att priset på en vara {riktning} med {procent}\xa0% kostar den nu {formatera_kr(nytt_pris)}\xa0kr.",
                info_box_style="green",
                fraga="Vad kostade varan från början? (Svara i hela kronor)",
                ratt_svar=gammalt_pris,
                input_typ="text",
                svarstyp="int",
                suffix="kr",
                losningsforslag=f"Förändringsfaktorn är {fmt(ff)}. Dividera det nya priset med förändringsfaktorn: {formatera_kr(nytt_pris)} / {fmt(ff)} = {formatera_kr(gammalt_pris)}\xa0kr.",
            )
        elif typ == 'upprepad_procent':
            p1 = random.choice([10, 20, 25, 30])
            p2 = random.choice([10, 20, 25, 30])
            r1 = random.choice(['ökar', 'minskar'])
            r2 = random.choice(['ökar', 'minskar'])
            f1 = round((1 + p1 / 100) if r1 == 'ökar' else (1 - p1 / 100), 4)
            f2 = round((1 + p2 / 100) if r2 == 'ökar' else (1 - p2 / 100), 4)
            tot_ff = round(f1 * f2, 4)
            return Uppgift(
                info_box_text=f"Priset på en produkt {r1} först med {p1}\xa0% och {r2} därefter med {p2}\xa0%.",
                info_box_style="green",
                fraga="Vad är den totala förändringsfaktorn för båda ändringarna tillsammans? (Svara med decimaltal)",
                ratt_svar=tot_ff,
                input_typ="text",
                svarstyp="float",
                losningsforslag=f"Multiplicera de två förändringsfaktorerna med varandra: {fmt(f1)} · {fmt(f2)} = {fmt(tot_ff)}.",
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
    fmt = lambda v: f"{round(v, 4):g}".replace(".", ",")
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
            P0 = random.choice([50, 100, 200, 250, 400, 500])
            idx_val = random.choice([110, 120, 125, 130, 140, 150])
            P1 = int(round(P0 * idx_val / 100))
            return Uppgift(
                info_box_text=f"År {start_ar} (basår) kostade en vara {P0}\xa0kr. År {senare_ar} kostar samma vara {P1}\xa0kr.",
                info_box_style="green",
                fraga=f"Vilket index har varan år {senare_ar}? (Svara med ett heltal)",
                ratt_svar=idx_val,
                input_typ="text",
                svarstyp="int",
                losningsforslag=f"Dela det nya priset med basårets pris och multiplicera med 100: ({P1} / {P0}) · 100 = {idx_val}.",
            )
        elif typ == 'index_nytt_varde':
            start_ar = random.randint(2018, 2020)
            ar_lista = [start_ar + k for k in range(5)]
            P0 = random.choice([100, 200, 500, 1000, 2000, 5000])
            idx_val = random.choice([112, 115, 120, 130, 140, 150])
            P1 = int(round(P0 * idx_val / 100))
            mal_pos = random.randint(2, 4)
            index_lista = [100]
            for k in range(1, 5):
                if k == mal_pos:
                    index_lista.append(idx_val)
                elif k < mal_pos:
                    index_lista.append(round(100 + (idx_val - 100) * (k / mal_pos)))
                else:
                    index_lista.append(index_lista[-1] + random.randint(4, 10))
            tabell = _bygg_indextabell_html(ar_lista, index_lista)
            vara = random.choice(varor)
            return Uppgift(
                info_box_text=f"Tabellen visar {vara} (basår {start_ar}). En vara kostade {P0}\xa0kr år {start_ar}.",
                info_box_style="green",
                html_table=tabell,
                fraga=f"Vad kostar varan år {ar_lista[mal_pos]}? (Svara i kr)",
                ratt_svar=P1,
                input_typ="text",
                svarstyp="int",
                suffix="kr",
                losningsforslag=f"Läs av index för år {ar_lista[mal_pos]} i tabellen ({idx_val}). Förändringsfaktorn är {idx_val}/100 = {fmt(idx_val/100)}, så priset blir {P0} · {fmt(idx_val/100)} = {P1}\xa0kr.",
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
                index_lista[k] = round(100 + (i1 - 100) * (k / pos1))
            for k in range(pos1 + 1, pos2):
                index_lista[k] = round(i1 + (i2 - i1) * ((k - pos1) / (pos2 - pos1)))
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
                losningsforslag=f"Läs av värdena i tabellen: år {ar_1} var index {i1} och år {ar_2} var index {i2}. Förändringsfaktorn är {i2} / {i1} = {fmt(i2/i1)}, vilket motsvarar en ökning med {ans}\xa0%.",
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
            base_lon = random.choice([20000, 25000, 30000, 35000])
            new_lon = int(round(base_lon * (kpi / 100) * lon_faktor))
            reallon = int(round(new_lon / (kpi / 100)))
            return Uppgift(
                info_box_text=f"År {ar_1} är KPI 100 och din månadslön är {formatera_kr(base_lon)}\xa0kr. År {ar_2} är KPI {kpi} och din lön har ökat till {formatera_kr(new_lon)}\xa0kr.",
                info_box_style="green",
                fraga=f"Vad är din lön år {ar_2} omräknad till penningvärdet för år {ar_1} (så kallad reallön)?",
                ratt_svar=reallon,
                input_typ="text",
                svarstyp="int",
                suffix="kr",
                losningsforslag=f"Dividera lönen år {ar_2} med KPI och multiplicera med 100: ({formatera_kr(new_lon)} / {kpi}) · 100 = {formatera_kr(reallon)}\xa0kr.",
            )


def skapa_procent_vs_enheter_uppgift(niva=1):
    if niva == 1:
        typ = random.choice(['rantehojning', 'valbarometern', 'batteriladdning', 'skattesankning'])
        if typ == 'rantehojning':
            start, hojning_enheter = random.choice([
                (1.5, 1.5), (2.0, 0.5), (2.0, 1.0), (2.0, 1.5),
                (2.5, 0.5), (2.5, 1.0), (2.5, 1.5), (3.0, 1.5), (4.0, 1.0)
            ])
            ny_ranta = round(start + hojning_enheter, 1)
            relativ = int(round((hojning_enheter / start) * 100))
            fraga_typ = random.choice(['enheter', 'procent'])
            info = f"Banken höjer räntan på ditt bolån från {str(start).replace('.', ',')}\xa0% till {str(ny_ranta).replace('.', ',')}\xa0%."
            if fraga_typ == 'enheter':
                return Uppgift(
                    info_box_text=info, info_box_style="blue",
                    fraga="Med hur många procentenheter har räntan höjts?",
                    ratt_svar=hojning_enheter, input_typ="text", svarstyp="float", suffix="procentenheter"
                )
            else:
                return Uppgift(
                    info_box_text=info, info_box_style="blue",
                    fraga="Med hur många procent har din räntekostnad ökat?",
                    ratt_svar=relativ, input_typ="text", svarstyp="int", suffix="%"
                )
        elif typ == 'valbarometern':
            start = random.choice([4.0, 5.0, 8.0])
            nytt = start + random.choice([1.0, 2.0])
            relativ = int(round(((nytt - start) / start) * 100))
            info = (
                f"Ett politiskt parti ökar sitt väljarstöd från {str(start).replace('.', ',')}\xa0% till {str(nytt).replace('.', ',')}\xa0% i en ny mätning.<br><br>"
                f"Partiledaren jublar i en intervju och säger: <i>'Fantastiskt! Vårt stöd har ökat med {relativ}\xa0%!'</i><br><br>"
                f"En politisk motståndare twittrar: <i>'Vilken överdrift, ni har ju bara ökat med {str(nytt - start).replace('.', ',')}\xa0%.'</i>"
            )
            ratt = "Bara partiledaren (motståndaren blandar ihop % och procentenheter)"
            alts = [ratt, "Bara den politiska motståndaren", "Båda har rätt", "Båda har fel"]
            random.shuffle(alts)
            return Uppgift(
                info_box_text=info, info_box_style="blue",
                fraga="Vem uttrycker sig matematiskt korrekt?",
                ratt_svar=ratt, alternativ=alts, input_typ="radio", svarstyp="string"
            )
        elif typ == 'batteriladdning':
            start = random.choice([10, 20, 25, 40])
            okning = random.choice([20, 30, 40, 50])
            nytt = start + okning
            relativ = int(round((okning / start) * 100))
            info = f"Du sätter din mobil på laddning. Batterinivån går från {start}\xa0% till {nytt}\xa0%."
            return Uppgift(
                info_box_text=info, info_box_style="blue",
                fraga="Hur stor är den procentuella (relativa) ökningen av din batterinivå?",
                ratt_svar=relativ, input_typ="text", svarstyp="int", suffix="%"
            )
        elif typ == 'skattesankning':
            ny = random.choice([30.0, 31.5, 32.0, 33.5])
            sankning = random.choice([0.5, 1.0, 1.5])
            gammal = round(ny + sankning, 1)
            info = f"Din kommun beslutar sig för att sänka kommunalskatten med {str(sankning).replace('.', ',')}\xa0procentenheter. Efter sänkningen är skatten {str(ny).replace('.', ',')}\xa0%."
            return Uppgift(
                info_box_text=info, info_box_style="blue",
                fraga="Vad var kommunalskatten innan sänkningen?",
                ratt_svar=gammal, input_typ="text", svarstyp="float", suffix="%"
            )
    else:  # Nivå 2
        typ = random.choice(['baklanges', 'flersteg', 'jamforelse', 'indexfalla'])
        if typ == 'baklanges':
            start, okning_enheter = random.choice([
                (4.0, 1.0), (4.0, 2.0), (5.0, 1.0), (5.0, 1.5),
                (5.0, 2.0), (6.0, 1.5), (8.0, 2.0), (10.0, 1.5), (10.0, 2.0)
            ])
            relativ_proc = int(round((okning_enheter / start) * 100))
            info = (
                f"Ett politiskt parti ökar sitt väljarstöd med {str(okning_enheter).replace('.', ',')}\xa0procentenheter i den senaste mätningen.<br><br>"
                f"Partiledaren är väldigt nöjd, eftersom detta motsvarar en relativ ökning av deras väljarstöd med exakt {relativ_proc}\xa0%."
            )
            return Uppgift(
                info_box_text=info, info_box_style="blue",
                fraga="Vad var partiets väljarstöd (i procent) INNAN ökningen?",
                ratt_svar=start, input_typ="text", svarstyp="float", suffix="%"
            )
        elif typ == 'flersteg':
            start = random.choice([3.0, 4.0, 5.0])
            relativ_okning = random.choice([20, 25, 50])
            ny_ranta_1 = start * (1 + relativ_okning / 100.0)
            sankning_enheter = random.choice([0.5, 1.0])
            slut_ranta = round(ny_ranta_1 - sankning_enheter, 2)
            info = f"En bank har en bolåneränta på {str(start).replace('.', ',')}\xa0%. Först höjer de räntan med {relativ_okning}\xa0% (en relativ höjning). Ett halvår senare sänker de den nya räntan med {str(sankning_enheter).replace('.', ',')}\xa0procentenheter."
            return Uppgift(
                info_box_text=info, info_box_style="blue",
                fraga="Vad är den nya räntan efter båda ändringarna?",
                ratt_svar=slut_ranta, input_typ="text", svarstyp="float", suffix="%"
            )
        elif typ == 'jamforelse':
            start_A, relativ_okning_A = random.choice([
                (20, 40), (20, 50), (20, 60), (25, 40), (25, 60)
            ])
            start_B = random.choice([30, 40])
            okning_enheter_B = random.choice([4, 5, 6])
            ny_A = int(round(start_A * (1 + relativ_okning_A / 100.0)))
            ny_B = start_B + okning_enheter_B
            diff = abs(ny_A - ny_B)
            info = (
                f"På en skola cyklar {start_A}\xa0% av tjejerna och {start_B}\xa0% av killarna till skolan.<br><br>"
                f"Efter en kampanj för bättre hälsa ökar andelen tjejer som cyklar med {relativ_okning_A}\xa0% (relativ ökning). Samtidigt ökar andelen killar som cyklar med {okning_enheter_B}\xa0procentenheter."
            )
            return Uppgift(
                info_box_text=info, info_box_style="blue",
                fraga="Vad är skillnaden i procentenheter mellan tjejernas och killarnas nya andelar?",
                ratt_svar=diff, input_typ="text", svarstyp="int", suffix="procentenheter"
            )
        elif typ == 'indexfalla':
            start_index, okning_enheter = random.choice([
                (150, 6), (150, 9), (150, 12), (150, 15),
                (200, 6), (200, 8), (200, 10), (200, 14),
                (250, 10), (250, 15), (250, 20)
            ])
            nytt_index = start_index + okning_enheter
            faktisk_proc = int(round((okning_enheter / start_index) * 100))
            info = f"Prisindex för en kaffemaskin har gått från {start_index} till {nytt_index}. En butiksägare påstår att maskinens pris har ökat med {okning_enheter}\xa0% eftersom {nytt_index} - {start_index} = {okning_enheter}."
            return Uppgift(
                info_box_text=info, info_box_style="blue",
                fraga="Butiksägaren räknar fel. Vad är den faktiska procentuella prishöjningen?",
                ratt_svar=faktisk_proc, input_typ="text", svarstyp="int", suffix="%"
            )
