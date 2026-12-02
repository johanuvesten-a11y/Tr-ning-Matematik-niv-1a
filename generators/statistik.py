import random
import numpy as np
from models import Uppgift
from graphics import rita_stat_graf


def skapa_stat_uppgift(niva=1):
    typ = random.choice(['spridning', 'konf_overlapp', 'konf_baklanges', 'konf_urval', 'konf_falskt', 'kausalitet'])
    if typ == 'spridning':
        num_points = random.randint(40, 60)
        x = np.random.uniform(10, 90, num_points)
        korr = random.choice(['Stark positiv', 'Svag positiv', 'Stark negativ', 'Svag negativ', 'Ingen korrelation'])
        if korr == 'Stark positiv':
            y = 1.5 * x + np.random.normal(0, 6, num_points)
        elif korr == 'Svag positiv':
            y = 1.5 * x + np.random.normal(0, 25, num_points)
        elif korr == 'Stark negativ':
            y = -1.5 * x + 150 + np.random.normal(0, 6, num_points)
        elif korr == 'Svag negativ':
            y = -1.5 * x + 150 + np.random.normal(0, 25, num_points)
        else:
            y = np.random.uniform(10, 90, num_points)
        return Uppgift(
            info_text_italic="Kika på spridningsdiagrammet ovan.",
            plotly_fig=rita_stat_graf(x, y),
            fraga="Vilken typ av korrelation visar diagrammet?",
            ratt_svar=korr,
            alternativ=['Välj svar...', 'Stark positiv', 'Svag positiv', 'Stark negativ', 'Svag negativ', 'Ingen korrelation'],
            input_typ="selectbox",
            svarstyp="string",
        )
    elif typ == 'konf_overlapp':
        A = random.randint(14, 25)
        B, fm = A - random.randint(1, 3), random.randint(2, 4)
        overlapp = (A - fm) <= (B + fm)
        ratt = (
            "Vi kan inte vara helt säkra på vilket parti som är störst, eftersom felmarginalerna överlappar."
            if overlapp
            else "Parti A är med största sannolikhet större än Parti B, eftersom felmarginalerna inte överlappar."
        )
        alts = [
            ratt,
            "Parti A är garanterat större än Parti B." if overlapp else "Vi kan inte vara helt säkra på vilket parti som är störst, eftersom felmarginalerna överlappar.",
            "Parti A har ökat mer än Parti B sedan förra valet.",
            f"Parti A kommer att få exakt {A}\xa0% av rösterna i valet.",
        ]
        random.shuffle(alts)
        return Uppgift(
            info_box_text=f"En väljarbarometer visar att Parti A får {A}\xa0% och Parti B får {B}\xa0% av väljarstödet. Felmarginalen är ±{fm}\xa0procentenheter för båda partierna vid 95\xa0% konfidensgrad.",
            info_box_style="purple",
            fraga="Vilken slutsats kan dras med 95\xa0% säkerhet?",
            ratt_svar=ratt,
            alternativ=alts,
            input_typ="radio",
            svarstyp="string",
            losningsforslag=f"Parti A:s intervall är {A-fm}–{A+fm} % och Parti B:s intervall är {B-fm}–{B+fm} %. När intervallen överlappar går det inte att säkert avgöra vilket parti som är störst.",
        )
    elif typ == 'konf_baklanges':
        resultat = round(random.uniform(4.0, 12.0), 1)
        fm = round(random.uniform(1.5, 3.5), 1)
        ratt = f"Resultatet var {f'{resultat:g}'.replace('.', ',')}\xa0% med en felmarginal på ±{f'{fm:g}'.replace('.', ',')}\xa0procentenheter."
        alts = [
            ratt,
            f"Resultatet var {f'{round(resultat+fm, 1):g}'.replace('.', ',')}\xa0% med en felmarginal på ±{f'{round(fm*2, 1):g}'.replace('.', ',')}\xa0procentenheter.",
            f"Resultatet var {f'{round(resultat-fm, 1):g}'.replace('.', ',')}\xa0% med en felmarginal på ±{f'{round(resultat+fm, 1):g}'.replace('.', ',')}\xa0procentenheter.",
            f"Resultatet var {f'{resultat:g}'.replace('.', ',')}\xa0% med en felmarginal på ±{f'{round(fm/2, 1):g}'.replace('.', ',')}\xa0procentenheter.",
        ]
        random.shuffle(alts)
        return Uppgift(
            info_box_text=f"Ett 95\xa0% konfidensintervall för andelen defekta produkter i en fabrik anges till {f'{round(resultat-fm, 1):g}'.replace('.', ',')}-{f'{round(resultat+fm, 1):g}'.replace('.', ',')}\xa0%.",
            info_box_style="purple",
            fraga="Vad var resultatet i själva stickprovet, och vad var felmarginalen?",
            ratt_svar=ratt,
            alternativ=alts,
            input_typ="radio",
            svarstyp="string",
            losningsforslag="Stickprovsresultatet ligger alltid mitt i konfidensintervallet (medelvärdet av nedre och övre gräns), och felmarginalen är halva intervallets bredd.",
        )
    elif typ == 'konf_urval':
        scenario = random.choice(['minska_fm', 'öka_n_effekt', 'minska_n_effekt', 'jamfora_tva_n'])
        fm = round(random.uniform(3.0, 5.0), 1)
        if scenario == 'minska_fm':
            ratt = "Fråga betydligt fler personer i nästa undersökning."
            alts = [
                ratt,
                "Fråga färre personer så att risken för felräkning minskar.",
                "Bara fråga personer som de vet är insatta i ämnet.",
                "Ställa frågan på ett annat sätt så att fler svarar ja.",
            ]
            info = f"En tidning publicerar en opinionsundersökning men tycker att felmarginalen på ±{f'{fm:g}'.replace('.', ',')}\xa0procentenheter gör resultatet för osäkert. De vill ha ett snävare (mindre) konfidensintervall nästa månad."
            fraga = "Vad är det bästa sättet för dem att minska felmarginalen rent statistiskt?"
        elif scenario == 'öka_n_effekt':
            ratt = "Felmarginalen minskar och intervallet blir snävare."
            alts = [
                ratt,
                "Felmarginalen ökar och intervallet blir bredare.",
                "Felmarginalen påverkas inte alls av antalet tillfrågade.",
                "Resultatet i själva stickprovet ändras.",
            ]
            info = "Ett undersökningsföretag brukar fråga 1\xa0000 personer i sina mätningar. Till nästa mätning bestämmer de sig för att ställa samma fråga till 3\xa0000 personer istället. Båda beräknas med 95\xa0% konfidensgrad."
            fraga = "Vad händer med felmarginalen när de ökar antalet tillfrågade på detta sätt?"
        elif scenario == 'minska_n_effekt':
            ratt = "Felmarginalen ökar (intervallet blir bredare)."
            alts = [
                ratt,
                "Felmarginalen minskar (intervallet blir snävare).",
                "Felmarginalen påverkas inte, så länge det är exakt samma fråga.",
                "Undersökningen blir helt ogiltig och kan inte användas alls.",
            ]
            info = "En forskare skickar ut en enkät till 2\xa0000 personer, men får en väldigt låg svarsfrekvens och bara 400\xa0personer svarar. Hon beräknar ett 95\xa0% konfidensintervall baserat på de 400 svaren."
            fraga = "Hur blir felmarginalen nu, jämfört med om alla 2\xa0000 hade svarat?"
        else:
            ratt = "Undersökning A har en större felmarginal än Undersökning B."
            alts = [
                ratt,
                "Undersökning B har en större felmarginal än Undersökning A.",
                "De har exakt samma felmarginal eftersom båda har 95\xa0% konfidensgrad.",
                "Det går inte att säga vilken felmarginal som är störst utan att veta vad folk svarade.",
            ]
            info = "Två olika tidningar gör varsin undersökning om samma sak. Båda använder 95\xa0% konfidensgrad. Undersökning A frågar 500\xa0slumpmässigt valda personer. Undersökning B frågar 2\xa0500\xa0slumpmässigt valda personer."
            fraga = "Vilket påstående om undersökningarnas felmarginal är sant?"
        random.shuffle(alts)
        return Uppgift(
            info_box_text=info,
            info_box_style="purple",
            fraga=fraga,
            ratt_svar=ratt,
            alternativ=alts,
            input_typ="radio",
            svarstyp="string",
        )
    elif typ == 'konf_falskt':
        resultat, fm = random.randint(55, 75), random.randint(2, 4)
        ratt = f"Mellan {resultat - fm}\xa0% och {resultat + fm}\xa0% av eleverna *som tillfrågades* vill ha längre raster."
        alts = [
            ratt,
            f"Det sanna värdet för hela skolan ligger med 95\xa0% säkerhet mellan {resultat - fm}\xa0% och {resultat + fm}\xa0%.",
            f"I det faktiska stickprovet svarade exakt {resultat}\xa0% att de vill ha längre raster.",
            "Även om intervallet är brett, finns det en risk att det sanna värdet ligger utanför intervallet.",
        ]
        random.shuffle(alts)
        return Uppgift(
            info_box_text=f"En undersökning visar att {resultat}\xa0% av eleverna på en stor skola vill ha längre raster. Undersökningen har en felmarginal på ±{fm}\xa0procentenheter vid 95\xa0% konfidensgrad.",
            info_box_style="purple",
            fraga="Vilket av följande påståenden är FALSKT (felaktigt)?",
            ratt_svar=ratt,
            alternativ=alts,
            input_typ="radio",
            svarstyp="string",
            losningsforslag="I själva stickprovet vet vi exakt hur många som svarade ja (precis 55–75 %). Felmarginalen handlar om osäkerheten när vi drar slutsatser om hela populationen.",
        )
    else:  # kausalitet
        scenario = random.choice(['glass', 'skor', 'pulsklocka'])
        if scenario == 'glass':
            info = (
                "En kommunal utredare har samlat in data över ett helt år. Hen upptäcker ett starkt samband (en positiv korrelation) mellan hur mycket glass som säljs och hur många personer som drunknar. Ju mer glass som säljs, desto fler drunkningsolyckor inträffar.<br><br>"
                "Utredaren drar slutsatsen att glassätande gör människor trötta, vilket orsakar drunkningsolyckorna. Kommunen överväger därför att förbjuda glassförsäljning vid stränderna."
            )
            fraga = "Vad är det mest sannolika felet med utredarens slutsats?"
            ratt = "Utredaren blandar ihop korrelation med kausalitet. Varmt sommarväder är en bakomliggande faktor som orsakar BÅDE mer glassätande och fler badande."
            alts = [
                ratt,
                "Utredaren borde ha kollat på data över tio år, ett år är för kort tid för att bevisa att glass orsakar drunkning.",
                "Felmarginalen i undersökningen är troligtvis för stor.",
                "Drunkningsolyckor orsakar stress och sorg, vilket leder till att människor tröstäter glass i högre utsträckning.",
            ]
        elif scenario == 'skor':
            info = "En stor undersökning genomförs på en grundskola, från förskoleklass till årskurs 9. Forskarna mäter elevernas skostorlek och testar sedan deras förmåga att lösa svåra matematikuppgifter. Resultatet visar en mycket stark positiv korrelation: Ju större fötter en elev har, desto bättre är eleven på matematik."
            fraga = "Vilken är den mest rimliga förklaringen till det starka sambandet?"
            ratt = "Det finns en bakomliggande orsak (ålder) som förklarar båda sakerna. Äldre barn har hunnit få både större fötter och lära sig mer matematik."
            alts = [
                ratt,
                "Att ha stora fötter ger bättre balans, vilket frigör hjärnkapacitet till att räkna matematik.",
                "Det är ett slumpmässigt fel (statistiskt brus), och sambandet skulle försvinna om man frågade fler elever.",
                "Att tänka intensivt på svår matematik ökar blodcirkulationen, vilket på sikt får fötterna att växa snabbare.",
            ]
        else:  # pulsklocka
            info = (
                "Ett företag säljer dyra pulsklockor. I sin reklamkampanj hänvisar de till en ny undersökning som visar att personer som äger företagets pulsklocka i genomsnitt har lägre blodtryck och bättre kondition än de som inte äger en pulsklocka.<br><br>"
                "Företaget hävdar därför i reklamen: <i>'Köp vår pulsklocka – den förbättrar din hälsa!'</i>"
            )
            fraga = "Varför kan man kritisera företagets påstående med hjälp av begreppet kausalitet?"
            ratt = "Bara för att det finns ett samband betyder det inte att klockan ORSAKAR hälsan. Personer som redan tränar mycket är mer benägna att köpa pulsklockor."
            alts = [
                ratt,
                "Företaget har inte angett någon konfidensgrad, så man vet inte om resultatet är säkerställt.",
                "Personer med dålig hälsa kanske inte har råd att köpa dyra pulsklockor.",
                "Klockorna mäter ofta fel, så den uppmätta konditionen stämmer förmodligen inte överens med verkligheten.",
            ]
        random.shuffle(alts)
        return Uppgift(
            info_box_text=info,
            info_box_style="purple",
            fraga=fraga,
            ratt_svar=ratt,
            alternativ=alts,
            input_typ="radio",
            svarstyp="string",
        )
