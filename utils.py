import streamlit as st
from fractions import Fraction
import sympy as sp
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
)
from models import Uppgift


_MATH_LOCALS = {"x": sp.Symbol("x"), "y": sp.Symbol("y")}
_MATH_TRANSFORMS = standard_transformations + (implicit_multiplication_application,)


def _rensa_math_str(s: str) -> str:
    return (
        str(s)
        .lower()
        .replace(",", ".")
        .replace("·", "*")
        .replace(" ", "")
        .replace("\xa0", "")
        .replace("^", "**")
    )


def _antal_termer(expr) -> int:
    return len(expr.args) if expr.is_Add else 1


def _ar_fullt_faktoriserat(expr_raw) -> bool:
    if not expr_raw.is_Mul:
        return False
    for faktor in expr_raw.args:
        if faktor.is_Add:
            if _antal_termer(faktor) != _antal_termer(sp.expand(faktor)):
                return False
            fakt_utbruten = sp.factor(faktor)
            if fakt_utbruten.is_Mul:
                icke_enhet = [a for a in fakt_utbruten.args if a != -1]
                if len(icke_enhet) > 1:
                    return False
    return True


def formatera_polynom(termer):
    res = ""
    for koeff, var in termer:
        if koeff == 0:
            continue
        if var == "":
            term_str = str(abs(koeff))
        else:
            term_str = var if abs(koeff) == 1 else f"{abs(koeff)}{var}"
        if res == "":
            res += f"-{term_str}" if koeff < 0 else term_str
        else:
            res += f" - {term_str}" if koeff < 0 else f" + {term_str}"
    return res if res != "" else "0"


def formatera_kr(b):
    return f"{int(round(b)):,}".replace(",", "\xa0")


def visa_infobox(text: str, style: str):
    colors = {
        "blue": ("#0056b3", "#f8f9fa"),
        "green": ("#28a745", "#e9ecef"),
        "pink": ("#e83e8c", "#fce4ec"),
        "purple": ("#8B008B", "#f3e5f5"),
    }
    border_color, bg_color = colors.get(style, ("#333", "#f4f4f4"))
    st.markdown(
        f"<div style='font-size: 22px; font-weight: bold; color: #333; margin-top: 30px; "
        f"background-color: {bg_color}; padding: 25px; border-radius: 10px; "
        f"border-left: 6px solid {border_color};'>{text}</div>",
        unsafe_allow_html=True,
    )


def ratta_svar(u: Uppgift, input_svar) -> str:
    if u.input_typ == "flera_text":
        if all(s.strip() != "" for s in input_svar):
            try:
                anv_svar_float = sorted([round(float(s.strip().replace(",", ".")), 4) for s in input_svar])
                return "ratt" if anv_svar_float == u.ratt_svar else "fel"
            except ValueError:
                return "format"
        return "tom"
    elif u.input_typ == "text":
        if input_svar.strip() != "":
            try:
                if u.svarstyp == "int":
                    svar_clean = input_svar.strip().replace(" ", "").replace("\xa0", "")
                    return "ratt" if int(svar_clean) == u.ratt_svar else "fel"
                elif u.svarstyp in ["float", "procent"]:
                    svar_clean = (
                        input_svar.strip()
                        .replace(",", ".")
                        .replace(" ", "")
                        .replace("\xa0", "")
                        .replace("%", "")
                    )
                    tol = getattr(u, "tolerans", 0.001)
                    return "ratt" if abs(float(svar_clean) - float(u.ratt_svar)) < tol else "fel"
                elif u.svarstyp == "fraction":
                    svar_clean = input_svar.strip().replace(" ", "").replace("\xa0", "").replace(",", ".")
                    return "ratt" if Fraction(svar_clean) == Fraction(u.ratt_svar) else "fel"
                elif u.svarstyp == "ratio":
                    svar_clean = input_svar.strip().replace(" ", "").replace("\xa0", "")
                    if ":" not in svar_clean:
                        return "format_ratio"
                    return "ratt" if svar_clean == str(u.ratt_svar) else "fel"
                elif u.svarstyp in ("string_math", "string_math_forenklat", "string_math_faktoriserat"):
                    svar_clean = _rensa_math_str(input_svar)
                    ratt_svar_str = _rensa_math_str(u.ratt_svar)
                    try:
                        expr_elev = parse_expr(svar_clean, local_dict=_MATH_LOCALS, transformations=_MATH_TRANSFORMS)
                        expr_facit = parse_expr(ratt_svar_str, local_dict=_MATH_LOCALS, transformations=_MATH_TRANSFORMS)

                        if sp.simplify(expr_elev - expr_facit) != 0:
                            return "fel"

                        if u.svarstyp == "string_math_forenklat":
                            if "(" in svar_clean or ")" in svar_clean:
                                return "fel"
                            if "/" in svar_clean and "/" not in ratt_svar_str:
                                return "fel"
                            expr_elev_raw = parse_expr(
                                svar_clean, local_dict=_MATH_LOCALS, transformations=_MATH_TRANSFORMS, evaluate=False
                            )
                            if _antal_termer(expr_elev_raw) != _antal_termer(sp.expand(expr_facit)):
                                return "fel"

                        elif u.svarstyp == "string_math_faktoriserat":
                            expr_elev_raw = parse_expr(
                                svar_clean, local_dict=_MATH_LOCALS, transformations=_MATH_TRANSFORMS, evaluate=False
                            )
                            if not _ar_fullt_faktoriserat(expr_elev_raw):
                                return "fel"

                        return "ratt"
                    except Exception:
                        return "format"
                elif u.svarstyp == "kalkyl_formel":
                    svar_clean = input_svar.strip().replace(" ", "").replace("\xa0", "").lower()
                    if not svar_clean.startswith("="):
                        return "format_saknar_likamed"
                    godkanda = [s.lower() for s in (u.ratt_svar_lista or [])]
                    return "ratt" if svar_clean in godkanda else "fel"
                elif u.svarstyp == "string":
                    svar_clean = str(input_svar).strip()
                    return "ratt" if svar_clean.lower() == str(u.ratt_svar).strip().lower() else "fel"
            except (ValueError, ZeroDivisionError):
                return "format"
        return "tom"
    elif u.input_typ in ["radio", "selectbox"]:
        if input_svar is not None and input_svar != "Välj svar...":
            return "ratt" if str(input_svar).strip() == str(u.ratt_svar).strip() else "fel"
        return "tom"
    return "fel"


def hantera_svar():
    st.session_state.rattat = True
    u = st.session_state.aktiv_uppgift
    uid = st.session_state.uppgift_id
    if u.input_typ == "flera_text":
        input_svar = [st.session_state.get(f"input_{uid}_{i}", "") for i in range(len(u.ratt_svar))]
    else:
        input_svar = st.session_state.get(f"input_single_{uid}")
        if input_svar is None:
            input_svar = "Välj svar..." if u.input_typ == "selectbox" else ""
    status = ratta_svar(u, input_svar)
    st.session_state.svar_status = status
    if status in ("ratt", "fel") and not st.session_state.get("poang_raknad", False):
        st.session_state.poang_raknad = True
        st.session_state.antal_forsok = st.session_state.get("antal_forsok", 0) + 1
        if status == "ratt":
            st.session_state.antal_ratt = st.session_state.get("antal_ratt", 0) + 1
            st.session_state.streak = st.session_state.get("streak", 0) + 1
        else:
            st.session_state.streak = 0
