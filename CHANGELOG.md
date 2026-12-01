# Nymind OS – CHANGELOG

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

