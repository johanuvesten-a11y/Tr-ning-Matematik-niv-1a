import random
from fractions import Fraction
from models import Uppgift
from graphics import rita_traddiagram


def skapa_slump_uppgift(niva):
    fmt = lambda v: f"{round(v, 4):g}".replace(".", ",")

    if niva == 1:
        typ = random.choice([
            'flerval_uppstallning',
            'berakna_enkla',
            'enkel_dragning',
            'tarning_mynt',
            'trad_berakna',
            'trad_saknas',
            'komplement_procent_decimal',
            'oberoende_procent_decimal',
            'empirisk_procent_decimal',
            'trad_decimal',
        ])
        if typ == 'trad_berakna':
            A, B = random.randint(3, 6), random.randint(3, 6)
            tot = A + B
            p1, p2 = Fraction(A, tot), Fraction(B, tot)
            p3, p4 = Fraction(A - 1, tot - 1), Fraction(B, tot - 1)
            p5, p6 = Fraction(A, tot - 1), Fraction(B - 1, tot - 1)
            gren_texter = [f"{p.numerator}/{p.denominator}" for p in [p1, p2, p3, p4, p5, p6]]
            fraga_val = random.choice(['två röda', 'två blå', 'exakt en av varje färg'])
            if fraga_val == 'två röda':
                ratt_svar = p1 * p3
                forklaring = f"Följ grenen Röd → Röd och multiplicera sannolikheterna: ({A}/{tot}) · ({A-1}/{tot-1})."
            elif fraga_val == 'två blå':
                ratt_svar = p2 * p6
                forklaring = f"Följ grenen Blå → Blå och multiplicera sannolikheterna: ({B}/{tot}) · ({B-1}/{tot-1})."
            else:
                ratt_svar = (p1 * p4) + (p2 * p5)
                forklaring = "Två grenar ger en av varje färg (Röd → Blå samt Blå → Röd). Multiplicera längs varje gren och addera sedan resultaten."
            return Uppgift(
                info_box_text=f"I en påse finns {A} röda och {B} blå kulor. Träddiagrammet visar vad som kan hända om du drar två kulor utan återläggning.",
                info_box_style="pink",
                plotly_fig=rita_traddiagram(gren_texter, "Röd", "Blå"),
                fraga=f"Vad är sannolikheten att du drar {fraga_val}? (Svara i bråkform)",
                ratt_svar=ratt_svar,
                input_typ="text",
                svarstyp="fraction",
                undertext="Svara i bråkform med ett snedstreck (t.ex. 3/8). Bråket behöver inte vara förkortat maximalt.",
                losningsforslag=forklaring,
            )
        elif typ == 'trad_saknas':
            A, B = random.randint(3, 7), random.randint(3, 7)
            tot = A + B
            fractions = [
                Fraction(A, tot),
                Fraction(B, tot),
                Fraction(A - 1, tot - 1),
                Fraction(B, tot - 1),
                Fraction(A, tot - 1),
                Fraction(B - 1, tot - 1),
            ]
            gren_texter = [f"{p.numerator}/{p.denominator}" for p in fractions]
            saknad_idx = random.randint(0, 5)
            ratt_svar = fractions[saknad_idx]
            gren_texter[saknad_idx] = "x"
            return Uppgift(
                info_box_text=f"I en påse finns {A} röda och {B} blå kulor. Du drar två kulor utan återläggning.",
                info_box_style="pink",
                plotly_fig=rita_traddiagram(gren_texter, "Röd", "Blå"),
                fraga="Ett värde i träddiagrammet har bytts ut mot 'x'. Vilket bråktal ska stå istället för x i diagrammet?",
                ratt_svar=ratt_svar,
                input_typ="text",
                svarstyp="fraction",
                undertext="Svara i bråkform med ett snedstreck (t.ex. 3/8). Bråket behöver inte vara förkortat maximalt.",
                losningsforslag="Summan av sannolikheterna från en och samma förgrening är alltid 1, och vid dragning utan återläggning minskar totala antalet kulor med 1 i andra dragningen.",
            )
        elif typ == 'flerval_uppstallning':
            A, B = random.randint(3, 7), random.randint(3, 7)
            tot = A + B
            ratt = f"\\dfrac{{{A}}}{{{tot}}} \\cdot \\dfrac{{{A-1}}}{{{tot-1}}}"
            alt = [
                ratt,
                f"\\dfrac{{{A}}}{{{tot}}} \\cdot \\dfrac{{{A}}}{{{tot}}}",
                f"\\dfrac{{{A}}}{{{tot}}} + \\dfrac{{{A-1}}}{{{tot-1}}}",
                f"\\dfrac{{{A}}}{{{tot}}} \\cdot \\dfrac{{{A-1}}}{{{tot}}}",
            ]
            random.shuffle(alt)
            return Uppgift(
                info_box_text=f"I en påse finns {A} röda och {B} gröna godisbitar. Du drar två godisbitar slumpmässigt utan att titta.",
                info_box_style="pink",
                fraga="Vilken beräkning ger sannolikheten att du får två röda godisbitar?",
                ratt_svar=f"${ratt}$",
                alternativ=[f"${a}$" for a in alt],
                input_typ="radio",
                svarstyp="string",
                undertext="Välj det alternativ som visar rätt uträkning.",
            )
        elif typ == 'berakna_enkla':
            tot = random.randint(4, 12)
            vinst, nit = 1, tot - 1
            return Uppgift(
                info_box_text=f"Ett lyckohjul har {tot}\xa0lika stora fält. Endast {vinst} av fälten ger vinst och {nit} ger nit. Du snurrar hjulet två gånger.",
                info_box_style="pink",
                fraga="Vad är sannolikheten att du vinner på båda snurren?",
                ratt_svar=Fraction(vinst, tot) * Fraction(vinst, tot),
                input_typ="text",
                svarstyp="fraction",
                undertext="Svara i bråkform med ett snedstreck (t.ex. 3/8). Bråket behöver inte vara förkortat maximalt.",
            )
        elif typ == 'enkel_dragning':
            farg1_plur, farg1_sing = random.choice([('röda', 'röd'), ('gröna', 'grön'), ('blåa', 'blå')])
            farg2_plur, farg2_sing = random.choice([('gula', 'gul'), ('svarta', 'svart'), ('vita', 'vit')])
            A, B = random.randint(3, 8), random.randint(3, 8)
            return Uppgift(
                info_box_text=f"I en påse finns {A} {farg1_plur} och {B} {farg2_plur} kulor. Du drar en kula utan att titta.",
                info_box_style="pink",
                fraga=f"Vad är sannolikheten att du drar en {farg1_sing} kula?",
                ratt_svar=Fraction(A, A + B),
                input_typ="text",
                svarstyp="fraction",
                undertext="Svara i bråkform med ett snedstreck (t.ex. 3/8). Bråket behöver inte vara förkortat maximalt.",
            )
        elif typ == 'tarning_mynt':
            tarning_events = [
                ("ett jämnt tal", Fraction(3, 6)),
                ("ett udda tal", Fraction(3, 6)),
                ("mer än 4", Fraction(2, 6)),
                ("mindre än 3", Fraction(2, 6)),
                ("mer än 2", Fraction(4, 6)),
                ("mindre än 5", Fraction(4, 6)),
            ] + [(f"en {i}:a", Fraction(1, 6)) for i in range(1, 7)]
            valt_tarning_event, tarning_prob = random.choice(tarning_events)
            target_mynt = random.choice(['krona', 'klave'])
            return Uppgift(
                info_box_text="Du kastar en vanlig sexsidig tärning och singlar ett mynt.",
                info_box_style="pink",
                fraga=f"Vad är sannolikheten att du får {target_mynt} och {valt_tarning_event} på tärningen?",
                ratt_svar=tarning_prob * Fraction(1, 2),
                input_typ="text",
                svarstyp="fraction",
                undertext="Svara i bråkform med ett snedstreck (t.ex. 3/8). Bråket behöver inte vara förkortat maximalt.",
            )
        elif typ == 'komplement_procent_decimal':
            if random.choice([True, False]):
                p_regn = random.choice([15, 20, 25, 30, 35, 40, 45, 60, 65, 70])
                svar = 100 - p_regn
                return Uppgift(
                    info_box_text=f"Enligt väderprognosen är sannolikheten för regn imorgon {p_regn}\xa0%.",
                    info_box_style="pink",
                    fraga="Vad är sannolikheten att det INTE regnar imorgon? (Svara i procent)",
                    ratt_svar=svar,
                    input_typ="text",
                    svarstyp="procent",
                    suffix="%",
                    losningsforslag=f"Den totala sannolikheten är 100\xa0%. Komplementhändelsen blir 100\xa0% - {p_regn}\xa0% = {svar}\xa0%.",
                )
            else:
                p_sen = random.choice([0.05, 0.12, 0.15, 0.2, 0.25, 0.35, 0.4])
                svar = round(1 - p_sen, 2)
                return Uppgift(
                    info_box_text=f"Sannolikheten att en morgonbuss blir försenad är {fmt(p_sen)}.",
                    info_box_style="pink",
                    fraga="Vad är sannolikheten att bussen kommer i tid? (Svara i decimalform)",
                    ratt_svar=svar,
                    input_typ="text",
                    svarstyp="float",
                    losningsforslag=f"Komplementhändelsen beräknas som 1 - {fmt(p_sen)} = {fmt(svar)}.",
                )
        elif typ == 'oberoende_procent_decimal':
            if random.choice([True, False]):
                p = random.choice([0.5, 0.6, 0.7, 0.8, 0.9])
                svar = round(p * p, 4)
                return Uppgift(
                    info_box_text=f"En basketspelare sätter i genomsnitt sina straffkast med sannolikheten {fmt(p)}. Hen ska nu skjuta två straffkast.",
                    info_box_style="pink",
                    fraga="Vad är sannolikheten att spelaren sätter båda kasten? (Svara i decimalform)",
                    ratt_svar=svar,
                    input_typ="text",
                    svarstyp="float",
                    undertext="Kasten är oberoende av varandra.",
                    losningsforslag=f"Multiplicera sannolikheterna för respektive kast: {fmt(p)} · {fmt(p)} = {fmt(svar)}.",
                )
            else:
                p1, p2 = random.choice([
                    (50, 40), (50, 60), (50, 80), (60, 50),
                    (80, 50), (40, 50), (20, 50), (80, 75), (60, 25)
                ])
                svar = int(round((p1 / 100) * (p2 / 100) * 100))
                return Uppgift(
                    info_box_text=f"För att ta körkort måste du klara både teoriprovet och uppkörningen. Sannolikheten att klara teoriprovet på första försöket är {p1}\xa0% och sannolikheten att klara uppkörningen på första försöket är {p2}\xa0%.",
                    info_box_style="pink",
                    fraga="Vad är sannolikheten att klara båda proven på första försöket? (Svara i procent)",
                    ratt_svar=svar,
                    input_typ="text",
                    svarstyp="procent",
                    suffix="%",
                    undertext="Skriv om procentsatserna till decimalform innan du multiplicerar.",
                    losningsforslag=f"Gör om till decimalform och multiplicera: {fmt(p1/100)} · {fmt(p2/100)} = {fmt(svar/100)}, vilket motsvarar {svar}\xa0%.",
                )
        elif typ == 'empirisk_procent_decimal':
            trasiga, totalt = random.choice([
                (6, 200), (12, 300), (15, 500), (8, 400),
                (18, 300), (14, 200), (24, 400), (35, 500)
            ])
            p_dec = round(trasiga / totalt, 4)
            p_proc = int(round(p_dec * 100))
            if random.choice([True, False]):
                return Uppgift(
                    info_box_text=f"Vid en kvalitetskontroll av {totalt}\xa0glödlampor i en fabrik upptäcks att {trasiga}\xa0stycken är trasiga.",
                    info_box_style="pink",
                    fraga="Uppskatta sannolikheten i PROCENT att en slumpmässigt vald lampa från fabriken är trasig.",
                    ratt_svar=p_proc,
                    input_typ="text",
                    svarstyp="procent",
                    suffix="%",
                    losningsforslag=f"Dela antalet trasiga lampor med totala antalet: {trasiga} / {totalt} = {fmt(p_dec)} = {p_proc}\xa0%.",
                )
            else:
                return Uppgift(
                    info_box_text=f"Vid en kvalitetskontroll av {totalt}\xa0glödlampor i en fabrik upptäcks att {trasiga}\xa0stycken är trasiga.",
                    info_box_style="pink",
                    fraga="Uppskatta sannolikheten i DECIMALFORM att en slumpmässigt vald lampa från fabriken är trasig.",
                    ratt_svar=p_dec,
                    input_typ="text",
                    svarstyp="float",
                    losningsforslag=f"Dela antalet trasiga lampor med totala antalet: {trasiga} / {totalt} = {fmt(p_dec)}.",
                )
        elif typ == 'trad_decimal':
            p_traff = random.choice([0.6, 0.7, 0.8])
            p_miss = round(1 - p_traff, 1)
            t_str, m_str = fmt(p_traff), fmt(p_miss)
            gren_texter = [t_str, m_str, t_str, m_str, t_str, m_str]
            fraga_val = random.choice(['två träffar', 'två missar', 'exakt en träff'])
            if fraga_val == 'två träffar':
                ratt_svar = round(p_traff * p_traff, 4)
                forklaring = f"Följ grenen Träff → Träff: {t_str} · {t_str} = {fmt(ratt_svar)}."
            elif fraga_val == 'två missar':
                ratt_svar = round(p_miss * p_miss, 4)
                forklaring = f"Följ grenen Miss → Miss: {m_str} · {m_str} = {fmt(ratt_svar)}."
            else:
                ratt_svar = round(2 * p_traff * p_miss, 4)
                forklaring = f"Två grenar ger exakt en träff (Träff → Miss och Miss → Träff): {t_str} · {m_str} + {m_str} · {t_str} = {fmt(ratt_svar)}."
            return Uppgift(
                info_box_text=f"Träddiagrammet visar sannolikheterna när en bågskytt skjuter två pilar mot en tavla. Sannolikheten för träff är {t_str} i varje skott.",
                info_box_style="pink",
                plotly_fig=rita_traddiagram(gren_texter, "Träff", "Miss"),
                fraga=f"Vad är sannolikheten att bågskytten får {fraga_val}? (Svara i decimalform)",
                ratt_svar=ratt_svar,
                input_typ="text",
                svarstyp="float",
                losningsforslag=forklaring,
            )

    else:  # Nivå 2
        typ = random.choice([
            'komplement_oberoende',
            'komplement_beroende',
            'flera_vagar',
            'tarning_summa',
            'komplement_flersteg_decimal',
            'trad_betingad_decimal',
            'flera_vagar_procent',
            'baklanges_sannolikhet',
        ])
        if typ == 'komplement_oberoende':
            kast = random.choice([3, 4])
            return Uppgift(
                info_box_text=f"Du kastar en vanlig sexsidig tärning {kast}\xa0gånger i rad.",
                info_box_style="pink",
                fraga="Vad är sannolikheten att du slår minst en sexa?",
                ratt_svar=Fraction(1, 1) - (Fraction(5, 6) ** kast),
                input_typ="text",
                svarstyp="fraction",
                undertext="Svara i bråkform med ett snedstreck (t.ex. 3/8). Bråket behöver inte vara förkortat maximalt.",
                losningsforslag=f"Använd komplementhändelsen (ingen sexa alls): P(minst en sexa) = 1 - (5/6)^{kast}.",
            )
        elif typ == 'komplement_beroende':
            vinst, nit = random.randint(2, 4), random.randint(8, 15)
            tot = vinst + nit
            return Uppgift(
                info_box_text=f"I en skål ligger {tot}\xa0lotter. {vinst} är vinstlotter och {nit} är nitlotter. Du drar två lotter utan att titta.",
                info_box_style="pink",
                fraga="Vad är sannolikheten att du får minst en vinstlott?",
                ratt_svar=Fraction(1, 1) - (Fraction(nit, tot) * Fraction(nit - 1, tot - 1)),
                input_typ="text",
                svarstyp="fraction",
                undertext="Svara i bråkform med ett snedstreck (t.ex. 3/8). Bråket behöver inte vara förkortat maximalt.",
                losningsforslag=f"Beräkna komplementhändelsen (två nitlotter): 1 - ({nit}/{tot}) · ({nit-1}/{tot-1}).",
            )
        elif typ == 'flera_vagar':
            A, B = random.randint(3, 6), random.randint(3, 6)
            return Uppgift(
                info_box_text=f"I en ask finns {A} röda och {B} blå bollar. Du drar två bollar slumpmässigt utan återläggning.",
                info_box_style="pink",
                fraga="Vad är sannolikheten att du får exakt en av varje färg?",
                ratt_svar=Fraction(2 * A * B, (A + B) * (A + B - 1)),
                input_typ="text",
                svarstyp="fraction",
                undertext="Svara i bråkform med ett snedstreck (t.ex. 3/8). Bråket behöver inte vara förkortat maximalt.",
                losningsforslag="Du kan antingen dra röd sedan blå, eller blå sedan röd. Båda vägarna har samma sannolikhet, så addera dem (multiplicera med 2).",
            )
        elif typ == 'tarning_summa':
            summan = random.randint(4, 10)
            gynsamma = sum(1 for i in range(1, 7) for j in range(1, 7) if i + j == summan)
            return Uppgift(
                info_box_text="Du kastar två vanliga sexsidiga tärningar.",
                info_box_style="pink",
                fraga=f"Vad är sannolikheten att tärningarnas summa blir exakt {summan}?",
                ratt_svar=Fraction(gynsamma, 36),
                input_typ="text",
                svarstyp="fraction",
                undertext="Svara i bråkform med ett snedstreck (t.ex. 3/8). Bråket behöver inte vara förkortat maximalt.",
                losningsforslag=f"Det finns 6 · 6 = 36 möjliga utfall totalt och {gynsamma} kombinationer som ger summan {summan}.",
            )
        elif typ == 'komplement_flersteg_decimal':
            p_larm, antal = random.choice([(0.9, 2), (0.8, 2), (0.7, 2), (0.9, 3), (0.8, 3)])
            p_tyst = round(1 - p_larm, 1)
            svar = round(1 - (p_tyst ** antal), 4)
            return Uppgift(
                info_box_text=f"Sannolikheten att en viss brandvarnare larmar vid rökutveckling är {fmt(p_larm)}. För ökad säkerhet monteras {antal}\xa0likadana, av varandra oberoende brandvarnare i en lokal.",
                info_box_style="pink",
                fraga="Vad är sannolikheten att MINST EN av brandvarnarna larmar vid rökutveckling? (Svara i decimalform)",
                ratt_svar=svar,
                input_typ="text",
                svarstyp="float",
                undertext="Tips: Räkna först ut sannolikheten att ingen av dem larmar.",
                losningsforslag=f"Sannolikheten att en brandvarnare inte larmar är {fmt(p_tyst)}. Sannolikheten att ingen av de {antal} larmar är {fmt(p_tyst)}^{antal}. Komplementhändelsen blir 1 - {fmt(p_tyst)}^{antal} = {fmt(svar)}.",
            )
        elif typ == 'trad_betingad_decimal':
            p1, p2_t, p2_m = random.choice([
                (0.7, 0.8, 0.5),
                (0.6, 0.8, 0.4),
                (0.8, 0.9, 0.5),
                (0.5, 0.7, 0.3),
            ])
            q1 = round(1 - p1, 1)
            q2_t = round(1 - p2_t, 1)
            q2_m = round(1 - p2_m, 1)
            gren_texter = [fmt(p1), fmt(q1), fmt(p2_t), fmt(q2_t), fmt(p2_m), fmt(q2_m)]
            fraga_val = random.choice(['exakt en träff', 'minst en träff', 'två träffar'])
            if fraga_val == 'exakt en träff':
                ratt_svar = round(p1 * q2_t + q1 * p2_m, 4)
                forklaring = f"Addera grenarna Träff → Miss och Miss → Träff: {fmt(p1)} · {fmt(q2_t)} + {fmt(q1)} · {fmt(p2_m)} = {fmt(ratt_svar)}."
            elif fraga_val == 'minst en träff':
                ratt_svar = round(1 - q1 * q2_m, 4)
                forklaring = f"Använd komplementhändelsen (två missar): 1 - {fmt(q1)} · {fmt(q2_m)} = {fmt(ratt_svar)}."
            else:
                ratt_svar = round(p1 * p2_t, 4)
                forklaring = f"Följ grenen Träff → Träff: {fmt(p1)} · {fmt(p2_t)} = {fmt(ratt_svar)}."
            return Uppgift(
                info_box_text="Träddiagrammet visar sannolikheterna när en skytt skjuter två skott. Resultatet på det första skottet påverkar självförtroendet inför det andra.",
                info_box_style="pink",
                plotly_fig=rita_traddiagram(gren_texter, "Träff", "Miss"),
                fraga=f"Vad är sannolikheten att skytten får {fraga_val}? (Svara i decimalform)",
                ratt_svar=ratt_svar,
                input_typ="text",
                svarstyp="float",
                losningsforslag=forklaring,
            )
        elif typ == 'flera_vagar_procent':
            pA, pB = random.choice([(20, 30), (30, 40), (20, 50), (40, 50), (10, 40), (25, 40), (20, 60)])
            svar = int(round((pA / 100) * (1 - pB / 100) * 100 + (1 - pA / 100) * (pB / 100) * 100))
            return Uppgift(
                info_box_text=f"På ett nöjesfält spelar du två olika spel, Spel A och Spel B. I Spel A är vinstchansen {pA}\xa0% och i Spel B är vinstchansen {pB}\xa0%.",
                info_box_style="pink",
                fraga="Vad är sannolikheten att du vinner på EXAKT ETT av spelen? (Svara i procent)",
                ratt_svar=svar,
                input_typ="text",
                svarstyp="procent",
                suffix="%",
                undertext="Tänk på att det finns två sätt: vinst i A och förlust i B, eller förlust i A och vinst i B.",
                losningsforslag=f"P(vinst A och förlust B) = {fmt(pA/100)} · {fmt(1 - pB/100)} = {fmt((pA/100)*(1 - pB/100))}. P(förlust A och vinst B) = {fmt(1 - pA/100)} · {fmt(pB/100)} = {fmt((1 - pA/100)*(pB/100))}. Summan är {fmt(svar/100)} = {svar}\xa0%.",
            )
        elif typ == 'baklanges_sannolikhet':
            p_en, p_tva = random.choice([(0.4, 0.16), (0.5, 0.25), (0.6, 0.36), (0.7, 0.49), (0.8, 0.64), (0.9, 0.81)])
            if random.choice([True, False]):
                return Uppgift(
                    info_box_text=f"Sannolikheten att vinna två omgångar i rad på ett lyckohjul är {fmt(p_tva)}. Vinstchansen är lika stor i båda omgångarna och snurren är oberoende av varandra.",
                    info_box_style="pink",
                    fraga="Hur stor är sannolikheten att vinna på ETT enskilt snurr? (Svara i decimalform)",
                    ratt_svar=p_en,
                    input_typ="text",
                    svarstyp="float",
                    losningsforslag=f"Om sannolikheten i ett försök är x gäller x · x = x² = {fmt(p_tva)}, vilket ger x = √{fmt(p_tva)} = {fmt(p_en)}.",
                )
            else:
                svar_proc = int(round(p_en * 100))
                return Uppgift(
                    info_box_text=f"Sannolikheten att vinna två omgångar i rad på ett lyckohjul är {int(round(p_tva * 100))}\xa0%. Vinstchansen är lika stor i båda omgångarna.",
                    info_box_style="pink",
                    fraga="Hur stor är sannolikheten att vinna på ETT enskilt snurr? (Svara i procent)",
                    ratt_svar=svar_proc,
                    input_typ="text",
                    svarstyp="procent",
                    suffix="%",
                    losningsforslag=f"Skriv {int(round(p_tva * 100))}\xa0% i decimalform ({fmt(p_tva)}). Dra roten ur: √{fmt(p_tva)} = {fmt(p_en)} = {svar_proc}\xa0%.",
                )


# Alias så att både ursprungliga namn och kortare importnamn i __init__.py fungerar
skapa_slump = skapa_slump_uppgift
