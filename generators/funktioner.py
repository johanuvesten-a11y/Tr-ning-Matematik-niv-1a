import math
import random
import numpy as np
from models import Uppgift
from utils import formatera_polynom


def generera_deterministisk_funktion(tillat_snabb_sinus=True):
    typ = random.choice(['linjar', 'kvadratisk', 'kubisk', 'exponential', 'sinus'])
    if typ == 'linjar':
        k = random.choice([-2, -1.5, -1, -0.5, 0.5, 1, 1.5, 2])
        x_target = random.randint(-5, 5)
        y_target = random.randint(-5, 5)
        m = y_target - k * x_target
        return lambda x: k * x + m
    elif typ == 'kvadratisk':
        a = random.choice([-1, -0.5, 0.5, 1])
        h = random.randint(-3, 3)
        v = random.randint(-4, 4)
        return lambda x: a * (x - h)**2 + v
    elif typ == 'kubisk':
        a = random.choice([-0.5, -0.25, 0.25, 0.5])
        h = random.randint(-2, 2)
        v = random.randint(-3, 3)
        return lambda x: a * (x - h)**3 + v
    elif typ == 'exponential':
        bas = random.choice([2.0, 0.5])
        a = random.choice([-2, -1, 1, 2])
        h = random.randint(-2, 2)
        v = random.randint(-4, 4)
        return lambda x: a * (bas ** (x - h)) + v
    elif typ == 'sinus':
        a = random.randint(2, 4) * random.choice([-1, 1])
        period = random.choice([0.25, 0.5]) if tillat_snabb_sinus else 0.25
        h = random.randint(-2, 2)
        v = random.randint(-2, 2)
        return lambda x: a * np.sin(np.pi * period * (x - h)) + v


