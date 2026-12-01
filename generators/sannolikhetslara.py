import random
from fractions import Fraction
from models import Uppgift
from graphics import rita_traddiagram


def skapa_slump_uppgift(niva):
    if niva == 1:
        typ = random.choice([
            'flerval_uppstallning',
            'berakna_enkla',
            'enkel_dragning',
            'tarning_mynt',
            'trad_berakna',
            'trad_saknas',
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
    else:  # Nivå 2
        typ = random.choice(['komplement_oberoende', 'komplement_beroende', 'flera_vagar', 'tarning_summa'])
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


# Alias så att både ursprungliga namn och kortare importnamn i __init__.py fungerar
skapa_slump = skapa_slump_uppgift
