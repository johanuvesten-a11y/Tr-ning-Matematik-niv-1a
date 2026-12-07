import math
import random
from models import Uppgift
from utils import formatera_polynom, formatera_kr


def _tecken(n):
    return f"+ {n}" if n > 0 else f"- {-n}"


def _tecken_valfri(n):
    return f" + {n}" if n > 0 else (f" - {-n}" if n < 0 else "")


def _x_term(k):
    if k == 1:
        return "x"
    if k == -1:
        return "-x"
    return f"{k}x"


def _x_term_med_tecken(k):
    if k == 1:
        return "+ x"
    if k == -1:
        return "- x"
    return f"+ {k}x" if k > 0 else f"- {-k}x"


def skapa_ekv_uppgift(niva):
    def formatera_sida(k, m):
        return formatera_polynom([(k, 'x'), (m, '')])

    if niva == 1:
        typ = random.choice(['tvosteg', 'division', 'bada_sidor', 'enkel_parentes'])
    elif niva == 2:
        typ = random.choice(['nuvarande', 'parenteser_bada', 'gemensam_namnare', 'x_i_namnare', 'gomda_forstagrads'])
    else:
        raise ValueError(f"Ogiltig nivå: {niva}. Förväntade 1 eller 2.")

    while True:
        x = random.randint(-10, 10)
        ekv = ""
        forklaring = ""

        if typ == 'tvosteg':
            a = random.choice([-5, -4, -3, -2, -1, 2, 3, 4, 5])
            b = random.choice([v for v in range(-15, 16) if v != 0])
            hl = a * x + b
            ekv = f"{formatera_sida(a, b)} = {hl}"
            if a == -1:
                forklaring = (
                    f"Flytta konstanttermen till högerledet så får du -x = {-x}. "
                    f"Byt sedan tecken på båda sidor, vilket ger x = {x}."
                )
            else:
                forklaring = (
                    f"Flytta konstanttermen till högerledet så får du {a}x = {a * x}. "
                    f"Dividera sedan båda sidor med {a}, vilket ger x = {x}."
                )

        elif typ == 'division':
            a = random.choice([2, 3, 4, 5])
            x = random.randint(-6, 6) * a
            b = random.choice([v for v in range(-10, 11) if v != 0])
            kvot = x // a
            ekv = f"\\frac{{x}}{{{a}}}{_tecken_valfri(b)} = {kvot + b}"
            forklaring = (
                f"Börja med att få x/{a} ensamt i vänsterledet: x/{a} = {kvot}. "
                f"Multiplicera sedan båda sidor med {a}, vilket ger x = {x}."
            )

        elif typ == 'bada_sidor':
            a, c_coeff = random.sample([-5, -4, -3, -2, 2, 3, 4, 5], 2)
            b = random.randint(-20, 20)
            d = a * x + b - c_coeff * x
            ekv = f"{formatera_sida(a, b)} = {formatera_sida(c_coeff, d)}"
            diff = a - c_coeff
            if diff == 1:
                forklaring = (
                    f"Samla x-termerna på ena sidan och konstanttermerna på den andra "
                    f"så får du direkt x = {x}."
                )
            elif diff == -1:
                forklaring = (
                    f"Samla x-termerna på ena sidan och konstanttermerna på den andra: "
                    f"-x = {-x}. Byt tecken på båda sidor så får du x = {x}."
                )
            else:
                forklaring = (
                    f"Samla x-termerna på ena sidan och konstanttermerna på den andra: "
                    f"{diff}x = {diff * x}. Dividera med {diff} så får du x = {x}."
                )

        elif typ == 'enkel_parentes':
            a = random.choice([-5, -4, -3, -2, 2, 3, 4, 5])
            b = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
            ekv = f"{a}(x {_tecken(b)}) = {a * (x + b)}"
            forklaring = (
                f"Dividera båda sidor med {a} (eller multiplicera in {a} i parentesen först). "
                f"Då får du x {_tecken(b)} = {x + b}, vilket ger x = {x}."
            )

        elif typ == 'nuvarande':
            A = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
            C = random.choice([2, 3, 4, 5])
            val_VL = random.randint(-10, 10)
            B = C * val_VL - A * x
            if abs(A) % C == 0 and abs(B) % C == 0:
                continue
            E = random.choice([1, 2, 3, 4, 5])
            F = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
            op = random.choice(['+', '-'])
            D = val_VL - E * (x + F) if op == '+' else val_VL + E * (x + F)
            if D == 0:
                continue
            A_str = _x_term(A)
            E_str = "" if E == 1 else str(E)
            ekv = f"\\frac{{{A_str}{_tecken_valfri(B)}}}{{{C}}} = {D} {op} {E_str}(x {_tecken(F)})"
            forklaring = (
                f"Multiplicera först in i parentesen i högerledet och förenkla. "
                f"Multiplicera sedan hela ekvationen med {C} för att bli av med nämnaren, "
                f"samla x-termerna och lös ut x = {x}."
            )

        elif typ == 'parenteser_bada':
            A, D = random.sample([2, 3, 4, 5], 2)
            B = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
            E = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
            C = D * x + D * E - A * x - A * B
            ekv = f"{A}(x {_tecken(B)}){_tecken_valfri(C)} = {D}(x {_tecken(E)})"
            forklaring = (
                f"Multiplicera in i båda parenteserna, förenkla vänsterledet och samla sedan "
                f"x-termerna på ena sidan. Det ger x = {x}."
            )

        elif typ == 'gemensam_namnare':
            B, D = random.sample([2, 3, 4], 2)
            A = random.randint(-5, 5)
            x = random.randint(-3, 3) * B - A
            C = random.randint(-5, 5)
            if (x + C) % D != 0:
                continue
            E = (x + A) // B + (x + C) // D
            ekv = f"\\frac{{x{_tecken_valfri(A)}}}{{{B}}} + \\frac{{x{_tecken_valfri(C)}}}{{{D}}} = {E}"
            mgn = math.lcm(B, D)
            forklaring = (
                f"Multiplicera alla termer med den gemensamma nämnaren {mgn} för att bli av med bråken. "
                f"Förenkla och lös sedan ut x = {x}."
            )

        elif typ == 'x_i_namnare':
            B = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
            x = random.randint(-10, 10)
            if x + B == 0:
                continue
            C = random.choice([-4, -3, -2, -1, 2, 3, 4])
            taljare = C * (x + B)
            ekv = f"\\frac{{{taljare}}}{{x {_tecken(B)}}} = {C}"
            forklaring = (
                f"Multiplicera båda sidor med nämnaren (x {_tecken(B)}): "
                f"{taljare} = {C}(x {_tecken(B)}). Dividera med {C} och lös ut x = {x}."
            )

        elif typ == 'gomda_forstagrads':
            A = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
            B = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
            C = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
            if A + B == C:
                continue
            D = (A + B - C) * x + A * B
            C_str = _x_term_med_tecken(C)
            ekv = f"(x {_tecken(A)})(x {_tecken(B)}) = x^2 {C_str}{_tecken_valfri(D)}".strip()
            forklaring = (
                f"Multiplicera ihop parenteserna i vänsterledet. x²-termerna tar ut varandra på båda sidor, "
                f"och kvar blir en vanlig förstagradsekvation som ger x = {x}."
            )

        return Uppgift(
            info_text="Lös ekvationen:",
            latex_text=ekv,
            fraga="Vad är x? (Svara med ett heltal):",
            ratt_svar=x,
            input_typ="text",
            svarstyp="int",
            undertext="Lös gärna på papper och skriv in ditt svar.",
            losningsforslag=forklaring,
        )