def skapa_graf_uppgift(niva):
    if niva == 1:
        fraga_typ = random.choice(['hitta_y', 'hitta_x'])
    elif niva == 2:
        fraga_typ = random.choice(['f_x_plus_c', 'f_f_c', 'f_a_op_f_b', 'f_kx'])
    else:
        raise ValueError(f"Ogiltig nivå: {niva}. Förväntade 1 eller 2.")

    tillat_snabb_sinus = fraga_typ in ('hitta_y', 'f_f_c', 'f_a_op_f_b')

    while True:
        f = generera_deterministisk_funktion(tillat_snabb_sinus=tillat_snabb_sinus)
        giltiga_punkter = []
        for x_val in [i / 2 for i in range(-16, 17)]:
            y_val = round(float(f(x_val)), 6)
            if abs(y_val) <= 10 and round(y_val * 2, 4).is_integer():
                giltiga_punkter.append((round(x_val, 4), round(y_val, 4)))

        if not giltiga_punkter:
            continue

        if fraga_typ == 'hitta_y':
            target_x, target_y = random.choice(giltiga_punkter)
            fraga = f"Bestäm f({target_x:g})".replace('.', ',')
            forklaring = (
                f"Läs av y-värdet på grafen vid x = {target_x:g}. "
                f"Där är f({target_x:g}) = {target_y + 0.0:g}."
            ).replace('.', ',')
            return Uppgift(
                graf_funktion=f,
                extra_data={'q_type_vis': 'vis_find_y', 'trace_x': target_x, 'trace_y': target_y},
                fraga=fraga,
                ratt_svar=[round(target_y, 4) + 0.0],
                input_typ="flera_text",
                svarstyp="array_float",
                losningsforslag=forklaring,
            )

        elif fraga_typ == 'hitta_x':
            y_till_x = {}
            for px, py in giltiga_punkter:
                y_till_x.setdefault(py, set()).add(px)
            giltiga_y = [py for py, xs in y_till_x.items() if len(xs) <= 3]
            if not giltiga_y:
                continue
            target_y = random.choice(giltiga_y)
            alla_x = sorted(y_till_x[target_y])
            if len(alla_x) == 1:
                fraga = f"Bestäm x om f(x) = {target_y + 0.0:g}".replace('.', ',')
            else:
                fraga = f"Bestäm alla x-värden i grafen om f(x) = {target_y + 0.0:g}".replace('.', ',')
            x_lista_str = ", ".join(f"{ans + 0.0:g}".replace('.', ',') for ans in alla_x)
            forklaring = (
                f"Följ den horisontella linjen y = {target_y + 0.0:g} och läs av x-värdet där grafen skär linjen: "
                f"x = {x_lista_str}."
            ).replace('.', ',')
            return Uppgift(
                graf_funktion=f,
                extra_data={'q_type_vis': 'vis_find_x', 'trace_y': target_y, 'trace_alla_x': alla_x},
                fraga=fraga,
                ratt_svar=[round(ans, 4) + 0.0 for ans in alla_x],
                input_typ="flera_text",
                svarstyp="array_float",
                losningsforslag=forklaring,
            )

        elif fraga_typ == 'f_x_plus_c':
            y_till_x = {}
            for px, py in giltiga_punkter:
                if round(py, 4).is_integer():
                    y_till_x.setdefault(py, set()).add(px)
            giltiga_y = [py for py, xs in y_till_x.items() if len(xs) <= 3]
            if not giltiga_y:
                continue
            target_y = random.choice(giltiga_y)
            alla_mal_x = sorted(y_till_x[target_y])
            c = random.choice([-3, -2, -1, 1, 2, 3])
            c_str = f"+ {c}" if c > 0 else f"- {abs(c)}"
            ratt_svar = sorted([tx - c for tx in alla_mal_x])
            fraga = f"Bestäm x om f(x {c_str}) = {target_y + 0.0:g}".replace('.', ',')
            u_str = ", ".join(f"{tx + 0.0:g}".replace('.', ',') for tx in alla_mal_x)
            svar_str = ", ".join(f"{ans + 0.0:g}".replace('.', ',') for ans in ratt_svar)
            forklaring = (
                f"Läs först av på grafen för vilka u som f(u) = {target_y + 0.0:g}, vilket ger u = {u_str}. "
                f"Sätt sedan x {c_str} = u och lös ut x = {svar_str}."
            ).replace('.', ',')
            return Uppgift(
                graf_funktion=f,
                extra_data={'q_type_vis': 'vis_find_x', 'trace_y': target_y, 'trace_alla_x': alla_mal_x},
                fraga=fraga,
                ratt_svar=[round(ans, 4) + 0.0 for ans in ratt_svar],
                input_typ="flera_text",
                svarstyp="array_float",
                losningsforslag=forklaring,
            )

        elif fraga_typ == 'f_f_c':
            valid_c = []
            for x_val in range(-8, 9):
                y1 = round(float(f(x_val)), 6)
                if y1.is_integer() and -8 <= y1 <= 8:
                    y2 = round(float(f(y1)), 6)
                    if abs(y2) <= 10 and round(y2 * 2, 4).is_integer():
                        valid_c.append((x_val, int(round(y1)), round(y2, 4)))
            if not valid_c:
                continue
            c, y1_int, y2_val = random.choice(valid_c)
            fraga = f"Bestäm f(f({c}))"
            forklaring = (
                f"Börja inifrån: läs av f({c}) = {y1_int} på grafen. "
                f"Läs sedan av f({y1_int}) = {y2_val + 0.0:g}."
            ).replace('.', ',')
            return Uppgift(
                graf_funktion=f,
                fraga=fraga,
                ratt_svar=[round(y2_val, 4) + 0.0],
                input_typ="flera_text",
                svarstyp="array_float",
                losningsforslag=forklaring,
            )

        elif fraga_typ == 'f_a_op_f_b':
            hel_punkter = [
                p for p in giltiga_punkter
                if round(p[1], 4).is_integer() and round(p[0], 4).is_integer()
            ]
            if len(hel_punkter) < 2:
                continue
            p1, p2 = random.sample(hel_punkter, 2)
            op = random.choice(['+', '-'])
            svar = p1[1] + p2[1] if op == '+' else p1[1] - p2[1]
            fraga = f"Bestäm f({p1[0]:g}) {op} f({p2[0]:g})".replace('.', ',')
            y2_uttryck = f"({p2[1]:g})" if p2[1] < 0 else f"{p2[1]:g}"
            forklaring = (
                f"Läs av värdena var för sig på grafen: f({p1[0]:g}) = {p1[1]:g} och f({p2[0]:g}) = {p2[1]:g}. "
                f"Beräkna sedan {p1[1]:g} {op} {y2_uttryck} = {svar + 0.0:g}."
            ).replace('.', ',')
            return Uppgift(
                graf_funktion=f,
                fraga=fraga,
                ratt_svar=[round(svar, 4) + 0.0],
                input_typ="flera_text",
                svarstyp="array_float",
                losningsforslag=forklaring,
            )

        elif fraga_typ == 'f_kx':
            y_till_x = {}
            for px, py in giltiga_punkter:
                y_till_x.setdefault(py, set()).add(px)
            k_val = random.choice([2, -2])
            giltiga_y = []
            for py, xs in y_till_x.items():
                if len(xs) <= 3:
                    mojliga = [x / k_val for x in xs]
                    if all(round(s * 2, 4).is_integer() for s in mojliga):
                        giltiga_y.append(py)
            if not giltiga_y:
                continue
            mal_y = random.choice(giltiga_y)
            alla_mal_x = sorted(y_till_x[mal_y])
            mojliga_svar = sorted([x / k_val for x in alla_mal_x])
            fraga = f"Bestäm x om f({k_val:g}x) = {mal_y + 0.0:g}".replace('.', ',')
            u_str = ", ".join(f"{tx + 0.0:g}".replace('.', ',') for tx in alla_mal_x)
            svar_str = ", ".join(f"{ans + 0.0:g}".replace('.', ',') for ans in mojliga_svar)
            forklaring = (
                f"Läs först av på grafen för vilka u som f(u) = {mal_y + 0.0:g}, vilket ger u = {u_str}. "
                f"Sätt sedan {k_val:g}x = u och dividera med {k_val:g}, vilket ger x = {svar_str}."
            ).replace('.', ',')
            return Uppgift(
                graf_funktion=f,
                extra_data={'q_type_vis': 'vis_find_x', 'trace_y': mal_y, 'trace_alla_x': alla_mal_x},
                fraga=fraga,
                ratt_svar=[round(ans, 4) + 0.0 for ans in mojliga_svar],
                input_typ="flera_text",
                svarstyp="array_float",
                losningsforslag=forklaring,
            )


