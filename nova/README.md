# Nymind OS NOVA — Visual Preview 0.1

**Samostatný grafický test**, neaktualizuje hlavní Nymind OS 6.4.0 ani moduly Cinema, LIVE a TizenTube.

## Instalace na Samsung TV / TizenBrew

Ve správci modulů přidej tuto GitHub adresu:

```
romangazdik-web/nyminds-tv@nova-visual-preview
```

Na televizi se zobrazí jako **Nymind NOVA • TEST**. Současný `romangazdik-web/nyminds-tv` nech nainstalovaný a neměň automatické spouštění.

## Co funguje

- Pohyb šipkami vlevo/vpravo (také nahoru/dolů) mezi šesti kartami
- OK na Cinema, Živá TV nebo TizenTube zkusí spustit příslušný již nainstalovaný modul přes stejné rozhraní TizenBrew, které používá hlavní Nymind OS
- Zvětšení karty při focusu, zejména černé / tmavě šedé Živé TV s jemným světelným odleskem
- Hodiny, aktualizace měřítka na rozlišení TV
- Zpět vrací výběr na první kartu

## Co je jen grafický návrh

- Hero „Přehrát film“ a „Detail filmu“
- Horní navigace
- Pravý panel rádia a sportu (žádné simulované živé skladby ani vymyšlené zápasy)
- Rádia, PS5 a Moduly (tyto tři dlaždice zatím ukazují pouze zprávu)
- Spodní čtyři doporučené karty

Filmové obrázky se načítají z MetaHub; při jejich nedostupnosti zůstane tmavá grafická záloha. Na fyzickém Samsung Tizen 3 zatím nebylo chování ověřeno.

## Aktualizace a návrat

Test je ve větvi `nova-visual-preview`, nikoliv v `main`. GitHub Actions kontroluje syntaxi a tvoří dva testovací Full HD snímky v artefaktech. Nemá žádnou automatickou release/tag akci a purge se provádí **pouze pro tuto větev**.

Pro návrat stačí spustit stávající **Nymind OS 6.4.0**, případně odebrat testovací modul. Vydání stabilní verze ani jiné aplikace nejsou změněné.
