import random
from fractions import Fraction
from models import Uppgift
from graphics import rita_traddiagram


def _fmt(val):
    """Formaterar decimaltal med svenskt kommatecken utan onödiga nollor."""
    return f"{round(val, 4):g}".replace(".", ",")


def _fmt_brak(num, den):
    """Visar bråk och dess förkortade form om de skiljer sig åt."""
    f = Fraction(num, den)
    if f.denominator == 1:
        return f"{num}/{den} = {f.numerator}"
    if f.numerator != num or f.denominator != den:
        return f"{num}/{den} = {f.numerator}/{f.denominator}"
    return f"{num}/{den}"


def skapa_slump_uppgift(niva=1):
    # =========================================================
    # NIVÅ 1: Grundläggande sannolikhet & givna träddiagram
    # =========================================================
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
            den = tot * (tot - 1)
            gren_texter = [
                f"{A}/{tot}",
                f"{B}/{tot}",
                f"{A - 1}/{tot - 1}",
                f"{B}/{tot - 1}",
                f"{A}/{tot - 1}",
                f"{B - 1}/{tot - 1}",
            ]
            fraga_val = random.choice(['två röda', 'två blå', 'exakt en av varje färg'])
            if fraga_val == 'två röda':
                num = A * (A - 1)
                ratt_svar = Fraction(num, den)
                forklaring = (
                    f"Följ grenen Röd → Röd och multiplicera sannolikheterna: "
                    f"({A}/{tot}) · ({A - 1}/{tot - 1}) = {_fmt_brak(num, den)}."
                )
            elif fraga_val == 'två blå':
                num = B * (B - 1)
                ratt_svar = Fraction(num, den)
                forklaring = (
                    f"Följ grenen Blå → Blå och multiplicera sannolikheterna: "
                    f"({B}/{tot}) · ({B - 1}/{tot - 1}) = {_fmt_brak(num, den)}."
                )
            else:
                num_en = A * B
                num_tot = 2 * num_en
                ratt_svar = Fraction(num_tot, den)
                forklaring = (
                    f"Två grenar ger en av varje färg (Röd → Blå samt Blå → Röd): "
                    f"({A}/{tot}) · ({B}/{tot - 1}) + ({B}/{tot}) · ({A}/{tot - 1}) "
                    f"= {num_en}/{den} + {num_en}/{den} = {_fmt_brak(num_tot, den)}."
                )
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
            gren_data = [
                (A, tot),
                (B, tot),
                (A - 1, tot - 1),
                (B, tot - 1),
                (A, tot - 1),
                (B - 1, tot - 1),
            ]
            gren_texter = [f"{num}/{den}" for num, den in gren_data]
            saknad_idx = random.randint(2, 5)
            num, den = gren_data[saknad_idx]
            ratt_svar = Fraction(num, den)
            gren_texter[saknad_idx] = "x"

            forklaringar = {
                2: f"Efter att den första kulan dragits som röd finns {tot - 1} kulor kvar, varav {A - 1} är röda. Sannolikheten x blir därför {_fmt_brak(num, den)}.",
                3: f"Efter att den första kulan dragits som röd finns {tot - 1} kulor kvar, och alla {B} blå kulor ligger kvar. Sannolikheten x blir därför {_fmt_brak(num, den)}.",
                4: f"Efter att den första kulan dragits som blå finns {tot - 1} kulor kvar, och alla {A} röda kulor ligger kvar. Sannolikheten x blir därför {_fmt_brak(num, den)}.",
                5: f"Efter att den första kulan dragits som blå finns {tot - 1} kulor kvar, varav {B - 1} är blå. Sannolikheten x blir därför {_fmt_brak(num, den)}.",
            }
            return Uppgift(
                info_box_text=f"I en påse finns {A} röda och {B} blå kulor. Du drar två kulor utan återläggning.",
                info_box_style="pink",
                plotly_fig=rita_traddiagram(gren_texter, "Röd", "Blå"),
                fraga="Ett värde i träddiagrammet har bytts ut mot 'x'. Vilket bråktal ska stå istället för x i diagrammet?",
                ratt_svar=ratt_svar,
                input_typ="text",
                svarstyp="fraction",
                undertext="Svara i bråkform med ett snedstreck (t.ex. 3/8). Bråket behöver inte vara förkortat maximalt.",
                losningsforslag=forklaringar[saknad_idx],
            )

        elif typ == 'flerval_uppstallning':
            A, B = random.randint(3, 7), random.randint(3, 7)
            tot = A + B
            ratt = f"\\dfrac{{{A}}}{{{tot}}} \\cdot \\dfrac{{{A - 1}}}{{{tot - 1}}}"
            alt = [
                ratt,
                f"\\dfrac{{{A}}}{{{tot}}} \\cdot \\dfrac{{{A}}}{{{tot}}}",
                f"\\dfrac{{{A}}}{{{tot}}} + \\dfrac{{{A - 1}}}{{{tot - 1}}}",
                f"\\dfrac{{{A}}}{{{tot}}} \\cdot \\dfrac{{{A - 1}}}{{{tot}}}",
            ]
            random.shuffle(alt)
            return Uppgift(
                info_box_text=(
                    f"I en påse finns {A} röda och {B} gröna godisbitar. "
                    "Du drar två godisbitar slumpmässigt utan att titta och utan att lägga tillbaka den första."
                ),
                info_box_style="pink",
                fraga="Vilken beräkning ger sannolikheten att du får två röda godisbitar?",
                ratt_svar=f"${ratt}$",
                alternativ=[f"${a}$" for a in alt],
                input_typ="radio",
                svarstyp="string",
                undertext="Välj det alternativ som visar rätt uträkning.",
                losningsforslag=(
                    f"Sannolikheten för röd i första dragningen är {A}/{tot}. "
                    f"Utan återläggning återstår {A - 1} röda av totalt {tot - 1} godisbitar i andra dragningen. "
                    f"Multiplicera sannolikheterna: ({A}/{tot}) · ({A - 1}/{tot - 1})."
                ),
            )

        elif typ == 'berakna_enkla':
            tot = random.randint(5, 12)
            vinst = random.randint(1, 3)
            nit = tot - vinst
            vinst_text = f"Endast 1 av fälten ger vinst" if vinst == 1 else f"{vinst} av fälten ger vinst"
            num, den = vinst * vinst, tot * tot
            return Uppgift(
                info_box_text=(
                    f"Ett lyckohjul har {tot}\xa0lika stora fält. {vinst_text} och {nit} ger nit. "
                    "Du snurrar hjulet två gånger."
                ),
                info_box_style="pink",
                fraga="Vad är sannolikheten att du vinner på båda snurren?",
                ratt_svar=Fraction(num, den),
                input_typ="text",
                svarstyp="fraction",
                undertext="Svara i bråkform med ett snedstreck (t.ex. 3/8). Bråket behöver inte vara förkortat maximalt.",
                losningsforslag=(
                    f"Sannolikheten att vinna på ett snurr är {vinst}/{tot}. "
                    f"Eftersom snurren är oberoende multiplicerar vi: ({vinst}/{tot}) · ({vinst}/{tot}) = {_fmt_brak(num, den)}."
                ),
            )

        elif typ == 'enkel_dragning':
            farg1_plur, farg1_sing = random.choice([('röda', 'röd'), ('gröna', 'grön'), ('blå', 'blå')])
            farg2_plur, farg2_sing = random.choice([('gula', 'gul'), ('svarta', 'svart'), ('vita', 'vit')])
            A, B = random.randint(3, 8), random.randint(3, 8)
            tot = A + B
            return Uppgift(
                info_box_text=f"I en påse finns {A} {farg1_plur} och {B} {farg2_plur} kulor. Du drar en kula utan att titta.",
                info_box_style="pink",
                fraga=f"Vad är sannolikheten att du drar en {farg1_sing} kula?",
                ratt_svar=Fraction(A, tot),
                input_typ="text",
                svarstyp="fraction",
                undertext="Svara i bråkform med ett snedstreck (t.ex. 3/8). Bråket behöver inte vara förkortat maximalt.",
                losningsforslag=f"Det finns totalt {A} + {B} = {tot} kulor, varav {A} är {farg1_plur}. Sannolikheten blir {_fmt_brak(A, tot)}.",
            )

        elif typ == 'tarning_mynt':
            tarning_events = [
                ("ett jämnt tal", 3),
                ("ett udda tal", 3),
                ("mer än 4", 2),
                ("mindre än 3", 2),
                ("mer än 2", 4),
                ("mindre än 5", 4),
            ] + [(f"en {i}:a", 1) for i in range(1, 7)]
            valt_tarning_event, gynnsamma = random.choice(tarning_events)
            target_mynt = random.choice(['krona', 'klave'])
            return Uppgift(
                info_box_text="Du kastar en vanlig sexsidig tärning och singlar ett mynt.",
                info_box_style="pink",
                fraga=f"Vad är sannolikheten att du får {target_mynt} och {valt_tarning_event} på tärningen?",
                ratt_svar=Fraction(gynnsamma, 12),
                input_typ="text",
                svarstyp="fraction",
                undertext="Svara i bråkform med ett snedstreck (t.ex. 3/8). Bråket behöver inte vara förkortat maximalt.",
                losningsforslag=(
                    f"Sannolikheten för {target_mynt} är 1/2 och för {valt_tarning_event} på tärningen är {gynnsamma}/6. "
                    f"Eftersom händelserna är oberoende multiplicerar vi: (1/2) · ({gynnsamma}/6) = {_fmt_brak(gynnsamma, 12)}."
                ),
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
                    losningsforslag=f"Den totala sannolikheten är 100\xa0%. Komplementhändelsen blir 100\xa0% − {p_regn}\xa0% = {svar}\xa0%.",
                )
            else:
                p_sen = random.choice([0.05, 0.12, 0.15, 0.2, 0.25, 0.35, 0.4])
                svar = round(1 - p_sen, 2)
                return Uppgift(
                    info_box_text=f"Sannolikheten att en morgonbuss blir försenad är {_fmt(p_sen)}.",
                    info_box_style="pink",
                    fraga="Vad är sannolikheten att bussen kommer i tid? (Svara i decimalform)",
                    ratt_svar=svar,
                    input_typ="text",
                    svarstyp="float",
                    losningsforslag=f"Komplementhändelsen beräknas som 1 − {_fmt(p_sen)} = {_fmt(svar)}.",
                )

        elif typ == 'oberoende_procent_decimal':
            if random.choice([True, False]):
                p = random.choice([0.5, 0.6, 0.7, 0.8, 0.9])
                svar = round(p * p, 4)
                return Uppgift(
                    info_box_text=f"En basketspelare sätter i genomsnitt sina straffkast med sannolikheten {_fmt(p)}. Hen ska nu skjuta två oberoende straffkast.",
                    info_box_style="pink",
                    fraga="Vad är sannolikheten att spelaren sätter båda kasten? (Svara i decimalform)",
                    ratt_svar=svar,
                    input_typ="text",
                    svarstyp="float",
                    losningsforslag=f"Multiplicera sannolikheterna för respektive kast: {_fmt(p)} · {_fmt(p)} = {_fmt(svar)}.",
                )
            else:
                p1, p2 = random.choice([
                    (50, 40), (50, 60), (50, 80), (60, 50),
                    (80, 50), (40, 50), (20, 50), (80, 75), (60, 25),
                ])
                svar = int(round((p1 / 100) * (p2 / 100) * 100))
                return Uppgift(
                    info_box_text=(
                        f"För att ta körkort måste du klara både teoriprovet och uppkörningen. "
                        f"Sannolikheten att klara teoriprovet på första försöket är {p1}\xa0% och sannolikheten att klara uppkörningen på första försöket är {p2}\xa0%. "
                        "Anta att resultaten på de två proven är oberoende av varandra."
                    ),
                    info_box_style="pink",
                    fraga="Vad är sannolikheten att klara båda proven på första försöket? (Svara i procent)",
                    ratt_svar=svar,
                    input_typ="text",
                    svarstyp="procent",
                    suffix="%",
                    undertext="Skriv om procentsatserna till decimalform innan du multiplicerar.",
                    losningsforslag=f"Gör om till decimalform och multiplicera: {_fmt(p1 / 100)} · {_fmt(p2 / 100)} = {_fmt(svar / 100)}, vilket motsvarar {svar}\xa0%.",
                )

        elif typ == 'empirisk_procent_decimal':
            trasiga, totalt = random.choice([
                (6, 200), (12, 300), (15, 500), (8, 400),
                (18, 300), (14, 200), (24, 400), (35, 500),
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
                    losningsforslag=f"Dela antalet trasiga lampor med totala antalet: {trasiga} / {totalt} = {_fmt(p_dec)} = {p_proc}\xa0%.",
                )
            else:
                return Uppgift(
                    info_box_text=f"Vid en kvalitetskontroll av {totalt}\xa0glödlampor i en fabrik upptäcks att {trasiga}\xa0stycken är trasiga.",
                    info_box_style="pink",
                    fraga="Uppskatta sannolikheten i DECIMALFORM att en slumpmässigt vald lampa från fabriken är trasig.",
                    ratt_svar=p_dec,
                    input_typ="text",
                    svarstyp="float",
                    losningsforslag=f"Dela antalet trasiga lampor med totala antalet: {trasiga} / {totalt} = {_fmt(p_dec)}.",
                )

        else:  # trad_decimal
            p_traff = random.choice([0.6, 0.7, 0.8])
            p_miss = round(1 - p_traff, 1)
            t_str, m_str = _fmt(p_traff), _fmt(p_miss)
            gren_texter = [t_str, m_str, t_str, m_str, t_str, m_str]
            fraga_val = random.choice(['två träffar', 'två missar', 'exakt en träff'])
            if fraga_val == 'två träffar':
                ratt_svar = round(p_traff * p_traff, 4)
                forklaring = f"Följ grenen Träff → Träff: {t_str} · {t_str} = {_fmt(ratt_svar)}."
            elif fraga_val == 'två missar':
                ratt_svar = round(p_miss * p_miss, 4)
                forklaring = f"Följ grenen Miss → Miss: {m_str} · {m_str} = {_fmt(ratt_svar)}."
            else:
                ratt_svar = round(2 * p_traff * p_miss, 4)
                forklaring = f"Två grenar ger exakt en träff (Träff → Miss och Miss → Träff): {t_str} · {m_str} + {m_str} · {t_str} = {_fmt(ratt_svar)}."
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

    # =========================================================
    # NIVÅ 2: Flersteg, komplement, betingad & baklänges
    # =========================================================
    else:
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
            kast = random.choice([2, 3])
            komp_num, den = 5 ** kast, 6 ** kast
            svar_num = den - komp_num
            return Uppgift(
                info_box_text=f"Du kastar en vanlig sexsidig tärning {kast}\xa0gånger i rad.",
                info_box_style="pink",
                fraga="Vad är sannolikheten att du slår minst en sexa?",
                ratt_svar=Fraction(svar_num, den),
                input_typ="text",
                svarstyp="fraction",
                undertext="Svara i bråkform med ett snedstreck (t.ex. 3/8). Bråket behöver inte vara förkortat maximalt.",
                losningsforslag=(
                    f"Använd komplementhändelsen (ingen sexa alls): P(ingen sexa) = (5/6)^{kast} = {komp_num}/{den}. "
                    f"Sannolikheten för minst en sexa blir då 1 − {komp_num}/{den} = {_fmt_brak(svar_num, den)}."
                ),
            )

        elif typ == 'komplement_beroende':
            vinst, nit = random.randint(2, 4), random.randint(8, 15)
            tot = vinst + nit
            komp_num = nit * (nit - 1)
            komp_den = tot * (tot - 1)
            svar_num = komp_den - komp_num
            return Uppgift(
                info_box_text=f"I en skål ligger {tot}\xa0lotter. {vinst} är vinstlotter och {nit} är nitlotter. Du drar två lotter utan att titta.",
                info_box_style="pink",
                fraga="Vad är sannolikheten att du får minst en vinstlott?",
                ratt_svar=Fraction(svar_num, komp_den),
                input_typ="text",
                svarstyp="fraction",
                undertext="Svara i bråkform med ett snedstreck (t.ex. 3/8). Bråket behöver inte vara förkortat maximalt.",
                losningsforslag=(
                    f"Beräkna komplementhändelsen (två nitlotter): ({nit}/{tot}) · ({nit - 1}/{tot - 1}) = {komp_num}/{komp_den}. "
                    f"Sannolikheten för minst en vinstlott blir då 1 − {komp_num}/{komp_den} = {_fmt_brak(svar_num, komp_den)}."
                ),
            )

        elif typ == 'flera_vagar':
            A, B = random.randint(3, 6), random.randint(3, 6)
            tot = A + B
            den = tot * (tot - 1)
            num_en = A * B
            num_tot = 2 * num_en
            return Uppgift(
                info_box_text=f"I en ask finns {A} röda och {B} blå bollar. Du drar två bollar slumpmässigt utan återläggning.",
                info_box_style="pink",
                fraga="Vad är sannolikheten att du får exakt en av varje färg?",
                ratt_svar=Fraction(num_tot, den),
                input_typ="text",
                svarstyp="fraction",
                undertext="Svara i bråkform med ett snedstreck (t.ex. 3/8). Bråket behöver inte vara förkortat maximalt.",
                losningsforslag=(
                    f"Du kan antingen dra röd sedan blå, eller blå sedan röd: "
                    f"({A}/{tot}) · ({B}/{tot - 1}) + ({B}/{tot}) · ({A}/{tot - 1}) "
                    f"= {num_en}/{den} + {num_en}/{den} = {_fmt_brak(num_tot, den)}."
                ),
            )

        elif typ == 'tarning_summa':
            summan = random.randint(4, 10)
            par = [(i, j) for i in range(1, 7) for j in range(1, 7) if i + j == summan]
            gynnsamma = len(par)
            par_str = ", ".join(f"({i}+{j})" for i, j in par)
            return Uppgift(
                info_box_text="Du kastar två vanliga sexsidiga tärningar.",
                info_box_style="pink",
                fraga=f"Vad är sannolikheten att tärningarnas summa blir exakt {summan}?",
                ratt_svar=Fraction(gynnsamma, 36),
                input_typ="text",
                svarstyp="fraction",
                undertext="Svara i bråkform med ett snedstreck (t.ex. 3/8). Bråket behöver inte vara förkortat maximalt.",
                losningsforslag=(
                    f"Det finns 6 · 6 = 36 möjliga utfall totalt. De {gynnsamma} kombinationerna som ger summan {summan} är {par_str}. "
                    f"Sannolikheten blir {_fmt_brak(gynnsamma, 36)}."
                ),
            )

        elif typ == 'komplement_flersteg_decimal':
            p_larm, antal = random.choice([(0.9, 2), (0.8, 2), (0.7, 2), (0.9, 3), (0.8, 3)])
            p_tyst = round(1 - p_larm, 1)
            p_alla_tysta = round(p_tyst ** antal, 4)
            svar = round(1 - p_alla_tysta, 4)
            return Uppgift(
                info_box_text=(
                    f"Sannolikheten att en viss brandvarnare larmar vid rökutveckling är {_fmt(p_larm)}. "
                    f"För ökad säkerhet monteras {antal}\xa0likadana, av varandra oberoende brandvarnare i en lokal."
                ),
                info_box_style="pink",
                fraga="Vad är sannolikheten att MINST EN av brandvarnarna larmar vid rökutveckling? (Svara i decimalform)",
                ratt_svar=svar,
                input_typ="text",
                svarstyp="float",
                losningsforslag=(
                    f"Sannolikheten att en brandvarnare inte larmar är {_fmt(p_tyst)}. "
                    f"Sannolikheten att ingen av de {antal} larmar är {_fmt(p_tyst)}^{antal} = {_fmt(p_alla_tysta)}. "
                    f"Komplementhändelsen blir 1 − {_fmt(p_alla_tysta)} = {_fmt(svar)}."
                ),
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
            gren_texter = [_fmt(p1), _fmt(q1), _fmt(p2_t), _fmt(q2_t), _fmt(p2_m), _fmt(q2_m)]
            fraga_val = random.choice(['exakt en träff', 'minst en träff', 'högst en träff'])
            if fraga_val == 'exakt en träff':
                ratt_svar = round(p1 * q2_t + q1 * p2_m, 4)
                forklaring = (
                    f"Addera grenarna Träff → Miss och Miss → Träff: "
                    f"{_fmt(p1)} · {_fmt(q2_t)} + {_fmt(q1)} · {_fmt(p2_m)} = {_fmt(ratt_svar)}."
                )
            elif fraga_val == 'minst en träff':
                p_tva_miss = round(q1 * q2_m, 4)
                ratt_svar = round(1 - p_tva_miss, 4)
                forklaring = (
                    f"Använd komplementhändelsen (två missar): "
                    f"1 − {_fmt(q1)} · {_fmt(q2_m)} = 1 − {_fmt(p_tva_miss)} = {_fmt(ratt_svar)}."
                )
            else:  # högst en träff
                p_tva_traff = round(p1 * p2_t, 4)
                ratt_svar = round(1 - p_tva_traff, 4)
                forklaring = (
                    f"Använd komplementhändelsen (två träffar): "
                    f"1 − {_fmt(p1)} · {_fmt(p2_t)} = 1 − {_fmt(p_tva_traff)} = {_fmt(ratt_svar)}."
                )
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
            p_a_vinst = (pA / 100) * (1 - pB / 100)
            p_b_vinst = (1 - pA / 100) * (pB / 100)
            svar = int(round((p_a_vinst + p_b_vinst) * 100))
            return Uppgift(
                info_box_text=(
                    f"På ett nöjesfält spelar du två olika, oberoende spel: Spel A och Spel B. "
                    f"I Spel A är vinstchansen {pA}\xa0% och i Spel B är vinstchansen {pB}\xa0%."
                ),
                info_box_style="pink",
                fraga="Vad är sannolikheten att du vinner på EXAKT ETT av spelen? (Svara i procent)",
                ratt_svar=svar,
                input_typ="text",
                svarstyp="procent",
                suffix="%",
                losningsforslag=(
                    f"P(vinst A och förlust B) = {_fmt(pA / 100)} · {_fmt(1 - pB / 100)} = {_fmt(p_a_vinst)}. "
                    f"P(förlust A och vinst B) = {_fmt(1 - pA / 100)} · {_fmt(pB / 100)} = {_fmt(p_b_vinst)}. "
                    f"Summan är {_fmt(svar / 100)} = {svar}\xa0%."
                ),
            )

        else:  # baklanges_sannolikhet
            p_en, p_tva = random.choice([(0.4, 0.16), (0.5, 0.25), (0.6, 0.36), (0.7, 0.49), (0.8, 0.64), (0.9, 0.81)])
            if random.choice([True, False]):
                return Uppgift(
                    info_box_text=(
                        f"Sannolikheten att vinna två omgångar i rad på ett lyckohjul är {_fmt(p_tva)}. "
                        "Vinstchansen är lika stor i båda omgångarna och snurren är oberoende av varandra."
                    ),
                    info_box_style="pink",
                    fraga="Hur stor är sannolikheten att vinna på ETT enskilt snurr? (Svara i decimalform)",
                    ratt_svar=p_en,
                    input_typ="text",
                    svarstyp="float",
                    losningsforslag=f"Om sannolikheten i ett försök är x gäller x · x = x² = {_fmt(p_tva)}, vilket ger x = √{_fmt(p_tva)} = {_fmt(p_en)}.",
                )
            else:
                svar_proc = int(round(p_en * 100))
                tva_proc = int(round(p_tva * 100))
                return Uppgift(
                    info_box_text=(
                        f"Sannolikheten att vinna två omgångar i rad på ett lyckohjul är {tva_proc}\xa0%. "
                        "Vinstchansen är lika stor i båda omgångarna och snurren är oberoende av varandra."
                    ),
                    info_box_style="pink",
                    fraga="Hur stor är sannolikheten att vinna på ETT enskilt snurr? (Svara i procent)",
                    ratt_svar=svar_proc,
                    input_typ="text",
                    svarstyp="procent",
                    suffix="%",
                    losningsforslag=f"Skriv {tva_proc}\xa0% i decimalform ({_fmt(p_tva)}). Dra roten ur: √{_fmt(p_tva)} = {_fmt(p_en)} = {svar_proc}\xa0%.",
                )


# Alias så att både ursprungliga namn och kortare importnamn i __init__.py fungerar
skapa_slump = skapa_slump_uppgift
