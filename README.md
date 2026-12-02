# LIFTEX PRO – neoficiální prezentační ukázka

Český statický web s katalogem šesti ověřených kategorií, interaktivním schématem nůžkové plošiny, přehledem referenčních galerií a ukázkou poptávkového formuláře.

## Sestavení a spuštění

Vyžaduje Python 3.10 nebo novější. Sestavení nemá balíčkové závislosti.

```sh
python3 build.py
python3 -m http.server 3000 --directory dist
```

Otevřete `http://localhost:3000/`. Skript `build.py` generuje samostatné HTML stránky. Texty katalogu jsou v `catalog.py`. Složka `assets` obsahuje CSS, JavaScript, písmo a optimalizované obrázky. Relativní odkazy fungují v kořeni hostingu i pod `/liftexredesign/`.

## Podklady a ověření

- [Oficiální úvod](https://www.liftex.cz/) a [přehled referencí](https://www.liftex.cz/reference) sloužily k ověření nabídky. Detail každého produktu odkazuje na odpovídající oficiální zdroj.
- [Historie a služby](https://www.liftex.cz/o-nas/s/) dokládají ostravské výrobní zázemí, historii, trhy a projektové, konstrukční, výrobní a montážní práce.
- [Oficiální kontakt](https://www.liftex.cz/kontakt/s) dokládá adresu, telefonní čísla a zveřejněný obchodní e-mail.
- [Protokol zkoušky](https://www.liftex.cz/data/uploads/file/sroub.pdf) je dostupný ke stažení jako místní kopie původního PDF. Samostatná oficiální stránka Dokumenty při kontrole neobsahovala seznam souborů.
- Úvod uváděl maximálně 5 000 kg, detail nůžkových plošin 8 000 kg. Horní limit zůstává vynechán do vyjasnění s výrobcem. Rok 1999 označuje začátek odborné praxe budoucích jednatelů. Samostatný krok předání není na oficiálním webu dostatečně popsaný.
- Původní web sdružuje produktové informace v sekci referencí a zobrazuje řadu rozsáhlých fotogalerií. Redesign přidává samostatný katalog, výraznou poptávkovou výzvu, strukturované tabulky, kompaktní mobilní menu a dostupnější ovládání klávesnicí. Demo používá popisná metadata a `noindex`.
- Fotografie pocházejí z oficiálních galerií LIFTEX PRO. Zadavatel potvrdil souhlas s použitím ve veřejném demu. Soubor `photos.json` eviduje původní adresu, popis a rozměry náhledu každého snímku. Úvodní snímek je první fotografie z galerie nůžkových plošin. Snímky jsou uložené v optimalizovaném formátu WebP a bez metadat. V záhlaví a zápatí je použito původní firemní logo. Zdroj loga je `https://www.liftex.cz/templates/frontend/images/logo.png`. Galerie jsou uspořádané podle oborů. Názvy zakázek, klienti a místa se uvádějí pouze se zdrojovým potvrzením.
- Písmo [Manrope](https://github.com/google/fonts/tree/main/ofl/manrope) je uloženo lokálně ve formátu WOFF2. Licence je v `assets/OFL.txt`.

## GitHub Pages

Zdrojový kód je v repozitáři [jhozmik-gif/liftexredesign](https://github.com/jhozmik-gif/liftexredesign).

1. V **Settings → Pages → Build and deployment → Source** vyberte **GitHub Actions**.
2. V záložce **Actions** spusťte workflow **GitHub Pages** příkazem **Run workflow**. Další změny na větvi `main` jej spustí automaticky.
3. Po úspěšném běhu otevřete veřejnou adresu z výstupu kroku deploy. Zkontrolujte všechny trasy a ovládací prvky v anonymním okně na desktopu i mobilu.

## Budoucí ostrý provoz

Formulář ověřuje pouze smyšlené zadání v paměti stránky. Pole nemají atributy `name`, formulář neposílá žádný požadavek a příloha je simulována samostatným tlačítkem bez voliče souboru. Do ostrého provozu bude potřeba doplnit serverový HTTPS endpoint, serverovou validaci, omezení četnosti, schválenou informaci o zpracování údajů, omezenou dobu uchování a bezpečné úložiště příloh s kontrolou typu, velikosti a obsahu. Po schválení ostré verze je také potřeba potvrdit rozsah oprávnění k použití loga, fotografií a projektových podkladů pro ostrý web.
