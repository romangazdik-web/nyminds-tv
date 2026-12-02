# Nymind OS – CHANGELOG

## v6.4.3 — 2. prosince 2026

- **Návrat k odsouhlasenému CINEMATIC vzhledu:** obnoveny syté modrofialové a růžovofialové gradienty všech šesti hlavních dlaždic; zrušen vizuální efekt pozdního monochromatického přepsání.
- **Filmové pozadí:** vrácena fialově-modrá filmová atmosféra, dobře čitelný levý titulek a jemnější denní zvýraznění bez bílé či světle fialové plochy.
- **Navigace a doporučení:** původní fialové akcenty, jemné světelné efekty a viditelné zvýraznění při ovládání šipkami dálkového ovladače.
- **Hodiny, datum a počasí:** pozice, velikost, vzhled i logika zůstávají nedotčeny oproti 6.4.2.
- **Bez změny funkčnosti:** beze změn Cinema, Živá TV, TizenTube, Rádio, PS5, sport, katalogy i klávesové zkratky. Dynamické filmové doporučení není nahrazeno statickým filmem z referenční fotky.
- **Ověření:** zdrojová kontrola příslušných souborů a metadat na GitHubu, bez skutečného testu na televizoru.
- **Rollback:** větev `backup/pre-cinematic-restoration-2026-12-02` uchovává stav před změnou.

## v6.4.2 — 2. prosince 2026

- **Denní CINEMATIC znovu tmavý:** výrazně zpevněn modrofialový filmový překryv přes pozadí, bez bílé či světle fialové plochy.
- **Automatické přepínání zůstává:** mezi 8:00–18:00 jen nepatrná změna barev; večer se používá tmavý motiv.
- **Schválené dlaždice a horní panel:** odstraněny denní změny jasu dlaždic a pozadí pravého widgetu; čas, datum a počasí beze změny.
- **Bez zásahu do funkcí:** Cinema, Živá TV, TizenTube, rádio, sport, doporučení a ovládání zůstaly v tomto vydání nezměněny.
- **Ověření:** kontrola obsahu souborů a verze v GitHubu; zobrazení na Samsung TV zatím neověřeno.

## v6.4.0 — 1. prosince 2026

- **Bezpečné okraje Samsungu:** posun loga, horní nabídky a filmového obsahu dovnitř televizní plochy, aby první písmena a karty nebyly useknuté vlivem ořezu či overscanu.
- **Automatické sezónní ozdoby:** decentní tematický roh má skutečný kalendář s ilustracemi SVG uloženými přímo v aplikaci, bez dalších stahování a bez celoplošných animací.
- **Každý prosincový týden jiná ozdoba:** 1.–7. 12. baňka; 8.–14. 12. hvězda; 15.–21. 12. rolničky; 22.–26. 12. perníček. Motivy se automaticky přepínají podle data a obnovují také při běhu aplikace.
- **Další svátky:** Velikonoce (pohyblivé datum správně vypočtené i pro další roky), Halloween (dýně), podzimní listy, Nový rok, Tři králové, Valentýn a krátké jarní, zimní či letní akcenty.
- **Filmům více prostoru:** spodní čtyři doporučení mají vyšší, bohatší karty s širšími náhledy, čitelnějším kontrastem a výraznějším, ale stále jemným zvýrazněním.
- **Zachováno:** tmavý Quiet Vice styl, čtyři funkční filmové přepínače, dynamický fanart, Nymind Cinema, LIVE/IPTV, TizenTube, Signál Rádio a aktuální sportovní přehled fotbalu/NHL.
- **Kompatibilita:** vlastní inline SVG + ES5 pro Samsung Tizen 3, bez externích grafických knihoven.
- **Ověření:** GitHub Actions kontrola JavaScriptu, datového kalendáře včetně týdnů adventu a Velikonoc, 1920×1080 skutečné vykreslení na HTTP serveru. Reálné ovládání je nutné potvrdit na Samsungu.
- **Rollback:** předchozí stabilní vydání `v6.3.0`.

---
## v6.3.0 — 1. prosince 2026