def skapa_alg_uttryck_uppgift(niva):
    def formatera_svar(k2, k, m):
        return formatera_polynom([(k2, 'x^2'), (k, 'x'), (m, '')])

    if niva == 1:
        typ = random.choice([
            'minus_parentes',
            'term_och_parentes',
            'konstant_parentes',
            'mult_parentes',
            'faktorisera',
            'forhallande_blanda',
            'forhallande_forenkla',
        ])
    elif niva == 2:
        typ = random.choice([
            'faktorisera_avancerat',
            'mult_parentes_koeff',
            'flersteg',
            'rationell',
            'likhet_parentes',
            'forhallande_dela_total',
            'forhallande_tre_parter',
            'ekvation_uttryck',
        ])
    else:
        raise ValueError(f"Ogiltig nivå: {niva}. Förväntade 1 eller 2.")

    while True:
        svar_ratt = d1 = d2 = d3 = None
        alg_uttryck_str = ""
        forklaring = ""

        if typ == 'forhallande_blanda':
            A, B = random.randint(1, 3), random.randint(2, 5)
            while math.gcd(A, B) != 1 or A == B:
                A, B = random.randint(1, 3), random.randint(2, 5)
            k = random.randint(2, 6)
            saft, vatten = A * k, B * k
            total = saft + vatten
            fraga_vatten = random.choice([True, False])
            info = f"Du ska blanda saft och vatten i förhållandet {A}:{B}. Du häller i {saft}\xa0dl koncentrerad saft."
            if fraga_vatten:
                fraga = "Hur många deciliter (dl) vatten ska du blanda med?"
                svar = vatten
                forklaring = f"1 del motsvarar {saft} / {A} = {k} dl. Eftersom vattnet är {B} delar behövs {B} · {k} = {vatten} dl vatten."
            else:
                fraga = "Hur många deciliter (dl) färdigblandad saft får du totalt?"
                svar = total
                forklaring = f"1 del motsvarar {saft} / {A} = {k} dl. Totalt finns {A} + {B} = {A + B} delar, vilket ger {A + B} · {k} = {total} dl."
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga=fraga,
                ratt_svar=svar,
                input_typ="text",
                svarstyp="int",
                suffix="dl",
                undertext="Svara med ett heltal.",
                losningsforslag=forklaring,
            )

        elif typ == 'forhallande_forenkla':
            A, B = random.randint(2, 6), random.randint(2, 6)
            while math.gcd(A, B) != 1 or A == B:
                A, B = random.randint(2, 6), random.randint(2, 6)
            k = random.randint(3, 8)
            killar, tjejer = A * k, B * k
            if random.choice([True, False]):
                info = f"I en klass finns det {killar} killar och {tjejer} tjejer."
                fraga = "Vilket är förhållandet mellan antalet killar och tjejer?"
            else:
                info = f"I en fruktskål ligger {killar} äpplen och {tjejer} päron."
                fraga = "Vilket är förhållandet mellan antalet äpplen och päron?"
            forklaring = f"Dividera båda talen i {killar}:{tjejer} med den största gemensamma delaren {k}. Det ger {A}:{B}."
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga=fraga,
                ratt_svar=f"{A}:{B}",
                input_typ="text",
                svarstyp="ratio",
                undertext="Svara på enklaste form med ett kolon (t.ex. 2:3).",
                losningsforslag=forklaring,
            )

        elif typ == 'minus_parentes':
            a = random.choice([1, 2, 3, 4, 5])
            c = random.choice([v for v in [2, 3, 4, 5, 6] if v != a])
            B = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
            alg_uttryck_str = f"{_x_term(a)} - ({c}x {_tecken(B)})"
            svar_ratt = formatera_svar(0, a - c, -B)
            forklaring = (
                f"Minustecknet framför parentesen byter tecken på alla termer inuti: "
                f"{_x_term(a)} - {c}x {_tecken(-B)} = {svar_ratt}."
            )
            return Uppgift(
                info_text="Förenkla uttrycket så långt som möjligt:",
                latex_text=alg_uttryck_str,
                undertext="Skriv det förenklade uttrycket (t.ex. -x + 2).",
                fraga="Skriv det förenklade uttrycket:",
                ratt_svar=svar_ratt,
                input_typ="text",
                svarstyp="string_math",
                losningsforslag=forklaring,
            )

        elif typ == 'term_och_parentes':
            a = random.choice([2, 3, 4, 5, 6])
            c = random.choice([2, 3, 4, 5])
            op = random.choice(['+', '-'])
            if op == '-' and a == c:
                continue
            B = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
            alg_uttryck_str = f"{a}x {op} {c}(x {_tecken(B)})"
            k_x = a + c if op == '+' else a - c
            konst = c * B if op == '+' else -c * B
            svar_ratt = formatera_svar(0, k_x, konst)
            if op == '+':
                forklaring = (
                    f"Multiplicera in {c} i parentesen och förenkla: "
                    f"{a}x + {c}x {_tecken(konst)} = {svar_ratt}."
                )
            else:
                forklaring = (
                    f"Multiplicera in -{c} i parentesen (tänk på minustecknet): "
                    f"{a}x - {c}x {_tecken(konst)} = {svar_ratt}."
                )
            return Uppgift(
                info_text="Förenkla uttrycket så långt som möjligt:",
                latex_text=alg_uttryck_str,
                undertext="Skriv det förenklade uttrycket (t.ex. 8x - 3).",
                fraga="Skriv det förenklade uttrycket:",
                ratt_svar=svar_ratt,
                input_typ="text",
                svarstyp="string_math",
                losningsforslag=forklaring,
            )

        elif typ == 'konstant_parentes':
            a, c = random.sample([2, 3, 4, 5], 2)
            A = random.choice([-4, -3, -2, 2, 3, 4])
            B = random.choice([-4, -3, -2, 2, 3, 4])
            alg_uttryck_str = f"{a}(x {_tecken(A)}) - {c}(x {_tecken(B)})"
            svar_ratt = formatera_svar(0, a - c, a * A - c * B)
            forklaring = (
                f"Multiplicera in i båda parenteserna (tänk på minustecknet framför {c}): "
                f"{a}x {_tecken(a * A)} - {c}x {_tecken(-c * B)} = {svar_ratt}."
            )
            return Uppgift(
                info_text="Förenkla uttrycket så långt som möjligt:",
                latex_text=alg_uttryck_str,
                undertext="Skriv det förenklade uttrycket (t.ex. 2x + 5).",
                fraga="Skriv det förenklade uttrycket:",
                ratt_svar=svar_ratt,
                input_typ="text",
                svarstyp="string_math",
                losningsforslag=forklaring,
            )

        elif typ == 'mult_parentes':
            A = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
            B = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
            alg_uttryck_str = f"(x {_tecken(A)})(x {_tecken(B)})"
            svar_ratt = formatera_svar(1, A + B, A * B)
            if A == -B:
                d1 = formatera_svar(1, 2 * abs(A), A * B)
                d2 = formatera_svar(1, -2 * abs(A), A * B)
                d3 = formatera_svar(1, 0, -A * B)
            elif A == B:
                d1 = formatera_svar(1, -2 * A, A * A)
                d2 = formatera_svar(1, 0, A * A)
                d3 = formatera_svar(1, 2 * A, -A * A)
            else:
                d1 = formatera_svar(1, -(A + B), A * B)
                d2 = formatera_svar(1, A - B, -A * B)
                d3 = formatera_svar(1, -A + B, -A * B)
            forklaring = (
                f"Multiplicera varje term i första parentesen med varje term i den andra: "
                f"x² {_x_term_med_tecken(B)} {_x_term_med_tecken(A)} {_tecken(A * B)} = {svar_ratt}."
            )

        elif typ == 'faktorisera':
            k = random.choice([2, 3, 4, 5, 6, 7])
            a = random.choice([v for v in [2, 3, 4, 5, 6] if v != k])
            b = random.choice([v for v in range(1, 7) if math.gcd(a, v) == 1])
            op = random.choice(['+', '-'])
            alg_uttryck_str = f"{k * a}x {op} {k * b}"
            svar_ratt = f"{k}({a}x {op} {b})"
            forklaring = f"Största gemensamma faktor i {k * a}x och {k * b} är {k}. Bryter du ut {k} får du {svar_ratt}."
            return Uppgift(
                info_text="Faktorisera uttrycket så långt som möjligt:",
                latex_text=alg_uttryck_str,
                undertext="Bryt ut största gemensamma faktor (t.ex. 3(2x + 5)).",
                fraga="Skriv det faktoriserade uttrycket:",
                ratt_svar=svar_ratt,
                input_typ="text",
                svarstyp="string_math",
                losningsforslag=forklaring,
            )

        elif typ == 'forhallande_dela_total':
            A, B = random.randint(2, 7), random.randint(2, 7)
            while math.gcd(A, B) != 1 or A == B:
                A, B = random.randint(2, 7), random.randint(2, 7)
            k = random.choice([50, 100, 200, 500])
            total = (A + B) * k
            info = f"Två personer ska dela på {formatera_kr(total)}\xa0kr i förhållandet {A}:{B} (den första får {A} delar, den andra får {B} delar)."
            if random.choice([True, False]):
                fraga = "Hur många kronor får den som får den STÖRSTA andelen?"
                svar = max(A, B) * k
                forklaring = (
                    f"Totalt finns {A} + {B} = {A + B} delar. En del är {formatera_kr(total)} / {A + B} = {formatera_kr(k)} kr. "
                    f"Den största andelen är {max(A, B)} · {formatera_kr(k)} = {formatera_kr(svar)} kr."
                )
            else:
                fraga = "Hur många kronor får den som får den MINSTA andelen?"
                svar = min(A, B) * k
                forklaring = (
                    f"Totalt finns {A} + {B} = {A + B} delar. En del är {formatera_kr(total)} / {A + B} = {formatera_kr(k)} kr. "
                    f"Den minsta andelen är {min(A, B)} · {formatera_kr(k)} = {formatera_kr(svar)} kr."
                )
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga=fraga,
                ratt_svar=svar,
                input_typ="text",
                svarstyp="int",
                suffix="kr",
                undertext="Svara med ett heltal.",
                losningsforslag=forklaring,
            )

        elif typ == 'forhallande_tre_parter':
            A, B, C = random.randint(1, 4), random.randint(1, 4), random.randint(1, 4)
            while math.gcd(A, B, C) != 1 or (A == B == C):
                A, B, C = random.randint(1, 4), random.randint(1, 4), random.randint(1, 4)
            k = random.randint(3, 8)
            recept_typ = random.choice(['marinad', 'betong'])
            if recept_typ == 'marinad':
                info = f"Ett recept på marinad anger förhållandet mellan olja, soja och vinäger till {A}:{B}:{C}. Du gör en stor sats och använder {A * k}\xa0msk olja."
                delar = [('soja', B, B * k), ('vinäger', C, C * k)]
                vald_del = random.choice(delar)
                fraga = f"Hur många matskedar {vald_del[0]} ska du använda?"
                suffix = "msk"
            else:
                info = f"För att blanda en viss sorts betong är förhållandet mellan cement, grus och sand {A}:{B}:{C}. Du använder {A * k}\xa0kg cement."
                delar = [('grus', B, B * k), ('sand', C, C * k)]
                vald_del = random.choice(delar)
                fraga = f"Hur många kg {vald_del[0]} ska du använda?"
                suffix = "kg"
            forklaring = f"1 del motsvarar {A * k} / {A} = {k} {suffix}. Eftersom {vald_del[0]} är {vald_del[1]} delar blir det {vald_del[1]} · {k} = {vald_del[2]} {suffix}."
            return Uppgift(
                info_box_text=info,
                info_box_style="blue",
                fraga=fraga,
                ratt_svar=vald_del[2],
                input_typ="text",
                svarstyp="int",
                suffix=suffix,
                undertext="Svara med ett heltal.",
                losningsforslag=forklaring,
            )

        elif typ == 'likhet_parentes':
            A, D = random.sample([2, 3, 4, 5], 2)
            E = random.choice([v for v in [-5, -4, -3, -2, 2, 3, 4, 5] if (D * v) % A == 0])
            F = random.choice([v for v in range(-10, 11) if v not in (-1, 0, 1) and (D * v) % A == 0])
            B = (D * E) // A
            C = (D * F) // A
            VL = f"{A}({formatera_polynom([(B, 'x'), (C, '')])})"
            HL = f"{D}( \\dots )"
            alg_uttryck_str = f"{VL} = {HL}"
            svar_ratt = formatera_polynom([(E, 'x'), (F, '')])
            vl_utvecklat = formatera_polynom([(A * B, 'x'), (A * C, '')])
            forklaring = (
                f"Multiplicera ut vänsterledet till {vl_utvecklat}. "
                f"Dividera sedan varje term med {D} för att se vad som ska stå i parentesen: {svar_ratt}."
            )
            return Uppgift(
                info_text="Skriv ett uttryck i parentesen så att likheten gäller:",
                latex_text=alg_uttryck_str,
                undertext="Svara på formen ax + b (t.ex. 6x - 15).",
                fraga="Vad ska stå i parentesen?",
                ratt_svar=svar_ratt,
                input_typ="text",
                svarstyp="string_math",
                losningsforslag=forklaring,
            )

        elif typ == 'ekvation_uttryck':
            variant = random.choice([
                'multipel_add_sub',
                'multipel_omvand',
                'halva_add_sub',
                'halva_omvand',
            ])
            if variant == 'multipel_add_sub':
                a = random.choice([2, 3, 4, 5])
                k = random.choice([2, 3])
                b = random.choice([v for v in range(5, 20) if v % a != 0])
                c = random.choice([-7, -5, -4, -3, 3, 4, 5, 6, 8])
                ny_koeff = a * k
                svar = k * b + c
                uttryck = f"{ny_koeff}x + {c}" if c > 0 else f"{ny_koeff}x - {abs(c)}"
                steg = f"{k} · {b} {'+' if c > 0 else '-'} {abs(c)} = {k * b} {'+' if c > 0 else '-'} {abs(c)} = {svar}"
                forklaring = (
                    f"Du behöver inte räkna ut vad x är. Eftersom {ny_koeff}x är {k} gånger så mycket som {a}x, "
                    f"gäller att {ny_koeff}x = {k} · {b} = {k * b}. Då blir {uttryck} = {steg}."
                )
            elif variant == 'multipel_omvand':
                a = random.choice([2, 3, 4])
                k = random.choice([2, 3])
                b = random.choice([v for v in range(4, 15) if v % a != 0])
                c = random.choice([15, 20, 25, 30, 40])
                ny_koeff = a * k
                svar = c - k * b
                uttryck = f"{c} - {ny_koeff}x"
                forklaring = (
                    f"Eftersom {ny_koeff}x = {k} · ({a}x) = {k} · {b} = {k * b}, "
                    f"blir {uttryck} = {c} - {k * b} = {svar}."
                )
            elif variant == 'halva_add_sub':
                halv_a = random.choice([2, 3, 4, 5])
                a = halv_a * 2
                b = random.choice([v for v in range(4, 22, 2) if v % a != 0])
                c = random.choice([-7, -5, -4, -3, 3, 4, 5, 6, 8])
                halv_b = b // 2
                svar = halv_b + c
                uttryck = f"{halv_a}x + {c}" if c > 0 else f"{halv_a}x - {abs(c)}"
                steg = f"{halv_b} {'+' if c > 0 else '-'} {abs(c)} = {svar}"
                forklaring = (
                    f"Du behöver inte räkna ut vad x är. Eftersom {halv_a}x är hälften av {a}x, "
                    f"måste {halv_a}x vara hälften av {b}, alltså {halv_b}. Då blir {uttryck} = {steg}."
                )
            else:  # halva_omvand
                halv_a = random.choice([2, 3, 4, 5])
                a = halv_a * 2
                b = random.choice([v for v in range(4, 22, 2) if v % a != 0])
                c = random.choice([12, 15, 20, 25, 30])
                halv_b = b // 2
                svar = c - halv_b
                uttryck = f"{c} - {halv_a}x"
                forklaring = (
                    f"Eftersom {halv_a}x är hälften av {a}x, är {halv_a}x = {b} / 2 = {halv_b}. "
                    f"Då blir {uttryck} = {c} - {halv_b} = {svar}."
                )
            return Uppgift(
                info_box_text=f"Anta att <b>{a}x = {b}</b>.",
                info_box_style="blue",
                fraga=f"Vad är då värdet av uttrycket {uttryck}?",
                ratt_svar=svar,
                input_typ="text",
                svarstyp="int",
                undertext="Tips: Du behöver inte lösa ut x.",
                losningsforslag=forklaring,
            )

        elif typ == 'rationell':
            C = random.choice([2, 3, 4, 5])
            a = random.choice([-4, -3, -2, 2, 3, 4])
            b = random.choice([-5, -4, -3, -2, 2, 3, 4, 5])
            alg_uttryck_str = f"\\frac{{{a * C}x^2 {_tecken(b * C)}x}}{{{C}x}}"
            svar_ratt = f"{a}x {_tecken(b)}"
            forklaring = (
                f"Dividera varje term i täljaren med {C}x: "
                f"{a * C}x² / ({C}x) = {a}x och {b * C}x / ({C}x) = {b}. "
                f"Det ger {svar_ratt}."
            )
            return Uppgift(
                info_text="Förenkla uttrycket så långt som möjligt:",
                latex_text=alg_uttryck_str,
                undertext="Svara på formen ax + b (t.ex. 3x - 2).",
                fraga="Skriv det förenklade uttrycket:",
                ratt_svar=svar_ratt,
                input_typ="text",
                svarstyp="string_math",
                losningsforslag=forklaring,
            )

        elif typ == 'faktorisera_avancerat':
            c = random.choice([2, 3, 4, 5])
            a = random.choice([v for v in [2, 3, 4, 5] if v != c])
            b = random.choice([v for v in range(1, 6) if math.gcd(a, v) == 1])
            var_typ, op = random.choice(['xy', 'x2']), random.choice(['+', '-'])
            if var_typ == 'xy':
                alg_uttryck_str = f"{c * a}xy {op} {c * b}x"
                svar_ratt = f"{c}x({a}y {op} {b})"
            else:
                alg_uttryck_str = f"{c * a}x^2 {op} {c * b}x"
                svar_ratt = f"{c}x({a}x {op} {b})"
            forklaring = f"Båda termerna har {c}x som största gemensamma faktor. Bryter du ut {c}x får du {svar_ratt}."
            return Uppgift(
                info_text="Faktorisera uttrycket så långt som möjligt:",
                latex_text=alg_uttryck_str,
                undertext="Bryt ut största gemensamma faktor (t.ex. 3x(2x - 5)).",
                fraga="Skriv det faktoriserade uttrycket:",
                ratt_svar=svar_ratt,
                input_typ="text",
                svarstyp="string_math",
                losningsforslag=forklaring,
            )

        elif typ == 'mult_parentes_koeff':
            a, c = random.choice([2, 3, 4]), random.choice([2, 3, 4])
            b = random.choice([-4, -3, -2, -1, 1, 2, 3, 4])
            d = random.choice([-4, -3, -2, -1, 1, 2, 3, 4])
            alg_uttryck_str = f"({a}x {_tecken(b)})({c}x {_tecken(d)})"
            k_x = a * d + b * c
            svar_ratt = formatera_svar(a * c, k_x, b * d)
            if k_x == 0:
                d1 = formatera_svar(a * c, 2 * abs(a * d), b * d)
                d2 = formatera_svar(a * c, -2 * abs(a * d), b * d)
                d3 = formatera_svar(a * c, 0, -b * d)
            else:
                d1 = formatera_svar(a * c, a * d - b * c, -b * d)
                d2 = formatera_svar(a * c, -k_x, b * d)
                d3 = formatera_svar(a * c, a * c + b * d, -b * d)
            forklaring = (
                f"Multiplicera varje term i första parentesen med varje term i den andra: "
                f"{a * c}x² {_x_term_med_tecken(a * d)} {_x_term_med_tecken(b * c)} {_tecken(b * d)} = {svar_ratt}."
            )

        elif typ == 'flersteg':
            a = random.choice([2, 3])
            b, c, d = (
                random.choice([-4, -3, 2, 3, 4]),
                random.choice([-3, -2, -1, 1, 2, 3]),
                random.choice([-3, -2, -1, 1, 2, 3]),
            )
            alg_uttryck_str = f"x({a}x {_tecken(b)}) - (x {_tecken(c)})(x {_tecken(d)})"
            svar_ratt = formatera_svar(a - 1, b - (c + d), -(c * d))
            d1 = formatera_svar(a, b - (c + d), c * d)
            d2 = formatera_svar(a + 1, b + c - d, -(c * d))
            d3 = formatera_svar(a - 1, b + c + d, c * d)
            forklaring = (
                f"Multiplicera först ut x({a}x {_tecken(b)}) = {a}x² {_tecken(b)}x och "
                f"(x {_tecken(c)})(x {_tecken(d)}) inom en egen parentes. "
                f"Byt sedan tecken på alla termer i den andra parentesen på grund av minustecknet framför, "
                f"och förenkla till {svar_ratt}."
            )

        if svar_ratt is None or d1 is None or d2 is None or d3 is None:
            continue

        svar_ratt_latex = f"${svar_ratt}$"
        alternativ = [svar_ratt_latex, f"${d1}$", f"${d2}$", f"${d3}$"]
        if len(set(alternativ)) == 4:
            break

    random.shuffle(alternativ)
    return Uppgift(
        info_text="Förenkla uttrycket:",
        latex_text=alg_uttryck_str,
        undertext="Lös gärna på papper och välj ditt svar.",
        fraga="Välj rätt alternativ:",
        ratt_svar=svar_ratt_latex,
        alternativ=alternativ,
        input_typ="radio",
        svarstyp="string",
        losningsforslag=forklaring,
    )

# Alias så att både ursprungliga namn och kortare importnamn i __init__.py fungerar
skapa_alg_uttryck = skapa_alg_uttryck_uppgift
