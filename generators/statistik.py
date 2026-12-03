import random
import numpy as np
from models import Uppgift
from graphics import rita_stat_graf


def _fmt(val):
    """Formaterar decimaltal med svenskt kommatecken utan onödiga nollor."""
    return f"{round(val, 1):g}".replace(".", ",")


def skapa_stat_uppgift(niva=1):
    if niva == 1:
        typ = random.choice(['spridning', 'kausalitet', 'konf_urval'])
    else:
        typ = random.choice(['konf_baklanges', 'konf_overlapp', 'konf_falskt'])

    # =========================================================
    # NIVÅ 1: Begreppsförståelse & kvalitativa samband
    # =========================================================
    if typ == 'spridning':
        num_points = random.randint(40, 60)
        korr = random.choice([
            'Stark positiv',
            'Svag positiv',
            'Stark negativ',
            'Svag negativ',
            'Ingen korrelation',
        ])

        # Generera punkter tills stickprovets faktiska korrelation matchar facit
        for _ in range(100):
            x = np.random.uniform(10, 90, num_points)
            if korr == 'Stark positiv':
                y = 1.5 * x + np.random.normal(0, 7, num_points)
                ok = np.corrcoef(x, y)[0, 1] >= 0.88
            elif korr == 'Svag positiv':
                y = 0.8 * x + 40 + np.random.normal(0, 32, num_points)
                ok = 0.35 <= np.corrcoef(x, y)[0, 1] <= 0.55
            elif korr == 'Stark negativ':
                y = -1.5 * x + 150 + np.random.normal(0, 7, num_points)
                ok = np.corrcoef(x, y)[0, 1] <= -0.88
            elif korr == 'Svag negativ':
                y = -0.8 * x + 120 + np.random.normal(0, 32, num_points)
                ok = -0.55 <= np.corrcoef(x, y)[0, 1] <= -0.35
            else:
                y = np.random.uniform(10, 90, num_points)
                ok = abs(np.corrcoef(x, y)[0, 1]) <= 0.12

            if ok:
                break

        forklaringar = {
            'Stark positiv': "Punkterna stiger tydligt uppåt åt höger och ligger tätt samlade längs en tänkt linje, vilket visar en stark positiv korrelation.",
            'Svag positiv': "Punkterna har en svag uppåtgående trend åt höger men är ganska utspridda, vilket visar en svag positiv korrelation.",
            'Stark negativ': "Punkterna faller tydligt nedåt åt höger och ligger tätt samlade längs en tänkt linje, vilket visar en stark negativ korrelation.",
            'Svag negativ': "Punkterna har en svag nedåtgående trend åt höger men är ganska utspridda, vilket visar en svag negativ korrelation.",
            'Ingen korrelation': "Punkterna ligger slumpmässigt utspridda utan någon tydlig riktning uppåt eller nedåt, vilket innebär att det inte finns någon korrelation.",
        }

        return Uppgift(
            info_text_italic="Kika på spridningsdiagrammet ovan.",
            plotly_fig=rita_stat_graf(x, y),
            fraga="Vilken typ av korrelation visar diagrammet?",
            ratt_svar=korr,
            alternativ=[
                'Välj svar...',
                'Stark positiv',
                'Svag positiv',
                'Stark negativ',
                'Svag negativ',
                'Ingen korrelation',
            ],
            input_typ="selectbox",
            svarstyp="string",
            losningsforslag=forklaringar[korr],
        )

    elif typ == 'kausalitet':
        scenario = random.choice(['glass', 'skor', 'pulsklocka'])
        if scenario == 'glass':
            info = (
                "En kommunal utredare har samlat in data över ett helt år. Hen upptäcker ett starkt samband (en positiv korrelation) mellan hur mycket glass som säljs och hur många personer som drunknar. Ju mer glass som säljs, desto fler drunkningsolyckor inträffar.<br><br>"
                "Utredaren drar slutsatsen att glassätande gör människor trötta, vilket orsakar drunkningsolyckorna. Kommunen överväger därför att förbjuda glassförsäljning vid stränderna."
            )
            fraga = "Vad är det mest sannolika felet med utredarens slutsats?"
            ratt = "Utredaren blandar ihop korrelation med kausalitet. Varmt sommarväder är en bakomliggande faktor som orsakar både mer glassätande och fler badande."
            alts = [
                ratt,
                "Utredaren borde ha kollat på data över tio år, eftersom ett år är för kort tid för att visa att glass orsakar drunkning.",
                "Felmarginalen i undersökningen är troligtvis för stor för att sambandet ska gälla.",
                "Drunkningsolyckor orsakar stress och sorg, vilket leder till att människor tröstäter glass i högre utsträckning.",
            ]
            losning = "Korrelation (samband) betyder inte automatiskt kausalitet (orsakssamband). Här driver en tredje bakomliggande variabel – varmt väder – upp både glassförsäljningen och antalet badande."
        elif scenario == 'skor':
            info = (
                "En stor undersökning genomförs på en grundskola, från förskoleklass till årskurs 9. "
                "Forskarna mäter elevernas skostorlek och testar sedan deras förmåga att lösa svåra matematikuppgifter. "
                "Resultatet visar en mycket stark positiv korrelation: ju större fötter en elev har, desto bättre är eleven på matematik."
            )
            fraga = "Vilken är den mest rimliga förklaringen till det starka sambandet?"
            ratt = "Det finns en bakomliggande orsak (ålder) som förklarar båda sakerna. Äldre barn har hunnit få både större fötter och lära sig mer matematik."
            alts = [
                ratt,
                "Att ha stora fötter ger bättre balans, vilket frigör koncentration till att räkna matematik.",
                "Det är ett slumpmässigt fel (statistiskt brus) som skulle försvinna om man testade fler elever.",
                "Att tänka intensivt på svår matematik ökar blodcirkulationen, vilket på sikt får fötterna att växa snabbare.",
            ]
            losning = "Skostorlek orsakar inte bättre mattekunskaper. Istället är ålder en bakomliggande faktor som gör att både fötterna och matematikkunskaperna växer samtidigt."
        else:  # pulsklocka
            info = (
                "Ett företag säljer dyra pulsklockor. I sin reklamkampanj hänvisar de till en ny undersökning som visar att personer som äger företagets pulsklocka i genomsnitt har lägre blodtryck och bättre kondition än de som inte äger en pulsklocka.<br><br>"
                "Företaget hävdar därför i reklamen: <i>'Köp vår pulsklocka – den förbättrar din hälsa!'</i>"
            )
            fraga = "Varför kan man kritisera företagets påstående med hjälp av begreppet kausalitet?"
            ratt = "Bara för att det finns ett samband betyder det inte att klockan orsakar hälsan. Personer som redan tränar mycket är mer benägna att köpa pulsklockor."
            alts = [
                ratt,
                "Företaget har inte angett någon konfidensgrad, så man vet inte om resultatet är säkerställt.",
                "Företaget jämför bara personer med och utan klocka, istället för att jämföra sin klocka med konkurrenternas modeller.",
                "Klockorna mäter ofta fel, så den uppmätta konditionen stämmer förmodligen inte överens med verkligheten.",
            ]
            losning = "Här finns en tydlig risk för omvänd kausalitet eller urvalseffekt: det är troligen intresset för träning och hälsa som får människor att köpa klockan, inte klockan som skapar konditionen."

        random.shuffle(alts)
        return Uppgift(
            info_box_text=info,
            info_box_style="purple",
            fraga=fraga,
            ratt_svar=ratt,
            alternativ=alts,
            input_typ="radio",
            svarstyp="string",
            losningsforslag=losning,
        )

    elif typ == 'konf_urval':
        scenario = random.choice(['minska_fm', 'oka_n_effekt', 'minska_n_effekt', 'jamfora_tva_n'])
        if scenario == 'minska_fm':
            fm = round(random.uniform(3.0, 5.0), 1)
            ratt = "Fråga betydligt fler slumpmässigt valda personer i nästa undersökning."
            alts = [
                ratt,
                "Fråga färre personer så att risken för felräkning minskar.",
                "Bara fråga personer som de vet är insatta i ämnet.",
                "Ställa frågan på ett annat sätt så att fler svarar ja.",
            ]
            info = (
                f"En tidning publicerar en opinionsundersökning men tycker att felmarginalen på ±{_fmt(fm)}\xa0procentenheter "
                "gör resultatet för osäkert. De vill ha ett snävare (mindre) konfidensintervall nästa månad."
            )
            fraga = "Vad är det bästa sättet för dem att minska felmarginalen rent statistiskt?"
            losning = "Ett större slumpmässigt urval minskar den slumpmässiga osäkerheten och ger en mindre felmarginal."
        elif scenario == 'oka_n_effekt':
            ratt = "Felmarginalen minskar och intervallet blir snävare."
            alts = [
                ratt,
                "Felmarginalen ökar och intervallet blir bredare.",
                "Felmarginalen påverkas inte alls av antalet tillfrågade.",
                "Felmarginalen blir noll eftersom urvalet är tillräckligt stort.",
            ]
            info = (
                "Ett undersökningsföretag brukar fråga 1\xa0000 personer i sina mätningar. Till nästa mätning bestämmer de sig "
                "för att ställa samma fråga till 3\xa0000 slumpmässigt valda personer istället. Båda beräknas med 95\xa0% konfidensgrad."
            )
            fraga = "Vad händer med felmarginalen när de ökar antalet tillfrågade på detta sätt?"
            losning = "När stickprovsstorleken ökar från 1\xa0000 till 3\xa0000 blir uppskattningen mer exakt, så felmarginalen minskar och konfidensintervallet blir snävare."
        elif scenario == 'minska_n_effekt':
            ratt = "Felmarginalen ökar (intervallet blir bredare)."
            alts = [
                ratt,
                "Felmarginalen minskar (intervallet blir snävare).",
                "Felmarginalen påverkas inte, så länge det är exakt samma fråga.",
                "Felmarginalen försvinner helt när urvalet understiger 500 personer.",
            ]
            info = (
                "En forskare planerar först att fråga 2\xa0000 slumpvis utvalda personer i en enkät, men på grund av minskad budget "
                "kan hon bara göra ett slumpmässigt urval på 400\xa0personer istället. Hon beräknar ett 95\xa0% konfidensintervall."
            )
            fraga = "Hur blir felmarginalen nu, jämfört med om hon hade kunnat fråga 2\xa0000 personer?"
            losning = "Ett mindre urval (400 istället för 2\xa0000) ger större osäkerhet i skattningen, vilket gör felmarginalen större och konfidensintervallet bredare."
        else:  # jamfora_tva_n
            ratt = "Undersökning A har en större felmarginal än Undersökning B."
            alts = [
                ratt,
                "Undersökning B har en större felmarginal än Undersökning A.",
                "De har exakt samma felmarginal eftersom båda har 95\xa0% konfidensgrad.",
                "Det går inte att säga vilken felmarginal som är störst utan att veta hur gammal undersökningen är.",
            ]
            info = (
                "Två olika tidningar gör varsin undersökning om samma sak. Båda använder 95\xa0% konfidensgrad. "
                "Undersökning A frågar 500\xa0slumpmässigt valda personer. Undersökning B frågar 2\xa0500\xa0slumpmässigt valda personer."
            )
            fraga = "Vilket påstående om undersökningarnas felmarginal är sant?"
            losning = "Vid samma konfidensgrad ger ett mindre stickprov en större felmarginal. Eftersom Undersökning A bara frågar 500 personer får den större felmarginal än Undersökning B (2\xa0500 personer)."

        random.shuffle(alts)
        return Uppgift(
            info_box_text=info,
            info_box_style="purple",
            fraga=fraga,
            ratt_svar=ratt,
            alternativ=alts,
            input_typ="radio",
            svarstyp="string",
            losningsforslag=losning,
        )

    # =========================================================
    # NIVÅ 2: Beräkningar & fördjupad tolkning av intervall
    # =========================================================
    elif typ == 'konf_baklanges':
        resultat = round(random.uniform(5.0, 15.0), 1)
        fm = random.choice([1.2, 1.4, 1.6, 1.8, 2.0, 2.2, 2.4, 2.6, 2.8, 3.0, 3.2, 3.4])
        nedre = round(resultat - fm, 1)
        ovre = round(resultat + fm, 1)
        bredd = round(2 * fm, 1)

        ratt = f"Resultatet var {_fmt(resultat)}\xa0% med en felmarginal på ±{_fmt(fm)}\xa0procentenheter."
        alts = [
            ratt,
            f"Resultatet var {_fmt(resultat)}\xa0% med en felmarginal på ±{_fmt(bredd)}\xa0procentenheter.",
            f"Resultatet var {_fmt(ovre)}\xa0% med en felmarginal på ±{_fmt(fm)}\xa0procentenheter.",
            f"Resultatet var {_fmt(nedre)}\xa0% med en felmarginal på ±{_fmt(bredd)}\xa0procentenheter.",
        ]
        random.shuffle(alts)
        return Uppgift(
            info_box_text=f"Ett 95\xa0% konfidensintervall för andelen defekta produkter i en fabrik anges till {_fmt(nedre)}–{_fmt(ovre)}\xa0%.",
            info_box_style="purple",
            fraga="Vad var resultatet i själva stickprovet, och vad var felmarginalen?",
            ratt_svar=ratt,
            alternativ=alts,
            input_typ="radio",
            svarstyp="string",
            losningsforslag=(
                f"Stickprovsresultatet ligger mitt i intervallet: ({_fmt(nedre)} + {_fmt(ovre)}) / 2 = {_fmt(resultat)}\xa0%. "
                f"Felmarginalen är halva intervallets bredd: ({_fmt(ovre)} − {_fmt(nedre)}) / 2 = ±{_fmt(fm)}\xa0procentenheter."
            ),
        )

    elif typ == 'konf_overlapp':
        overlapp = random.choice([True, False])
        A = random.randint(18, 30)
        fm = random.randint(2, 4)
        if overlapp:
            diff = random.randint(1, 2 * fm - 1)
        else:
            diff = 2 * fm + random.randint(1, 3)
        B = A - diff

        ratt = (
            "Vi kan inte vara helt säkra på vilket parti som är störst, eftersom felmarginalerna överlappar."
            if overlapp
            else "Parti A är med största sannolikhet större än Parti B, eftersom felmarginalerna inte överlappar."
        )
        motsats = (
            "Parti A är med största sannolikhet större än Parti B, eftersom felmarginalerna inte överlappar."
            if overlapp
            else "Vi kan inte vara helt säkra på vilket parti som är störst, eftersom felmarginalerna överlappar."
        )
        alts = [
            ratt,
            motsats,
            "Parti A har ökat mer än Parti B sedan förra valet.",
            f"Parti A kommer att få exakt {A}\xa0% av rösterna i valet.",
        ]
        random.shuffle(alts)

        if overlapp:
            losning = (
                f"Parti A:s intervall är {A - fm}–{A + fm}\xa0% och Parti B:s intervall är {B - fm}–{B + fm}\xa0%. "
                f"Eftersom intervallen överlappar (mellan {A - fm}\xa0% och {B + fm}\xa0%) går det inte att säkert avgöra vilket parti som är störst."
            )
        else:
            losning = (
                f"Parti A:s intervall är {A - fm}–{A + fm}\xa0% och Parti B:s intervall är {B - fm}–{B + fm}\xa0%. "
                f"Eftersom Parti A:s lägsta värde ({A - fm}\xa0%) ligger över Parti B:s högsta värde ({B + fm}\xa0%) överlappar intervallen inte, och Parti A är med största sannolikhet störst."
            )

        return Uppgift(
            info_box_text=(
                f"En väljarbarometer visar att Parti A får {A}\xa0% och Parti B får {B}\xa0% av väljarstödet. "
                f"Felmarginalen är ±{fm}\xa0procentenheter för båda partierna vid 95\xa0% konfidensgrad."
            ),
            info_box_style="purple",
            fraga="Vilken slutsats kan dras med 95\xa0% säkerhet?",
            ratt_svar=ratt,
            alternativ=alts,
            input_typ="radio",
            svarstyp="string",
            losningsforslag=losning,
        )

    else:  # konf_falskt
        resultat, fm = random.randint(55, 75), random.randint(2, 4)
        ratt = (
            f"Vi vet inte exakt hur många av de tillfrågade eleverna som ville ha längre raster, "
            f"utan bara att det var mellan {resultat - fm}\xa0% och {resultat + fm}\xa0%."
        )
        alts = [
            ratt,
            f"Det sanna värdet för hela skolan ligger med 95\xa0% säkerhet mellan {resultat - fm}\xa0% och {resultat + fm}\xa0%.",
            f"I det faktiska stickprovet svarade exakt {resultat}\xa0% att de vill ha längre raster.",
            "Även om intervallet är brett finns det en liten risk (5\xa0%) att det sanna värdet för hela skolan ligger utanför intervallet.",
        ]
        random.shuffle(alts)
        return Uppgift(
            info_box_text=(
                f"En undersökning visar att {resultat}\xa0% av eleverna på en stor skola vill ha längre raster. "
                f"Undersökningen har en felmarginal på ±{fm}\xa0procentenheter vid 95\xa0% konfidensgrad."
            ),
            info_box_style="purple",
            fraga="Vilket av följande påståenden är FALSKT (felaktigt)?",
            ratt_svar=ratt,
            alternativ=alts,
            input_typ="radio",
            svarstyp="string",
            losningsforslag=(
                f"I själva stickprovet vet vi exakt hur många som svarade ja (precis {resultat}\xa0%). "
                f"Felmarginalen (±{fm}\xa0procentenheter) handlar om osäkerheten när vi drar slutsatser om hela skolan, inte om de elever som redan tillfrågats."
            ),
        )