- **Nové „Quiet Vice“ prostředí:** tmavé filmové pozadí s jemnými tyrkysovými, lehce korálovými akcenty bez přehnaných efektů. Plynulejší delší gradient pod řadu aplikací; zachované čtyři funkční filmové přepínače.
- **Aplikace:** všechny běžné ikony jsou jednoduché bílé kontury na tlumených tmavých kartách. PS5 zachovává originální logo a textovou zálohu. Aktivní karta má decentní tyrkysové zvýraznění.
- **Horní navigace:** Domů, Hledat, TV, Sport a Nový výběr; odstraněné rušivé bílé obrysy. Hodiny jsou výrazně větší.
- **Pravý tmavý panel:** Signál Rádio nabízí skutečná právě hraná jména skladby a interpreta přes PLAY.CZ OnAir (když data nelze načíst, zobrazuje to zřetelně). Tlačítko umožňuje zapnout či pozastavit stream. Sport ukazuje dnešní nejdůležitější fotbalové soutěže a následně NHL, české časy a dostupná živá/final skóre.
- **Spolehlivý sport:** hodinový GitHub Actions proces stahuje skutečný rozpis z ESPN a publikuje `data/sports.json`. TV načítá stejnooriginový JSON, případně CDN zálohu a až nakonec přímý zdroj, takže nemusí mít povolený CORS přístup ke sportovním API.
- **Vánoční nálada:** jen velmi jemná výzdoba o prosincových víkendech nebo 23.–26. prosince, bez padajícího sněhu přes celou televizi.
- **Spodní filmové karty:** plnoplošné široké obrázky odpovídající IMDb ID vybraného titulu; při chybě správný plakát nebo tmavý neutralní pozadí, žádné záměny filmů.
- **Kompatibilita:** HTML/CSS/JavaScript v jednom dokumentu; ES5 pro Samsung Tizen 3 / Chromium 47, původní modul a ostatní aplikace zachovány.
- **Ověření:** GitHub Actions syntax/validace, 1920×1080 headless render, PLAY.CZ a ESPN API smoke test i same-origin sportovní JSON. Reálné ovládání musí ještě potvrdit Samsung TV.
- **Rollback:** oficiální vydání `v6.2.0`.

---
## v6.2.0 — 1. prosince 2026

- **Nové horní ovládání:** odstraněny duplicitní položky PS5 a Aplikace; nyní Domů, Hledat, Nedávné a Nový výběr. Hledat nabízí zadání názvu přes TV klávesnici a výsledky Cinemeta, Nedávné ukazuje aplikace skutečně spuštěné z Nymind OS.
- **Počasí:** zrušen nepotřebný profilový kruh „R“. Přidány přesné ikony pro jasno ve dne a v noci, polojasno, zataženo, mlhu, déšť, sníh a bouřku; den/noc se řídí polem `is_day` z Open-Meteo. Automatické sezónní zabarvení zůstává, ale celoplošné animované vločky jsou vypnuté.
- **Hero:** kompaktnější nadpis a dvě odlišně funkční akce (Otevřít Cinema / Detail filmu) pevně mimo řadu aplikací. Pokud chybí širokoúhlý fanart, zobrazuje se ostrý plakát správného titulu; aplikace se pokusí načíst také fanart z detailu Cinemeta.
- **Filmové karty:** primárně plakát přímo ze záznamu Cinemeta, náhradně plakát podle IMDb ID. Zpožděné požadavky nesmí přepsat obrázek jiné karty; ověřuje se generace, IMDb ID i aktuální obsah slotu.
- **Nový výběr:** textový nefunkční hint nahrazen skutečným tlačítkem obsluhovaným i dálkovým ovladačem. Obměna doporučení funguje také v horním menu.
- **Aplikace:** originálně ilustrované hravější ikony a oficiální PS5 wordmark z Wikimedia Commons, s textovou zálohou pro případ nedostupnosti zdroje.
- **Odstraněno:** nepoužívaná spodní navigační legenda a další dekorace bez skutečné akce.
- Zachováno: Nymind Cinema, Nymind LIVE, TizenTube, Rádia, PS5, přepínání filmů a IMDb odkazy, RED = Domů, GREEN = Přepínání aplikací, BLUE = Moduly.
- **Kontroly:** JavaScript syntax, statické důležité vazby, Chromium Full HD náhled. Funkčnost přímo na Samsung Tizen 3 zbývá potvrdit.
- **Rollback:** oficiální `v6.1.0` zůstává dostupné.

---
## v6.1.0 — 1. prosince 2026

- **Nové horní menu:** velká svislá lišta nalevo je odstraněna. Navigace Domů, Hledat, Aplikace a PS5 je nově v kompaktní liště vedle loga.
- **Čtyři funkční ukazatele:** tečky vpravo odpovídají přesně čtyřem doporučeným filmům a seriálům. Lze je ovládat šipkami, OK i kliknutím.
- **Dynamické filmové pozadí:** při novém výběru se automaticky načte Full HD fanart prvního doporučeného titulu; výběr jiného titulku přepne nadpis, popis, tečku i pozadí. Při výpadku internetu se použije neutrální tmavé pozadí místo nesouvisejícího filmu.
- **Žluté tlačítko:** na domovské obrazovce je bez funkce. Ruční přepínání motivů je odstraněno, automatické sezónní změny vzhledu zůstávají.
- Zachováno: **Nymind Cinema**, Nymind LIVE, TizenTube, Rádia, PS5, RED = Domů, GREEN = Přepínání aplikací, BLUE = Moduly, obnova doporučení z Cinemeta a přímé otevírání konkrétních titulů v Cinema.
- **Ověření:** GitHub Actions kontrola inline JavaScriptu a Full HD render; reálné chování na Samsung Tizen 3 je nutné ověřit na televizi.
- **Rollback:** předchozí stabilní vydání `v6.0.0` zůstává dostupné na GitHubu.

