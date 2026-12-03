import re
import time
from decimal import Decimal
from fractions import Fraction

from models import Uppgift
from utils import ratta_svar
from graphics import rita_plotly_graf
from generators import (
    skapa_graf_uppgift,
    skapa_alg_func_uppgift,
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

GENERATORER = {
    "Funktioner (Grafisk)": skapa_graf_uppgift,
    "Funktioner (Algebraisk)": skapa_alg_func_uppgift,
    "Ekvationer": skapa_ekv_uppgift,
    "Algebra": skapa_alg_uttryck,
    "Lån och ränta": skapa_lan,
    "Förändringsfaktor": skapa_ff,
    "Index": skapa_index,
    "Sannolikhetslära": skapa_slump,
    "Statistik": skapa_stat_uppgift,
    "Procent vs Procentenheter": skapa_procent,
    "Problemlösning": skapa_problemlosning,
}

# Moduler där samtliga uppgiftstyper ska ha lösningsförslag
KRAVER_LOSNINGSFORSLAG = {
    "Lån och ränta",
    "Förändringsfaktor",
    "Index",
    "Sannolikhetslära",
    "Statistik",
    "Procent vs Procentenheter",
    "Problemlösning",
}

MALL_LACKA_RE = re.compile(r"\$(?:ratt|alt\d*|a|d\d+)\$|\{[a-zA-Z_][a-zA-Z0-9_]*\}")


def _formatera_tal(val):
    if isinstance(val, Decimal):
        s = format(val.normalize(), "f")
        if "." in s:
            s = s.rstrip("0").rstrip(".")
        return s.replace(".", ",")
    return f"{float(val):g}".replace(".", ",")


def simulera_elevsvar(u: Uppgift):
    """Omvandlar uppgiftens facit till ett realistiskt elevsvar med komma, ^ och ·."""
    if u.input_typ == "flera_text":
        return [_formatera_tal(val) for val in u.ratt_svar]

    if u.input_typ in ("radio", "selectbox"):
        return str(u.ratt_svar)

    if u.input_typ == "text":
        if u.svarstyp == "int":
            return str(u.ratt_svar)
        if u.svarstyp in ("float", "procent"):
            return _formatera_tal(u.ratt_svar)
        if u.svarstyp == "fraction":
            if isinstance(u.ratt_svar, Fraction):
                return f"{u.ratt_svar.numerator}/{u.ratt_svar.denominator}"
            return str(u.ratt_svar)
        if u.svarstyp == "kalkyl_formel":
            return str(u.ratt_svar_visning)
        if u.svarstyp == "string_math":
            return str(u.ratt_svar).replace("**", "^").replace("*", "·")
        return str(u.ratt_svar)

    return ""


def _hitta_mall_lackor(u: Uppgift):
    """Letar efter oexpanderade variabelnamn som '$ratt$' eller '{resultat}'."""
    texter = [u.info_box_text, u.fraga, u.undertext, u.losningsforslag, u.ratt_svar]
    if u.alternativ:
        texter.extend(u.alternativ)
    for txt in texter:
        if isinstance(txt, str):
            traff = MALL_LACKA_RE.search(txt)
            if traff:
                return traff.group(0)
    return None


def kor_stresstest(antal_per_niva=200):
    print(f"Startar stresstest ({antal_per_niva} körningar per generator och nivå)...\n")
    totalt_fel = 0

    for namn, gen_func in GENERATORER.items():
        for niva in (1, 2):
            start_tid = time.perf_counter()
            fel_lista = []

            for i in range(antal_per_niva):
                try:
                    u = gen_func(niva)

                    if not isinstance(u, Uppgift):
                        fel_lista.append(f"Körning {i}: Returnerade inte ett Uppgift-objekt.")
                        continue

                    if not u.fraga or not str(u.fraga).strip():
                        fel_lista.append(f"Körning {i}: Tom frågetext.")

                    lacka = _hitta_mall_lackor(u)
                    if lacka:
                        fel_lista.append(f"Körning {i}: Oexpanderad mallvariabel '{lacka}' hittades i texten.")

                    if namn in KRAVER_LOSNINGSFORSLAG:
                        if not u.losningsforslag or not str(u.losningsforslag).strip():
                            fel_lista.append(f"Körning {i}: Saknar lösningsförslag (fråga: '{u.fraga}').")

                    # Kontrollera flervalsfrågor
                    if u.input_typ in ("radio", "selectbox"):
                        if not u.alternativ or len(u.alternativ) < 2:
                            fel_lista.append(f"Körning {i}: Saknar svarsalternativ.")
                        elif u.ratt_svar not in u.alternativ:
                            fel_lista.append(
                                f"Körning {i}: Facit '{u.ratt_svar}' finns inte bland alternativen {u.alternativ}."
                            )
                        elif len(set(u.alternativ)) != len(u.alternativ):
                            fel_lista.append(f"Körning {i}: Dubbletter i alternativen {u.alternativ}.")

                    # Testa att rättningsfunktionen godkänner facitsvaret
                    elevsvar = simulera_elevsvar(u)
                    status = ratta_svar(u, elevsvar)
                    if status != "ratt":
                        fel_lista.append(
                            f"Körning {i}: Rättning gav '{status}' för elevsvar '{elevsvar}' "
                            f"(facit: '{u.ratt_svar}', svarstyp: '{u.svarstyp}', fråga: '{u.fraga}')."
                        )

                    # Extrakontroll: oförkortade bråk ska också godkännas
                    if u.svarstyp == "fraction" and isinstance(u.ratt_svar, Fraction):
                        oforkortat = f"{u.ratt_svar.numerator * 2}/{u.ratt_svar.denominator * 2}"
                        if ratta_svar(u, oforkortat) != "ratt":
                            fel_lista.append(
                                f"Körning {i}: Oförkortat bråk '{oforkortat}' underkändes (facit: '{u.ratt_svar}')."
                            )

                    # Extrakontroll: samtliga godkända kalkylbladsformler i listan
                    if u.svarstyp == "kalkyl_formel" and getattr(u, "ratt_svar_lista", None):
                        for formel in u.ratt_svar_lista:
                            if ratta_svar(u, formel) != "ratt":
                                fel_lista.append(
                                    f"Körning {i}: Kalkylbladsformeln '{formel}' i ratt_svar_lista underkändes."
                                )

                    # Kontrollera färdiga Plotly-figurer (träddiagram, spridning, kuber)
                    if getattr(u, "plotly_fig", None) is not None and len(u.plotly_fig.data) == 0:
                        fel_lista.append(f"Körning {i}: plotly_fig saknar data/traces.")

                    # Testa grafrendering (de 10 första körningarna för att spara tid)
                    if u.graf_f is not None and i < 10:
                        rita_plotly_graf(
                            f=u.graf_f,
                            visa_facit=True,
                            q_vis_type=u.q_type_vis,
                            trace_x=u.trace_x,
                            trace_y=u.trace_y,
                            trace_alla_x=u.trace_alla_x,
                        )

                except Exception as e:
                    fel_lista.append(f"Körning {i}: Kraschade med {type(e).__name__}: {e}")

            tid_ms = (time.perf_counter() - start_tid) * 1000
            if fel_lista:
                totalt_fel += len(fel_lista)
                print(f"❌ {namn} (Nivå {niva}) — {len(fel_lista)} fel ({tid_ms:.0f} ms)")
                for f in fel_lista[:3]:
                    print(f"   -> {f}")
            else:
                print(f"✅ {namn:<28} Nivå {niva}: {antal_per_niva}/{antal_per_niva} OK ({tid_ms:.0f} ms)")

    print("\n" + "=" * 55)
    if totalt_fel == 0:
        print("🎉 Alla tester gick igenom utan ett enda fel!")
    else:
        print(f"⚠️ Totalt {totalt_fel} fel hittades. Se detaljerna ovan.")


if __name__ == "__main__":
    kor_stresstest(antal_per_niva=200)