def skapa_alg_func_uppgift(niva):
    def formatera_linjar(k, m):
        return formatera_polynom([(k, 'x'), (m, '')])

    if niva == 1:
        typ = random.choice(['f_a', 'f_x_C', 'f_x_C_kvadrat'])
        func_type = random.choice(['linjar', 'kvadratisk', 'exponential']) if typ == 'f_a' else None
    elif niva == 2:
        typ = random.choice(['f_f_a', 'f_f_x_C', 'f_g_a', 'f_likamed_g'])
        func_type = None
    else:
        raise ValueError(f"Ogiltig nivå: {niva}. Förväntade 1 eller 2.")

    while True:
        if typ == 'f_a':
            a = random.randint(-10, 10)
            if func_type == 'linjar':
                k = random.choice([-5, -4, -3, -2, -1, 1, 2, 3, 4, 5])
                m = random.randint(-10, 10)
                svar = k * a + m
                f_str = formatera_linjar(k, m)
                m_steg = f" + {m}" if m > 0 else (f" - {-m}" if m < 0 else "")
                forklaring = f"Sätt in x = {a} i funktionen: f({a}) = {k} · ({a}){m_steg} = {svar}."
            elif func_type == 'kvadratisk':
                k = random.choice([-3, -2, -1, 1, 2, 3])
                m = random.randint(-10, 10)
                svar = k * (a**2) + m
                f_str = formatera_polynom([(k, 'x^2'), (m, '')])
                m_steg = f" + {m}" if m > 0 else (f" - {-m}" if m < 0 else "")
                forklaring = f"Sätt in x = {a}: f({a}) = {k} · ({a})²{m_steg} = {k * (a**2)}{m_steg} = {svar}."
            else:
                bas = random.choice([2, 3])
                a = random.randint(0, 4)
                k = random.choice([-3, -2, -1, 1, 2, 3])
                svar = k * (bas**a)
                if k == 1:
                    f_str = f"{bas}^x"
                elif k == -1:
                    f_str = f"-{bas}^x"
                else:
                    f_str = f"{k} \\cdot {bas}^x"
                forklaring = f"Sätt in x = {a}: f({a}) = {k} · {bas}^{a} = {k} · {bas**a} = {svar}."

            if abs(svar) <= 100:
                return Uppgift(
                    extra_data={
                        "info_text": "Givet funktionen:",
                        "latex_text": f"f(x) = {f_str}",
                        "undertext": "Lös gärna på papper och skriv in ditt svar.",
                    },
                    fraga=f"Bestäm f({a})",
                    ratt_svar=svar,
                    input_typ="text",
                    svarstyp="int",
                    losningsforslag=forklaring,
                )

        elif typ == 'f_x_C_kvadrat':
            x = random.randint(1, 10)
            k = random.choice([-3, -2, -1, 1, 2, 3])
            m = random.randint(-15, 15)
            C = k * (x**2) + m
            f_str = formatera_polynom([(k, 'x^2'), (m, '')])

            if abs(C) <= 300:
                forklaring = (
                    f"Lös ekvationen {f_str} = {C}. "
                    f"Det ger {k}x² = {C - m}, alltså x² = {x**2}. "
                    f"Den positiva roten är x = {x}."
                )
                return Uppgift(
                    extra_data={
                        "info_text": "Givet funktionen:",
                        "latex_text": f"f(x) = {f_str}",
                        "undertext": "Lös gärna på papper och skriv in ditt svar.",
                    },
                    fraga=f"Bestäm det positiva värdet på x om f(x) = {C}",
                    ratt_svar=x,
                    input_typ="text",
                    svarstyp="int",
                    losningsforslag=forklaring,
                )

        elif typ == 'f_x_C':
            b = random.choice([1, 1, 2, 3, 4])
            a_coeff = random.choice([-4, -3, -2, -1, 1, 2, 3, 4])
            if b > 1 and math.gcd(abs(a_coeff), b) > 1:
                continue
            m = random.randint(-15, 15)
            x = random.randint(-20, 20) * b
            if b == 1:
                C = a_coeff * x + m
                f_str = formatera_linjar(a_coeff, m)
            else:
                abs_a = abs(a_coeff)
                taljare = "x" if abs_a == 1 else f"{abs_a}x"
                tecken_prefix = "-" if a_coeff < 0 else ""
                term_x = f"{tecken_prefix}\\frac{{{taljare}}}{{{b}}}"
                C = (a_coeff * x) // b + m
                m_str = f" + {m}" if m > 0 else (f" - {-m}" if m < 0 else "")
                f_str = f"{term_x}{m_str}"

            forklaring = f"Ställ upp och lös ekvationen f(x) = {C}, vilket ger x = {x}."
            return Uppgift(
                extra_data={
                    "info_text": "Givet funktionen:",
                    "latex_text": f"f(x) = {f_str}",
                    "undertext": "Lös gärna på papper och skriv in ditt svar.",
                },
                fraga=f"Bestäm x om f(x) = {C}",
                ratt_svar=x,
                input_typ="text",
                svarstyp="int",
                losningsforslag=forklaring,
            )

        elif typ in ['f_f_a', 'f_f_x_C']:
            k = random.choice([-3, -2, 2, 3])
            m = random.randint(-10, 10)
            f_str = formatera_linjar(k, m)
            if typ == 'f_f_a':
                a = random.randint(-8, 8)
                inre = k * a + m
                svar = k * inre + m
                forklaring = (
                    f"Beräkna först det inre funktionsvärdet: f({a}) = {inre}. "
                    f"Beräkna sedan f({inre}) = {svar}."
                )
                return Uppgift(
                    extra_data={
                        "info_text": "Givet funktionen:",
                        "latex_text": f"f(x) = {f_str}",
                        "undertext": "Lös gärna på papper och skriv in ditt svar.",
                    },
                    fraga=f"Bestäm f(f({a}))",
                    ratt_svar=svar,
                    input_typ="text",
                    svarstyp="int",
                    losningsforslag=forklaring,
                )
            else:
                x = random.randint(-12, 12)
                inre = k * x + m
                C = k * inre + m
                forklaring = (
                    f"Börja utifrån: f(u) = {C} ger {f_str.replace('x', 'u')} = {C}, alltså u = {inre}. "
                    f"Lös sedan f(x) = {inre}, vilket ger x = {x}."
                )
                return Uppgift(
                    extra_data={
                        "info_text": "Givet funktionen:",
                        "latex_text": f"f(x) = {f_str}",
                        "undertext": "Lös gärna på papper och skriv in ditt svar.",
                    },
                    fraga=f"Bestäm x om f(f(x)) = {C}",
                    ratt_svar=x,
                    input_typ="text",
                    svarstyp="int",
                    losningsforslag=forklaring,
                )

        elif typ == 'f_g_a':
            k1 = random.choice([-4, -3, -2, -1, 2, 3, 4])
            m1 = random.randint(-10, 10)
            k2 = random.choice([-4, -3, -2, -1, 2, 3, 4])
            m2 = random.randint(-10, 10)
            a = random.randint(-5, 5)
            inre = k2 * a + m2
            svar = k1 * inre + m1
            forklaring = (
                f"Beräkna först g({a}) = {inre}. "
                f"Sätt sedan in det i f(x): f({inre}) = {svar}."
            )
            return Uppgift(
                extra_data={
                    "info_text": "Givet funktionerna:",
                    "latex_text": f"f(x) = {formatera_linjar(k1, m1)} \\quad \\text{{och}} \\quad g(x) = {formatera_linjar(k2, m2)}",
                    "undertext": "Lös gärna på papper och skriv in ditt svar.",
                },
                fraga=f"Bestäm f(g({a}))",
                ratt_svar=svar,
                input_typ="text",
                svarstyp="int",
                losningsforslag=forklaring,
            )

        elif typ == 'f_likamed_g':
            x = random.randint(-10, 10)
            k1, k2 = random.sample([-5, -4, -3, -2, 2, 3, 4, 5], 2)
            m1 = random.randint(-15, 15)
            m2 = (k1 - k2) * x + m1
            if abs(m2) > 40:
                continue
            f_str = formatera_linjar(k1, m1)
            g_str = formatera_linjar(k2, m2)
            forklaring = f"Sätt uttrycken lika med varandra: {f_str} = {g_str}. Lös ekvationen så får du x = {x}."
            return Uppgift(
                extra_data={
                    "info_text": "Givet funktionerna:",
                    "latex_text": f"f(x) = {f_str} \\quad \\text{{och}} \\quad g(x) = {g_str}",
                    "undertext": "Lös gärna på papper och skriv in ditt svar.",
                },
                fraga="Bestäm x om f(x) = g(x)",
                ratt_svar=x,
                input_typ="text",
                svarstyp="int",
                losningsforslag=forklaring,
            )
