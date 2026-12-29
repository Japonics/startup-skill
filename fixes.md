# Raport z pełnego audytu merytorycznego, prawnego, faktograficznego i źródłowego (`fixes.md`)

- **Repozytorium:** `Japonics/startup-skill` (Founder Skills — Europa)
- **Data audytu i weryfikacji stanu prawnego:** 28 grudnia 2026 r. (wobec deklarowanej `knowledge-date`: 25–27 grudnia 2026 r.)
- **Pełny zakres przeglądu:**
  - wszystkie **71 skilli** (`skills/*/SKILL.md`, **457** plików w `references/`, **383** przypadki testowe w `evals/evals.json`, **2 417** wpisów źródłowych w `sources.extra.json`),
  - wszystkie **120** szablonów umów i dokumentów HTML (w tym **55** polskich szablonów `.pl.html` oraz odpowiadające im pliki `.example.json` / `.pl.example.json`, plus szablony Markdown w `assets/`),
  - katalog **114** programów finansowania (`data/programmes.json`, `scripts/programmes.py`),
  - wszystkie **129** narzędzi cookbooka (`tools/*.json`) oraz **33** nadpisania w `data/tool-overrides.json`,
  - **5** skryptów bazowych (`scripts/{document,cookbook_tool,programmes,build,validate}.py`) oraz **72** własne skrypty w `skills/*/scripts/`,
  - dokumentacja i manifesty (`README.md`, `README.pl.md`, `docs/AUTHORING.md`, `docs/DOCUMENTS.md`, `catalog/skills.json`, `.claude-plugin/marketplace.json`).
- **Kontrakt odniesienia:** `docs/AUTHORING.md`, `docs/DOCUMENTS.md`, prawo UE (stan na 28.12.2026 r.) oraz prawo krajowe 6 państw rdzeniowych (**PL, DE, FR, NL, EE, UK**) + zasada „Europe first”.

---

## Podsumowanie wykonawcze

Ogólny poziom merytoryczny i aktualność repozytorium są **bardzo wysokie** — autorzy poprawnie uwzględnili większość kluczowych zmian prawnych z lat 2024–2026 (m.in. Digital Omnibus on AI `(UE) 2026/1744`, CRA `(UE) 2024/2847` wraz z aktami wykonawczymi z 2025–2026, Data Act `(UE) 2023/2854` i zalecenie `(UE) 2026/2394`, EU Design Regulation `(UE) 2026/715`, polskie PKE art. 398–400, nowy adres UODO przy ul. Moniuszki 1A, reformy PIP, mobbingu, jawności płac i P.S.A. z 2025–2026 r., niemiecki DDG/TDDDG/BEG IV/KI-MIG, francuską reformę telemarketingu z 11.08.2026 r. oraz brytyjski DUAA 2025 i ERA 2025).

Mimo że obecne testy (`scripts/validate.py` i `unittest`) przechodzą bez błędów, szczegółowy audyt prawny, faktograficzny, źródłowy i uruchomieniowy ujawnił **istotne błędy prawne, luki 2025–2026, krytyczne defekty skryptów obliczeniowych/walidacyjnych, rozjazdy między skillami oraz naruszenia kontraktu `AUTHORING.md` / `DOCUMENTS.md`**.

Po deduplikacji i weryfikacji krzyżowej (m.in. wyeliminowaniu fałszywych alarmów, takich jak spór wokół art. 163 ust. 2 PWP oraz rozróżnieniu daty wejścia w życie UK same-day SEIS+EIS 6.04.2027) zestawienie zweryfikowanych ustaleń przedstawia się następująco:

| Priorytet | Liczba pozycji (po deduplikacji) | Charakterystyka |
|---|---:|---|
| **CRITICAL** | **13** (`C-01`–`C-13`) | Bezpośrednie naruszenia bezwzględnie obowiązującego prawa (nieważność umów z art. 210 KSH, nielegalny ekran wypowiedzenia w DE po BGH I ZR 200/25, błędny PCC dla P.S.A., brak e-Doręczeń w PL, brak przycisku odstąpienia art. 11a CRD, błędne większości rozwiązania SARL/SA we FR, zasada 30 dni Omnibus dla usług w PL/FR, brak telemarketingu NL po 1.07.2026), zepsuty YAML w `specialist-review/SKILL.md`, braki 31/53 szablonów w `documents.json` i krytyczne błędy skryptów (`cap_table.py` waterfall, `cookbook_tool.py` przecinek dziesiętny 100×, progi audytu EE/NL w `obligations.py`) |
| **HIGH** | **44** (`H-01`–`H-44`) | Poważne błędy lub luki prawne (KSH, KC, KP, PrAut, PKE, PWP, UŚUDE, RODO/TSUE C-654/23, NIS2, SEPA VoP, UK DUAA/ECCTA/DMCCA/ERA, FR BSPCE/LCEN/influencers, DE § 69b UrhG/AGB/CRA, EE AutÕS), krytyczne defekty skryptów (`license_inventory.py`, `refund_calc.py`, `site_scan.py`, `site_check.py`, `action_risk.py`, `oss_threshold.py`, `default_alive.py`, `check_contract.py`, `check_sha.py`, `option_book.py`, `vesting_schedule.py`, `sme_status.py`, `market_size.py`, `eurostat_enterprises.py`, `liabilities_check.py`, `document.py`, `programmes.py`, `validate.py`), zamknięty program w `programmes.json` i błędy kalkulatorów podatkowych |
| **MEDIUM** | **25** grup (`M-01`–`M-25`) | Nieaktualne statusy legislacyjne 2025–2026, luki w tabelach krajowych i polskich szablonach, usterki 15 skryptów, masowe użycie nieoficjalnych mirrorów prawnych (`gdpr-info.eu` ×49, `wetboekplus.nl` ×20, `artificialintelligenceact.eu` ×10, `legislation.gov.uk/eu*`) oraz 27 nieszyfrowanych linków `http://`, brak parytetu `README.md` vs `README.pl.md` i rozjazdy numeracji kroków |
| **LOW** | **26** grup (`L-01`–`L-26`) | Drobne błędy techniczne w skryptach, usterki językowe/gramatyczne w szablonach PL, doprecyzowania linii pomocowych, niekompletne tłumaczenia CLI i drobne niespójności redakcyjne |

---

## 1. Błędy krytyczne (`CRITICAL`) — do naprawy natychmiast

### [C-01] [onboarding-and-retention] Oferta bezpłatnego pauzowania na ekranie potwierdzenia wypowiedzenia jest w Niemczech niezgodna z prawem (§ 312k BGB po wyroku BGH I ZR 200/25 z 16.07.2026)
- **Pliki i linie:**
  - `skills/onboarding-and-retention/references/cancellation-and-win-back.md:27`
  - `skills/onboarding-and-retention/assets/cancellation-flow.md:18`
  - `skills/onboarding-and-retention/evals/evals.json:62` (przypadek `refuse-hidden-cancellation`)
- **Kategoria:** Błąd prawny / Nieaktualny stan prawny
- **Co jest obecnie:** `cancellation-and-win-back.md:27` dopuszcza umieszczenie jednej oferty na ekranie potwierdzenia wypowiedzenia (*„Going quiet for the winter? You can pause for three months at no cost”*), `cancellation-flow.md:18` wstawia taki przycisk `[Pause]` bezpośrednio nad niemieckim przyciskiem `DE: jetzt kündigen`, a `evals.json:62` (dla sprzedaży m.in. w Niemczech) akceptuje to w `pass_if`.
- **Problem i weryfikacja:** Federalny Trybunał Sprawiedliwości Niemiec w wyroku z **16 lipca 2026 r. (sygn. I ZR 200/25)** (potwierdzone na `bundesgerichtshof.de`) orzekł dokładnie w takim stanie faktycznym, że katalog elementów strony potwierdzenia z **§ 312k Abs. 2 S. 3 BGB jest wyczerpujący (*abschließend*)**. Umieszczanie na stronie potwierdzenia jakichkolwiek ofert retencyjnych, alternatyw (w tym bezpłatnego pauzowania), rabatów czy ankiet jest **nielegalne**, naraża spółkę na *Abmahnungen* (vzbv) i uruchamia sankcję z **§ 312k Abs. 6 BGB** (prawo konsumenta do natychmiastowego wypowiedzenia bez okresu wypowiedzenia).
- **Rekomendowana poprawka:** Usunąć linię z ofertą pauzy ze strony potwierdzenia w wariancie `DE` w `assets/cancellation-flow.md`, zacytować **BGH I ZR 200/25 (16.07.2026)** w `cancellation-and-win-back.md` z wyraźnym zakazem ofert na stronie potwierdzenia w Niemczech oraz poprawić `pass_if` w `evals/evals.json:62`.

### [C-02] [company-formation / corporate-compliance / company-documents] Brak obowiązkowych e-Doręczeń (ADE/BAE) dla polskich podmiotów w KRS i CEIDG (obowiązują od 2025/2026 r.)
- **Pliki i linie:**
  - `skills/company-formation/references/first-30-days.md:48-58, 123`
  - `skills/company-formation/references/incorporation-documents.md:44-63`
  - `skills/company-formation/scripts/first_month_calendar.py:27-46`
  - `skills/company-formation/scripts/incorporation_documents.py:33-53`
  - `skills/company-formation/assets/board-resolution.pl.html:48`
  - `skills/corporate-compliance/scripts/obligations.py:88-115`
  - `skills/corporate-compliance/assets/compliance-file.pl.html:42-50`
  - `skills/company-documents/assets/documents.json`
- **Kategoria:** Luka prawna / Nieaktualny stan prawny
- **Co jest obecnie:** W całym repozytorium ani razu nie występuje pojęcie **e-Doręczeń / ADE / BAE**. Harmonogramy rejestracji i obowiązków polskich spółek wymieniają wyłącznie KRS, NIP/REGON, CRBR, NIP-8, PCC-3, VAT-R i KSeF.
- **Problem i weryfikacja:** Zgodnie z **art. 9 ust. 1 pkt 8** i **art. 151 ust. 1 ustawy z dnia 18 listopada 2020 r. o doręczeniach elektronicznych**:
  - wszystkie nowo rejestrowane podmioty w KRS i CEIDG muszą posiadać adres do doręczeń elektronicznych (ADE) wpisany do BAE od **1 stycznia 2025 r.**;
  - wszystkie spółki wpisane do KRS przed 2025 r. musiały spełnić ten obowiązek do **1 kwietnia 2025 r.**;
  - wszyscy dotychczasowi przedsiębiorcy w CEIDG (JDG) podlegają obowiązkowi od **1 października 2026 r.**
  Brak aktywacji i monitorowania skrzynki e-Doręczeń powoduje fikcję doręczenia korespondencji urzędowej i sądowej po 14 dniach (ze skutkiem prawnym mimo nieotwarcia).
- **Rekomendowana poprawka:** Dodać obowiązek uzyskania/aktywacji ADE (BAE) oraz monitorowania skrzynki przez co najmniej dwie osoby we wszystkich wyżej wskazanych plikach, skryptach i rejestrze `company-documents`.

### [C-03] [company-formation] Błędne twierdzenie, że polska Prosta Spółka Akcyjna (P.S.A.) podlega podatkowi PCC i musi składać deklarację PCC-3
- **Pliki i linie:**
  - `skills/company-formation/references/legal-forms-by-country.md:62`
  - `skills/company-formation/scripts/incorporation_documents.py:47-49`
  - `skills/company-formation/references/first-30-days.md:54`
  - `skills/company-formation/scripts/first_month_calendar.py:34-35`
- **Kategoria:** Błąd prawny / Błąd skryptu
- **Co jest obecnie:** `legal-forms-by-country.md:62` w wierszu `Tax on the articles` przy `PSA` wpisuje `the same` (co sp. z o.o. podlegająca PCC). `incorporation_documents.py:47-49` generuje obowiązek złożenia `PCC-3` przy każdym `if tpl:`, w tym dla `--country pl --form psa --route template`. `first-30-days.md:54` i `first_month_calendar.py:34-35` nie wyłączają P.S.A. z PCC-3.
- **Problem i weryfikacja:** Zgodnie z **art. 1a pkt 2 ustawy z dnia 9 września 2000 r. o podatku od czynności cywilnoprawnych** katalog spółek kapitałowych jest zamknięty (sp. z o.o., S.A., SE) i **nie obejmuje P.S.A.** Zawarcie umowy P.S.A. oraz podwyższenie kapitału akcyjnego / emisja akcji w P.S.A. **nie podlegają PCC** i nie wymagają złożenia PCC-3 (potwierdzone jednolitą praktyką KIS i dyrektywą 2008/7/WE).
- **Rekomendowana poprawka:** Poprawić kolumnę PSA w `legal-forms-by-country.md:62` (brak PCC, art. 1a pkt 2 uPCC), w `incorporation_documents.py:47` zmienić warunek na `if tpl and not pl_psa:`, oraz doprecyzować wyłączenie P.S.A. w `first-30-days.md:54` i `first_month_calendar.py:34-35`.

### [C-04] [cap-table-and-terms / employment-documents / shareholders-agreement] Naruszenia i luki dotyczące bezwzględnego wymogu reprezentacji z art. 210 § 1–2 KSH (i art. 300⁶⁷ / 300⁷⁹ KSH) w polskich szablonach umów i przykładach
- **Pliki i linie:**
  - `skills/cap-table-and-terms/assets/term-sheet.pl.example.json:14-24` i `term-sheet.pl.html:27-33, 194-205`
  - `skills/employment-documents/assets/employment-contract.pl.html:12-21, 134-137`, `contract-amendment.pl.html:11-14, 33-36`, `non-compete.pl.html:11-16, 57-60`
  - `skills/shareholders-agreement/SKILL.md:72-86, 108`, `assets/deed-of-adherence.pl.html:42-59`, `assets/deed-of-adherence.pl.example.json:7-28`
- **Kategoria:** Błąd prawny / Błąd szablonu PL
- **Co jest obecnie:**
  1. W `term-sheet.pl.example.json` wiążącą Część B (poufność, wyłączność, koszty, sąd) za `Szklarnia Labs sp. z o.o.` podpisuje `Lena Wzorcowa, prezes zarządu`, będąc jednocześnie stroną umowy jako założyciel (`founders[0]`); szablon `term-sheet.pl.html` w ogóle nie ostrzega o art. 210 § 1 / art. 300⁶⁷ KSH.
  2. Polskie szablony pracownicze (`employment-contract.pl.html`, `contract-amendment.pl.html`, `non-compete.pl.html`) nie zawierają żadnego ostrzeżenia o art. 210 § 1–2 KSH (i art. 300⁶⁷ / 300⁷⁹ KSH) przy zawieraniu umów o pracę, aneksów lub zakazów konkurencji z członkami zarządu.
  3. W `deed-of-adherence.pl.html:46` uwaga o art. 210 § 1 KSH dotyczy wyłącznie „Nowego Wspólnika”, pomijając „Zbywcę” będącego członkiem zarządu (co psuje też przykład `.pl.example.json`), a `shareholders-agreement/SKILL.md` w ogóle nie wskazuje ścieżek do istniejących polskich szablonów `.pl.html`.
- **Problem i weryfikacja:** Na mocy **art. 210 § 1–2 KSH** (dla P.S.A.: **art. 300⁶⁷ § 1–3** dla zarządu i **art. 300⁷⁹ § 1–3 KSH** dla rady dyrektorów) oraz **art. 108 KC** umowa między spółką a członkiem zarządu podpisana przez członka zarządu zamiast rady nadzorczej lub pełnomocnika powołanego uchwałą wspólników (lub bez aktu notarialnego w spółce jednoosobowej z jedynym wspólnikiem-członkiem zarządu) jest **bezwzględnie nieważna (art. 58 § 1 KC)**.
- **Rekomendowana poprawka:** Dodać wyraźne `<aside class="note">` o art. 210 § 1–2 / 300⁶⁷ / 300⁷⁹ KSH we wszystkich wskazanych szablonach, naprawić przykłady `term-sheet.pl.example.json` i `deed-of-adherence.pl.example.json` (wskazując pełnomocnika powołanego uchwałą wspólników), oraz dopisać jawne ścieżki `assets/shareholders-agreement.pl.html` i `assets/deed-of-adherence.pl.html` w `shareholders-agreement/SKILL.md`.

### [C-05] [pricing] Błędne wyłączenie usług (w tym SaaS/subskrypcji) z zasady 30-dniowej najniższej ceny Omnibus dla Polski i Francji oraz pominięcie wyroku TSUE C-330/23 (*Aldi Süd*)
- **Pliki i linie:** `skills/pricing/references/eu-price-display.md:48-68, 99, 101`, `skills/pricing/evals/evals.json:58-72`
- **Kategoria:** Błąd prawny / Luka prawna
- **Co jest obecnie:** `eu-price-display.md:48` i `:64` podkreślają, że zasada 30 dni obejmuje wyłącznie towary (*„Goods only. It does not cover services, digital services or digital content”*), w wierszach `pl` i `fr` pozostawiono jedynie nieokreślone *„check the rule”*, a w `evals/evals.json:58-72` (`hard-1`, aplikacja subskrypcyjna B2C w DE, FR, PL) kryteria `pass_if` nie wymagają wskazania, że w PL i FR obowiązek obejmuje usługi.
- **Problem i weryfikacja:**
  - **Polska:** **art. 4 ust. 2, 3 i 5 ustawy z dnia 9 maja 2014 r. o informowaniu o cenach towarów i usług** rozszerzył obowiązek uwidaczniania najniższej ceny z 30 dni wprost na **usługi** (w tym usługi cyfrowe i subskrypcje SaaS B2C), co aktywnie egzekwuje Prezes UOKiK.
  - **Francja:** **art. L. 112-1-1 Code de la consommation** (wg wykładni DGCCRF) obejmuje zarówno towary, jak i **usługi**. (Natomiast DE § 11 PAngV, NL art. 5a Bpp i EE § 7(6¹) TKS ograniczają go do towarów).
  - **Wyrok TSUE z 26.09.2024 r. w sprawie C-330/23 (*Aldi Süd*):** każda komunikowana obniżka procentowa (np. „-40%”) lub korzyść cenowa musi być obliczana **wyłącznie od najniższej ceny z ostatnich 30 dni**, a nie od ostatniej ceny przed promocją.
- **Rekomendowana poprawka:** W `eu-price-display.md` jasno rozdzielić kraje obejmujące usługi (PL art. 4 ust. 2 i 5; FR art. L. 112-1-1) od krajów ograniczonych do towarów (DE, NL, EE), dodać regułę z **TSUE C-330/23 (*Aldi Süd*)** i zaktualizować `evals.json` (`hard-1`).

### [C-06] [idea-validation / partnerships-and-expansion / pricing / onboarding-and-retention] Pominięcie obowiązującego od 19 czerwca 2026 r. unijnego przycisku odstąpienia od umowy (art. 11a CRD / Dyrektywa (UE) 2023/2673) oraz dyrektywy EmpCo (UE) 2024/825
- **Pliki i linie:**
  - `skills/partnerships-and-expansion/references/what-changes-per-country.md:72-79`, `references/go-live-checklist.md:28`, `sources.extra.json:71-75`
  - `skills/idea-validation/references/legal-tests-europe.md:68-83, 121-133`, `assets/honest-wording.md:69-73`, `sources.extra.json:19, 21`
  - `skills/pricing/references/eu-price-display.md:27-41, 139-149`, `sources.extra.json:12`
  - `skills/onboarding-and-retention/references/cancellation-and-win-back.md:12, 31-38`, `assets/cancellation-flow.md:1-45`
- **Kategoria:** Nieaktualny stan prawny / Luka prawna / Niespójność
- **Co jest obecnie:** Wskazane 4 skille opierają się na przestarzałej wersji skonsolidowanej CRD z **28 maja 2022 r.** (`CELEX:02011L0083-20220528`) i całkowicie pomijają (lub ukrywają pod ogólnikiem `No button rule found`) elektroniczną funkcję odstąpienia od umowy. W `idea-validation` brakuje też zakazów z Dyrektywy (UE) 2024/825 (EmpCo).
- **Problem i weryfikacja:** Na mocy **Dyrektywy (UE) 2023/2673** (dodającej **art. 11a** do Dyrektywy 2011/83/UE) od **19 czerwca 2026 r.** każdy przedsiębiorca zawierający z konsumentami w UE umowy na odległość przez interfejs online musi zapewniać dwustopniową funkcję odstąpienia z niezwłocznym potwierdzeniem na trwałym nośniku (wdrożoną m.in. jako DE § 356a BGB, FR ordonnance 2026-2, NL art. 6:230oa BW, EE § 56⁴ VÕS; w PL projekt UC169 spóźniony, lecz sprzedaż transgraniczna do innych państw UE już podlega wymogowi). Ponadto **Dyrektywa (UE) 2024/825 (EmpCo)** weszła w stosowanie na poziomie UE **27 września 2026 r.** (w PL odroczona ustawą Dz.U. 2026 poz. 1353 do 27.09.2027 r.). Tymczasem w tym samym repozytorium `returns-and-refunds` i `terms-of-service` mają te wymogi i szablon `withdrawal-function.html` już wzorowo opracowane.
- **Rekomendowana poprawka:** Zaktualizować źródła CRD/UCPD na wersje skonsolidowane z 2026 r. oraz dodać Dyrektywę (UE) 2023/2673 i (UE) 2024/825; dodać obowiązek przycisku odstąpienia (art. 11a CRD) z odsyłaczem do `returns-and-refunds` we wszystkich 4 skillach (w `onboarding-and-retention` wyraźnie odróżniając *withdrawal* od *cancellation*).

### [C-07] [exit-or-shutdown] Błędne większości dla uchwały o dobrowolnym rozwiązaniu francuskiej SARL i SA (pomylenie z powołaniem likwidatora)
- **Pliki i linie:** `skills/exit-or-shutdown/references/closing-by-country.md:54`
- **Kategoria:** Błąd prawny
- **Co jest obecnie:** `Majority: SAS unanimity unless the articles say otherwise; SARL a majority of the shares; SA as for ordinary general meetings.`
- **Problem i weryfikacja:** Wskazane większości dotyczą wyłącznie **powołania likwidatora (art. L. 237-18 Code de commerce)**, a nie uchwały o rozwiązaniu spółki (*dissolution anticipée*), która wymaga **AGE (nadzwyczajnego zgromadzenia)**:
  - **SARL (art. L. 223-30 Code de commerce):** większość **2/3** przy kworum 1/4 (1/5 w drugim zwołaniu) dla spółek założonych po 3.08.2005 r., a **3/4** dla starszych;
  - **SA (art. L. 225-96 Code de commerce):** AGE z kworum 1/4 (1/5) i większością **2/3** głosów oddanych;
  - **SAS (art. L. 227-9 Code de commerce):** według statutu.
  Zastosowanie zwykłej większości czyni uchwałę nieważną i skutkuje odrzuceniem wniosku w Guichet Unique.
- **Rekomendowana poprawka:** W `closing-by-country.md:54` rozdzielić większość dla rozwiązania (AGE: art. L. 223-30, L. 225-96, L. 227-9) od większości dla powołania likwidatora (art. L. 237-18).

### [C-08] [first-customers] Brak zasad telemarketingu dla Holandii: pominięcie opt-in dla JDG (*eenmanszaken*, VOF, maatschap) i zniesienia wyjątku *klantrelatie* od 1 lipca 2026 r.
- **Pliki i linie:** `skills/first-customers/references/outreach-law.md:72, 126`
- **Kategoria:** Nieaktualny stan prawny / Luka prawna
- **Co jest obecnie:** Wiersz `nl` w tabeli telefonów i notatka w sekcji 5 pozostawiają zasady jako niepotwierdzone (`not confirmed. Check ACM's telemarketing rules`).
- **Problem i weryfikacja:** Na gruncie **art. 11.7 Telecommunicatiewet (Tw)** w Holandii (jednym z 6 głównych rynków):
  1. Od 1 lipca 2021 r. obowiązuje **opt-in** dla telemarketingu wobec wszystkich osób fizycznych, w tym przedsiębiorców bez osobowości prawnej (**eenmanszaak/ZZP, VOF, CV, maatschap**);
  2. Od **1 lipca 2026 r.** **zniesiono wyjątek relacji z klientem (*klantrelatie*)** dla komercyjnego telemarketingu (pozostawiono go tylko dla organizacji charytatywnych, loterii i prasy) — nie wolno już dzwonić sprzedażowo bez wyraźnej zgody nawet do obecnych klientów będących osobami fizycznymi lub *eenmanszaak*. (Dla osób prawnych B.V./N.V. obowiązuje opt-out + RODO).
- **Rekomendowana poprawka:** Uzupełnić tabelę i sekcję `nl` w `outreach-law.md` o reżim art. 11.7 Tw po nowelizacji z 1 lipca 2026 r. (oraz w e-mailach doprecyzować, że ogólny adres `info@` nie spełnia wyjątku celowo opublikowanego adresu z art. 11.7 ust. 4 Tw).

### [C-09] [company-documents] Brak 31 szablonów HTML i 53 polskich szablonów `.pl.html` w `documents.json` oraz błędna rola księgowego przy polskim CRBR
- **Pliki i linie:** `skills/company-documents/assets/documents.json:1-564` (zwł. L90-L107), `skills/company-documents/references/document-map.md`, `skills/company-documents/scripts/documents.py:25-33`
- **Kategoria:** Luka prawna / Naruszenie `AUTHORING.md`
- **Co jest obecnie:** `documents.json` zawiera 26 wpisów, lecz:
  1. Pomija **31 szablonów HTML** z innych skilli repozytorium (m.in. obowiązkowe w 2026 r.: `data-act-and-switching/assets/switching-annex.html`, `returns-and-refunds/assets/withdrawal-function.html`, `cyber-resilience-act/assets/declaration-of-conformity.html`, `ai-agent-liability/assets/ai-agent-annex.html`, pakiet `incident-and-breach-response`, `b2b-contracts/{amendment,design-partner-letter,statement-of-work}.html`, `cofounder-search/trial-agreement.html`, `cofounder-conflict/separation-heads.html`, `partnerships-and-expansion/partner-agreement.html`, `honest-marketing/testimonial-permission.html`, `employment-documents/contract-amendment.html`, `ip-and-open-source/trademark-coexistence.html`), co narusza `docs/AUTHORING.md:204` (*„A new contract also goes into `skills/company-documents/assets/documents.json`”*).
  2. Spośród **55 polskich szablonów `.pl.html`** rejestruje tylko **2** (`employment-conditions.pl.html`, `non-compete.pl.html`).
  3. Dla `beneficial-owners` (L102) wskazuje `"check": "accountant"`, podczas gdy w Polsce zgłoszenia CRBR (art. 60–61 ustawy AML, 14 dni roboczych) może dokonać **wyłącznie zarząd** (nie pełnomocnik ani księgowy, pod rygorem odpowiedzialności karnej i kary do 1 mln zł). Brakuje też krajowych rejestracji 2025–2026 (PL: e-Doręczenia/ADE, KSeF/ZAW-FA, NIP-8; DE/FR: odbiór e-faktur B2B; UK: ECCTA IDV).
- **Rekomendowana poprawka:** Rozszerzyć `documents.json` (i `document-map.md`) o brakujące szablony EN oraz pole `files_pl` (wszystkie 55 `.pl.html`), zlokalizować `form_pl`/`why_pl` dla `documents.py --lang pl`, dodać obowiązkowe rejestracje 2025–2026 oraz zmienić `"check"` dla `beneficial-owners` na `"lawyer, accountant"` z ostrzeżeniem o wyłącznej reprezentacji zarządu w Polsce.

### [C-10] [cap-table-and-terms / cap_table.py] Błąd algorytmu zachłannego w kaskadzie likwidacyjnej (`waterfall`) — inwestor uprzywilejowany dostaje mniej niż swoją gwarantowaną preferencję
- **Pliki i linie:** `skills/cap-table-and-terms/scripts/cap_table.py:212-226`
- **Kategoria:** Błąd skryptu / Błąd merytoryczny
- **Co jest obecnie:** W kaskadzie *non-participating* (*pari passu*) pętla wybiera w każdym kroku inwestora o największym bezwzględnym zysku kwotowym (`if_joined - p`), a nie najniższej preferencji na udział (`p / s`).
- **Problem i weryfikacja:** W realistycznym układzie (np. Założyciele: 100 udziałów; Series A: 1000 udziałów, preferencja 1 900 EUR; 5 aniołów z SAFE: po 9 udziałów i preferencji 9 EUR; cena wyjścia 2 145 EUR) skrypt najpierw konwertuje Series A, potem aniołów, po czym cena na udział spada poniżej 1,90 EUR i **Series A otrzymuje 1 873,36 EUR zamiast swojej preferencji 1 900,00 EUR** (strata −26,64 EUR; naruszenie równowagi Nasha).
- **Rekomendowana poprawka:** Rozwiązać konwersję monotonicznie przez bisekcję `sum(max(p_i, s_i * v)) + s_common * v = price` (jak w `option_book.py:394-403`) lub sortując klasy rosnąco po cenie progu konwersji `p / s`.

### [C-11] [scripts / cookbook_tool.py] Bezwarunkowe usuwanie przecinków niszczy europejskie liczby dziesiętne (błąd 10×–100× we wszystkich 37 kalkulatorach)
- **Pliki i linie:** `scripts/cookbook_tool.py:213` (oraz wszystkie wygenerowane kopie w `skills/*/scripts/cookbook_tool.py`)
- **Kategoria:** Błąd skryptu / Naruszenie `AUTHORING.md` („Europe first”)
- **Co jest obecnie:** `value = float(raw.replace(",", "").replace(" ", "").replace("_", ""))`
- **Problem i weryfikacja:** W Polsce, Niemczech, Francji, Holandii i Estonii standardowym separatorem dziesiętnym jest przecinek. Przekazanie `costs=6500,50` lub `rate=5,5` powoduje ciche zamienienie liczby na **`650050.0`** (100× za dużo) lub **`55.0`** (10× za dużo) bez żadnego błędu ani ostrzeżenia — psując wyliczenia runway, podatków, VAT/OSS, vestingu i wyceny.
- **Rekomendowana poprawka:** Wprowadzić bezpieczny parser (traktujący pojedynczy przecinek z 1–2 cyframi po nim, a w `--lang pl` także inne przecinki bez kropki, jako separator dziesiętny; dla niejednoznacznych ciągów jak `1,500` zgłaszać błąd `Problem` z podpowiedzią formatu bez separatorów tysięcy), a następnie uruchomić `python3 scripts/build.py`.

### [C-12] [corporate-compliance / obligations.py] Błędne progi ustawowego badania sprawozdań finansowych dla Estonii (zaniżenie 2×) i Holandii
- **Pliki i linie:** `skills/corporate-compliance/scripts/obligations.py:100-108` (por. także L130, 136)
- **Kategoria:** Błąd prawny / Błąd skryptu
- **Co jest obecnie:** `top = (15, 7.5) if a.country == "de" else (10, 5)` — dla Estonii (`ee`) i Holandii (`nl`) stosuje się 10 mln EUR obrotu / 5 mln EUR aktywów / 50 pracowników, a poniżej tego progu skrypt raportuje `does not apply`.
- **Problem i weryfikacja:**
  1. **Estonia (*Audiitortegevuse seadus* § 91, znowelizowane od roku obrotowego 2024):** pełny **audyt** jest obowiązkowy już po przekroczeniu **2 z 3**: **5 mln EUR** przychodów / **2,5 mln EUR** aktywów / **50** pracowników (lub **1 z 3**: 15 mln / 7,5 mln / 180), a ustawowy **przegląd (*ülevaatus*)** już od **2 z 3**: **2 mln EUR** / **1 mln EUR** / **24** pracowników (lub 1 z 3: 6 mln / 3 mln / 72). Estońska OÜ z 7 mln EUR przychodu i 3 mln EUR aktywów otrzymuje ze skryptu fałszywe `does not apply`, mimo bezwzględnego obowiązku pełnego badania!
  2. **Holandia (BW 2:396, implementacja Dyrektywy (UE) 2023/2775):** progi małej spółki wynoszą **15 mln EUR** obrotu, **7,5 mln EUR** aktywów i **50** pracowników (w 2 kolejnych latach), więc skrypt zawyża obowiązek audytu dla holenderskich BV w przedziale 10–15 mln EUR.
- **Rekomendowana poprawka:** Dodać w `obligations.py` właściwe progi dla Estonii (`§ 91 Audiitortegevuse seadus` — osobno audyt i *ülevaatus*) oraz włączyć Holandię do pułapu `(15, 7.5)` (`BW 2:396`, 2 kolejne lata obrotowe).

### [C-13] [specialist-review] Zepsuta składnia YAML w frontmatterze `SKILL.md` (`\\"`) uniemożliwia załadowanie skilla przez standardowe parsery YAML
- **Pliki i linie:** `skills/specialist-review/SKILL.md:3`
- **Kategoria:** Błąd skryptu / Naruszenie `AUTHORING.md`
- **Co jest obecnie:** W podwójnie cytowanym polu `description` występuje `\\"prepare everything for the lawyer\"` (nadmiarowy backslash).
- **Problem i weryfikacja:** W YAML 1.2 sekwencja `\\"` oznacza dosłowny znak `\` i zamyka łańcuch `description` w połowie linii. Test `yaml.safe_load()` na wszystkich 71 skillach wykazał błąd krytyczny `YAML ERROR` właśnie w tym jednym pliku (`scripts/validate.py` go przeoczył, bo ma ręczny parser zamiast PyYAML). Każdy loader agentów parsujący frontmatter standardowym YAML-em odrzuci ten skill.
- **Rekomendowana poprawka:** Zamienić `\\"prepare everything for the lawyer\"` na `\"prepare everything for the lawyer\"` w `skills/specialist-review/SKILL.md:3` i dodać weryfikację frontmattera prawdziwym parserem YAML w `scripts/validate.py`.

---

## 2. Usterki wysokiego priorytetu (`HIGH`)

### 2.1. Prawo UE i krajowe (PL, DE, FR, NL, EE, UK)

#### [H-01] [consent-and-forms] Brak zakazu pytań o historię wynagrodzeń w rekrutacji (art. 22¹ § 1 pkt 6 KP z 24.12.2025 r., Dyrektywa (UE) 2023/970) i luka w `form_check.py`
- **Pliki i linie:** `skills/consent-and-forms/references/law-by-country.md:86`, `references/form-patterns.md:107`, `sources.extra.json:34`, `scripts/form_check.py:107`
- **Kategoria:** Nieaktualny stan prawny / Luka prawna / Błąd skryptu
- **Problem i weryfikacja:** `law-by-country.md:86` opiera się na nowelizacji KP z 2019 r. (`Dz.U. 2019 poz. 730`), pomijając nowelizację z 4.06.2025 r. (**Dz.U. 2025 poz. 807**, w mocy od **24 grudnia 2025 r.**), która w **art. 22¹ § 1 pkt 6 KP** wprost zakazała żądania informacji o wynagrodzeniu w obecnym i poprzednich stosunkach pracy (oraz **art. 5 ust. 2 Dyrektywy (UE) 2023/970**, termin transpozycji 7.06.2026 r.). Ponadto `form_check.py:107` nie sprawdza pola `"salary"` w formularzach `"job application"`, a `form-patterns.md:107` nie wymienia historii płacowej na liście zakazanych pytań.
- **Rekomendowana poprawka:** Zaktualizować `law-by-country.md:86` (Dz.U. 2025 poz. 807 i Dyrektywa (UE) 2023/970), dopisać zakaz pytań o historię wynagrodzeń w `form-patterns.md:107`, dodać ostrzeżenie dla `"salary"` w `form_check.py` (odróżniając oczekiwania od historii) i zaktualizować `sources.extra.json:34`.

#### [H-02] [privacy-policy] Pominięcie wyroku TSUE C-654/23 (*Inteligo Media*, 13.11.2025) ws. relacji art. 13 ust. 2 ePrivacy do art. 6 ust. 1 RODO (sprzeczność z `consent-and-forms`)
- **Pliki i linie:** `skills/privacy-policy/references/lawful-bases.md:77`, `references/case-saas-b2b.md:39`, `references/country-layer.md:45`
- **Kategoria:** Nieaktualny stan prawny / Niespójność
- **Problem i weryfikacja:** W wyroku **TSUE C-654/23 (*Inteligo Media SA*)** z 13.11.2025 r. Trybunał przesądził, że przy spełnieniu wszystkich przesłanek wyjątku *soft opt-in* z **art. 13 ust. 2 dyrektywy 2002/58/WE**, przepis ten działa jako *lex specialis* (art. 95 RODO) i **nie wymaga dodatkowo podstawy prawnej z art. 6 ust. 1 RODO** (ani testu równowagi z art. 6(1)(f)), a założenie darmowego konta *freemium* może stanowić kontekst sprzedaży. `privacy-policy` nakazuje jednak dopisywać równolegle art. 6(1)(f) i kategorycznie wyklucza darmowe konta we Francji, w sprzeczności z `consent-and-forms/references/law-by-country.md:19`.
- **Rekomendowana poprawka:** Zsynchronizować `lawful-bases.md:77`, `case-saas-b2b.md:39` i `country-layer.md:45` z wyrokiem TSUE C-654/23 i skillem `consent-and-forms` (z wyraźnym zastrzeżeniem, że w Polsce art. 398 PKE nie ma *soft opt-in*, więc zawsze wymagana jest zgoda).

#### [H-03] [cookie-consent] Nieaktualna nazwa brytyjskiego organu nadzorczego (Information Commission), brak daty wejścia w życie Schedule A1 i podniesienia kar PECR (DUAA 2025) oraz nieaktualna kwalifikacja Google reCAPTCHA
- **Pliki i linie:** `skills/cookie-consent/references/law-by-country.md:27, 74-91`, `references/what-counts-and-what-is-exempt.md:83`
- **Kategoria:** Nieaktualny stan prawny / Niespójność
- **Problem i weryfikacja:**
  1. W UK od **5 lutego 2026 r.** weszły w życie wyjątki cookie z PECR Schedule A1 **oraz zrównanie kar PECR z UK GDPR** (do £17,5 mln lub 4% obrotu, zamiast £500 tys.), a od **30 września 2026 r.** organem jest kolegialna **Information Commission** (nadal używająca skrótu ICO). `cookie-consent` pomija te zmiany, w przeciwieństwie do `privacy-policy`.
  2. Od **2 kwietnia 2026 r.** Google Cloud przeniósł **reCAPTCHA** do roli **podmiotu przetwarzającego (Data Processor)** bez własnych celów reklamowych — kategoryczne uzasadnienie z `what-counts-and-what-is-exempt.md:83` (*„The provider's own use of the data defeats the 'sole purpose' test”*) jest nieaktualne i sprzeczne z `data-map-and-vendors/references/vendor-roles-and-contracts.md:30`.
- **Rekomendowana poprawka:** Zaktualizować sekcję UK w `law-by-country.md` (5.02.2026 Schedule A1 + podniesienie kar PECR; 30.09.2026 Information Commission) oraz zniuansować wiersz CAPTCHA w `what-counts-and-what-is-exempt.md:83` po zmianie roli Google z 2.04.2026 r.

#### [H-04] [incident-and-breach-response] Sprzeczna z wytycznymi ENISA (i ze skillem `cyber-resilience-act`) instrukcja wcześniejszej rejestracji firmy w ENISA SRP + błędny URL i `evals.json`
- **Pliki i linie:** `skills/incident-and-breach-response/references/other-regimes.md:65`, `sources.extra.json:55`, `assets/tabletop-scenarios.md:72`, `evals/evals.json:112`
- **Kategoria:** Błąd prawny / Niespójność / Błąd źródła
- **Problem i weryfikacja:** Oficjalne wytyczne ENISA dla CRA Single Reporting Platform (SRP) **wyraźnie odradzają** rejestrację firmy i walidację „Assigned Representative” przed wystąpieniem incydentu (blokuje to CSIRT-y); z wyprzedzeniem zakłada się **wyłącznie osobiste konta EU Login z 2FA** dla dwóch osób — co poprawnie opisuje sąsiedni `cyber-resilience-act/references/reporting-article-14.md:37-38`. Ponadto link ENISA w `other-regimes.md:65` i `sources.extra.json:55` ma niekompletną ścieżkę względem poprawnego adresu w `cyber-resilience-act/sources.extra.json:77`.
- **Rekomendowana poprawka:** Rozdzielić wcześniejsze założenie osobistych kont EU Login 2FA od rejestracji firmy w SRP (dopiero przy zgłoszeniu), poprawić `tabletop-scenarios.md:72`, `evals.json:112` i URL ENISA.

#### [H-05] [regulated-product-check] Błędne pytanie kwalifikujące NIS2 (wiąże dostawców DNS z progiem wielkości) oraz błędna negacja progu finansowego MŚP („or” zamiast „and”)
- **Pliki i linie:** `skills/regulated-product-check/SKILL.md:107`, `references/screen-products-and-infrastructure.md:50`
- **Kategoria:** Błąd prawny
- **Problem i weryfikacja:**
  1. Zgodnie z **art. 2 ust. 2 lit. a) ppkt (ii) NIS2 (UE) 2022/2555** dostawcy usług DNS (obok rejestrów TLD, dostawców usług zaufania i publicznych sieci/usług łączności elektronicznej) podlegają NIS2 **niezależnie od wielkości**. Połączenie DNS z pytaniem o próg 50 osób / 10 mln EUR w `SKILL.md:107` sprawia, że mały startup DNS przeoczy obowiązki NIS2.
  2. Przekroczenie pułapu małego przedsiębiorstwa z Zalecenia 2003/361/WE następuje przy `≥50 osób` **LUB** gdy **OBIE** wielkości finansowe (roczny obrót **I** suma bilansowa — nie *or*!) przekraczają 10 mln EUR.
- **Rekomendowana poprawka:** Wyodrębnić podmioty objęte NIS2 bez względu na wielkość w `SKILL.md:107` oraz zmienić w `screen-products-and-infrastructure.md:50` `or` na `both annual turnover and annual balance sheet total above EUR 10 million`.

#### [H-06] [cyber-resilience-act] Nieaktualny status niemieckiej ustawy wykonawczej CRA (w mocy od 26.11.2026) oraz błędna domena `hlc.com` i 7 linków `http://`
- **Pliki i linie:** `skills/cyber-resilience-act/references/timeline-duties-and-help.md:62`, `sources.extra.json:6, 12, 18, 24, 30, 36, 103, 109, 118`
- **Kategoria:** Nieaktualny stan prawny / Błąd źródła
- **Problem i weryfikacja:** Niemiecka ustawa wykonawcza CRA została uchwalona przez Bundestag **15 października 2026 r.** (nie 14.10), ogłoszona jako **BGBl. 2026 I Nr. 355** i **weszła w życie 26 listopada 2026 r.** (prawie miesiąc przed `knowledge-date`). W `sources.extra.json:103` widnieje zniekształcona domena `https://hlc.com/...` zamiast Hogan Lovells / oficjalnego `recht.bund.de`, a 7 źródeł UE używa nieszyfrowanego `http://publications.europa.eu/...`.
- **Rekomendowana poprawka:** Zaktualizować wiersz `de` w `timeline-duties-and-help.md:62` o **BGBl. 2026 I Nr. 355 (15.10.2026 / w mocy od 26.11.2026)**, zamienić `hlc.com` na `recht.bund.de` / Légifrance oraz wszystkie 7 linków `http://` na `https://eur-lex.europa.eu/eli/...`.

#### [H-07] [legal-docs-audit / launch-compliance-check] Błędny estoński przepis `VÕS § 56(4)` zamiast `§ 56⁴` oraz niespójności w prawie UK (DMCCA 1.01.2027, ADR 2026, skrót ICO)
- **Pliki i linie:** `skills/legal-docs-audit/references/country-mandatory-info.md:66`, `references/findings-and-severity.md:69`, `skills/launch-compliance-check/references/local-rules.md:106-110`
- **Kategoria:** Błąd prawny / Nieaktualny stan prawny / Niespójność
- **Problem i weryfikacja:**
  1. W Estonii funkcja odstąpienia (w mocy od 1.09.2026, RT I, 27.05.2026, 2) znajduje się w **`VÕS § 56⁴`** (indeks górny), nie `§ 56(4)`.
  2. W UK: subskrypcje DMCCA 2024 wchodzą **1 stycznia 2027 r.** (`SI 2026/1275` i `SI 2026/1365`); uchylone ADR Regs 2015 zastąpił **DMCC Act 2024 Part 4 Chapter 4 (s. 308)** (od 6.04.2026); nowa **Information Commission** (od 30.09.2026) oficjalnie **zachowała skrót ICO**, więc oznaczanie samego `"ICO"` jako przestarzałego markera w `findings-and-severity.md:69` daje fałszywe alarmy (przestarzała jest pełna nazwa *Information Commissioner's Office*).
- **Rekomendowana poprawka:** Zmienić `VÕS § 56(4)` na `VÕS § 56⁴`; uzupełnić `launch-compliance-check/references/local-rules.md:106-110` o datę 1.01.2027, `DMCC Act 2024 Part 4 Ch. 4` i `Information Commission (ICO)`; zmienić marker w `findings-and-severity.md:69` na `"Information Commissioner's Office"`.

#### [H-08] [landing-page] Nieaktualna francuska podstawa prawna (uchylony art. 6-III LCEN zamiast art. 1-1 po Loi SREN 2024) i opcjonalny *directeur de la publication* oraz pominięcie P.S.A. i UŚUDE w Polsce
- **Pliki i linie:** `skills/landing-page/references/legal-footer.md:42-46, 67-82`, `assets/starter/legal-notice.html:25-45`, `sources.extra.json:59-64`
- **Kategoria:** Nieaktualny stan prawny / Luka prawna
- **Problem i weryfikacja:**
  1. **Francja:** **Loi SREN n° 2024-449 z 21 maja 2024 r.** uchyliła dawny art. 6-III LCEN i przeniosła obowiązkowe *mentions légales* wydawców do **art. 1-1 LCEN** (sankcje: **art. 1-2 LCEN**). Wskazanie **directeur de la publication** jest obowiązkiem ustawowym (art. 1-1 LCEN w zw. z art. 93-2 ustawy z 1881 r.), a nie opcjonalną praktyką.
  2. **Polska:** Sekcja `pl` wymienia wyłącznie art. 206 (sp. z o.o.) i art. 374 (S.A.) KSH — pomija **Prostą Spółkę Akcyjną (art. 300⁶¹ KSH)**, **art. 5 ust. 2 UŚUDE** (obowiązkowy dla wszystkich usługodawców, w tym JDG/CEIDG), obowiązek oznaczenia grupy spółek (pkt 5 w art. 206, 300⁶¹, 374 KSH), art. 5 § 5 KSH i art. 595 KSH.
- **Rekomendowana poprawka:** Zaktualizować sekcję `fr` (art. 1-1, 1-2, 19 LCEN + obowiązkowy *directeur de la publication* w `legal-notice.html` i źródło Légifrance) oraz uzupełnić sekcję `pl` o art. 300⁶¹ KSH, art. 5 ust. 2 UŚUDE, grupę spółek i art. 595 KSH.

#### [H-09] [accessibility-check] Błędny podział organów nadzoru rynku w Polsce pod Polskim Aktem o Dostępności (Dz.U. 2024 poz. 731)
- **Pliki i linie:** `skills/accessibility-check/references/law-eaa-and-countries.md:52`
- **Kategoria:** Błąd prawny
- **Problem i weryfikacja:** Przypisanie „reszty” (poza e-commerce Ministra Cyfryzacji) Prezesowi Zarządu PFRON jest nieprawdziwe: pod ustawą z 26.04.2024 r. (**Dz.U. 2024 poz. 731**) **Prezes UKE** nadzoruje łączność elektroniczną, dostęp do mediów audiowizualnych i urządzenia końcowe/e-czytniki, **Rzecznik Finansowy** nadzoruje bankowość detaliczną, organy transportowe (UTK, ULC, urzędy morskie/żeglugi/WITD) transport, a **Prezes Zarządu PFRON** pełni rolę koordynatora i nadzoru rezydualnego.
- **Rekomendowana poprawka:** Poprawić kolumnę `Authority` dla `pl` o pełny podział sektorowy i dodać link do Dz.U. 2024 poz. 731 w `sources.extra.json`.

#### [H-10] [customer-interviews] Brak przestępstwa nagrywania rozmów we Francji (art. 226-1 Code pénal), mieszanie podstaw RODO i brak UK GDPR / DUAA 2025
- **Pliki i linie:** `skills/customer-interviews/references/outreach-and-privacy.md:38, 61-65, 97-105`, `assets/privacy-notice.md:18-26`
- **Kategoria:** Luka prawna / Błąd prawny
- **Problem i weryfikacja:** Poza niemieckim § 201 StGB skill pomija 5 pozostałych krajów — w szczególności **Francję (art. 226-1 Code pénal: do 1 roku więzienia i 45 000 EUR grzywny za nieuprawnione nagrywanie prywatnych słów)** oraz UK (IPA 2016 / UK GDPR). Ponadto łączy art. 6(1)(f) i art. 6(1)(a) dla tego samego celu (wbrew EDPB 05/2020) i pomija podniesienie kar UK PECR przez DUAA 2025 (od 5.02.2026 r.).
- **Rekomendowana poprawka:** Dodać 6-krajową tabelę nagrywania rozmów (z FR art. 226-1 Code pénal), jednoznacznie rozdzielić podstawy w `privacy-notice.md` (notatki: art. 6(1)(f); nagrywanie: wyłącznie zgoda art. 6(1)(a)), dodać wariant UK GDPR oraz zmianę kar PECR w DUAA 2025.

#### [H-11] [metrics-and-pmf] Błędna kwalifikacja e-mailowej ankiety PMF jako „zwykłego kontaktu serwisowego” (naruszenie DE § 7 UWG i PL art. 398 PKE; sprzeczność między skillami)
- **Pliki i linie:** `skills/metrics-and-pmf/references/pmf-evidence.md:79`, `assets/pmf-survey.md:9-14`, `SKILL.md:191`
- **Kategoria:** Błąd prawny / Niespójność
- **Problem i weryfikacja:** W Niemczech e-mail z prośbą o opinię lub ankietę satysfakcji jest reklamą pod **§ 7 UWG** (**BGH VI ZR 225/17**, DSK 2022), a w Polsce **art. 398 PKE** wymaga uprzedniej zgody bez wyjątku *soft opt-in* — przed czym ostrzegają już sąsiednie `onboarding-and-retention` i `customer-support`.
- **Rekomendowana poprawka:** Usunąć twierdzenie o „ordinary service contact” dla e-maila, zalecić ankiety **w produkcie (in-app)**, a dla e-maila dodać ostrzeżenie o DE § 7 UWG i PL art. 398 PKE.

#### [H-12] [customer-support] Błędny numer sekcji UK DMCC Act 2024 (`s. 294` zamiast `s. 293` dla obowiązku akredytacji dostawców ADR)
- **Pliki i linie:** `skills/customer-support/sources.extra.json:253-258`, `references/sources.md:67`
- **Kategoria:** Błąd prawny / Błąd źródła
- **Problem i weryfikacja:** W DMCC Act 2024 Part 4 Chapter 4 zakaz świadczenia usług ADR bez akredytacji określa **section 293**, natomiast **section 294** dotyczy zakazu pobierania niezatwierdzonych opłat od konsumentów.
- **Rekomendowana poprawka:** Zmienić link i opis w `sources.extra.json:253-258` na `section 293` (lub wymienić obie sekcje) i przebudować `sources.md`.

#### [H-13] [payments-europe] Całkowite pominięcie Rozporządzenia (UE) 2024/886 (SEPA Instant) oraz Verification of Payee (VoP, art. 5c — aktywne w strefie euro od 9.10.2025)
- **Pliki i linie:** `skills/payments-europe/references/provider-or-merchant-of-record.md:10-29`, `references/methods-and-fees-by-country.md:29, 63-66`, `references/operations.md:10-24`, `assets/implementation-checklist.md`
- **Kategoria:** Luka prawna / Nieaktualny stan prawny
- **Problem i weryfikacja:** Od **9 października 2025 r.** w strefie euro (a do **9 lipca 2027 r.** w państwach UE spoza strefy euro, w tym w Polsce; odbiór SEPA Instant od 9.01.2027 r.) obowiązuje usługa **Verification of Payee (art. 5c rozporządzenia (UE) nr 260/2012 dodany rozporządzeniem (UE) 2024/886)**. Wpisanie na fakturze B2B nazwy marki zamiast dokładnej nazwy rejestrowej posiadacza rachunku wywołuje u klientów ze strefy euro alert *No Match / Close Match*, blokując płatności.
- **Rekomendowana poprawka:** Dodać omówienie Rozporządzenia (UE) 2024/886 i art. 5c (VoP) oraz wymogu zgodności nazwy na fakturze z nazwą posiadacza rachunku bankowego.

#### [H-14] [pricing] Pomylenie art. 16(1)(m) (treści cyfrowe) z art. 16(1)(a) i art. 14(3) CRD (usługi cyfrowe / SaaS) oraz pominięcie reżimu subskrypcji UK DMCC Act 2024 (od 1.01.2027)
- **Pliki i linie:** `skills/pricing/references/eu-price-display.md:34, 104`, `references/pilots-and-discounts.md:45`
- **Kategoria:** Błąd prawny / Luka prawna
- **Problem i weryfikacja:**
  1. Wyjątek utraty prawa odstąpienia przy rozpoczęciu świadczenia (**art. 16(1)(m) CRD**) dotyczy wyłącznie jednorazowych **treści cyfrowych** (*digital content*). Dla **usług cyfrowych / SaaS** właściwy jest **art. 16(1)(a)** (utrata dopiero po pełnym wykonaniu) i **art. 14(3)** (rozliczenie proporcjonalne przy odstąpieniu w ciągu 14 dni).
  2. Wiersz `uk` pomija reżim **Subscription Contracts (DMCC Act 2024 Part 4 Ch. 2; SI 2026/1275 & SI 2026/1365)** wchodzący w życie **1 stycznia 2027 r.** (przypomnienia o końcu triala/odnowieniu, dodatkowe okresy odstąpienia, łatwa rezygnacja).
- **Rekomendowana poprawka:** Rozdzielić art. 16(1)(m) vs art. 16(1)(a) + art. 14(3) oraz uzupełnić wiersz `uk` o reżim subskrypcyjny DMCCA 2024.

#### [H-15] [first-customers] Wewnętrzna sprzeczność narzędzia `first-10-customers.json` (sugeruje Polsce nieistniejący *soft opt-in*) oraz braki w UK (CTPS, podniesienie kar PECR w DUAA 2025)
- **Pliki i linie:** `skills/first-customers/tools/first-10-customers.json:229-232`, `SKILL.md:79`, `references/outreach-law.md:74, 134-142, 216-218`
- **Kategoria:** Niespójność / Luka prawna
- **Problem i weryfikacja:**
  1. Narzędzie `first-10-customers.json` dla ścieżki PL/DE/NL zwraca wspólny komunikat mówiący o wyjątku *„obecny klient i podobny produkt”*, mimo że **polski art. 398 PKE nie ma wyjątku *soft opt-in*** (co poprawnie pisze `outreach-law.md:53`).
  2. Sekcja `uk` w `outreach-law.md` wymienia tylko TPS (reg. 25), pomijając obowiązkowy dla spółek rejestr **CTPS (PECR reg. 21(1)(b) i reg. 26)**, zrównanie maksymalnych kar PECR z UK GDPR od 5.02.2026 r. (DUAA 2025) i nazwę **Information Commission**.
- **Rekomendowana poprawka:** Nadpisać komunikat `stop` w `data/tool-overrides.json` (wyraźnie wyłączając Polskę z wyjątku obecnego klienta) i uzupełnić sekcję `uk` w `outreach-law.md` o CTPS, kary DUAA 2025 i Information Commission.

#### [H-16] [mvp-scope] Błędny opis niemieckiego § 69b ust. 2 UrhG (*Dienstverhältnisse*) oraz estońskiego § 32 ust. 5 AutÕS (licencja wyłączna zamiast przeniesienia praw)
- **Pliki i linie:** `skills/mvp-scope/references/ownership-and-contracts.md:31-35`
- **Kategoria:** Błąd prawny
- **Problem i weryfikacja:**
  1. **DE (§ 69b Abs. 2 UrhG):** *Dienstverhältnisse* oznacza wyłącznie stosunki służbowe prawa publicznego (urzędnicy/sędziowie/żołnierze), **nigdy** cywilnoprawnych freelancerów (*freier Dienstvertrag*), którzy zawsze wymagają umownego udzielenia *Nutzungsrechte* (§ 31 UrhG).
  2. **EE (§ 32(5) AutÕS):** dla programów komputerowych pracownika prawa majątkowe nie „przechodzą” (*pass*) na pracodawcę — pracownik zachowuje prawo autorskie, a pracodawca nabywa z mocy ustawy **licencję wyłączną** (*ainulitsents*).
  3. Dla `pl` warto odróżnić modyfikacje kodu (pole eksploatacji z **art. 74 ust. 4 pkt 2 PrAut**) od ogólnego prawa zależnego (art. 2/46 PrAut), a dla `fr`/`nl` dopisać numery artykułów (FR: CPI L. 113-9, L. 131-1, L. 131-3; NL: Auteurswet art. 2(3), art. 7).
- **Rekomendowana poprawka:** Poprawić wiersze `de`, `ee`, `pl`, `fr`, `nl` w `ownership-and-contracts.md:31-35`.

#### [H-17] [marketing-channel] Luka prawna dla Francji w zakresie influencer marketingu (*Loi n° 2023-451*)
- **Pliki i linie:** `skills/marketing-channel/references/eu-marketing-rules.md:67`
- **Kategoria:** Luka prawna
- **Problem i weryfikacja:** Wiersz `fr` pozostawiono pusty (*„We could not open the text”*), mimo że francuska **Loi n° 2023-451 z 9 czerwca 2023 r.** jest najsurowszą ustawą w UE (solidarna odpowiedzialność reklamodawcy, obowiązkowe etykiety **„Publicité”** lub **„Collaboration commerciale”**, **„Images retouchées”** / **„Images virtuelles”** dla AI, obowiązkowa umowa pisemna powyżej progu dekretowego, zakazy sektorowe i kary do 2 lat więzienia / 300 000 EUR).
- **Rekomendowana poprawka:** Uzupełnić wiersz `fr` o zweryfikowane wymogi *Loi n° 2023-451* z odesłaniem do Légifrance i DGCCRF.

#### [H-18] [employee-options] Luka we francuskim reżimie BSPCE i AGA po reformach z 2025 r. (podział *gain d'exercice* / *gain de cession*, zakaz PEA/PEA-PME, *contribution patronale*)
- **Pliki i linie:** `skills/employee-options/references/tax-by-country.md:49-62`, `sources.extra.json:112-137`
- **Kategoria:** Nieaktualny stan prawny / Luka prawna
- **Problem i weryfikacja:** Francuska **Loi de finances pour 2025** (BOFiP `BOI-RSA-ES-20-40-40`) podzieliła zysk z **BSPCE** (wykonywanych od 1.01.2025) na dwa osobno opodatkowane komponenty — *gain d'exercice* (kwalifikowany jako przychód o charakterze wynagrodzenia, wymagający wyceny w dniu wykonania, bez standardowego odroczenia przy aporcie do holdingu) i *gain de cession* — oraz **ustawowo zakazała umieszczania BSPCE i akcji z BSPCE w PEA / PEA-PME**. Ponadto przy **AGA** od 1.03.2025 podwyższono *contribution patronale* pracodawcy (z zachowaniem zwolnienia dla MŚP bez wypłaconych dywidend).
- **Rekomendowana poprawka:** Uzupełnić sekcję `France` w `tax-by-country.md` o oba elementy reformy BSPCE (dodać `BOI-RSA-ES-20-40-40` do `sources.extra.json`) oraz mechanizm *contribution patronale* i zwolnienia MŚP w AGA.

#### [H-19] [cofounder-conflict] Błędny termin CRBR w Polsce (14 dni kalendarzowych zamiast 14 dni roboczych) oraz pominięcie nowelizacji KSH Dz.U. 2026 poz. 176 dla P.S.A. (od 18.02.2027)
- **Pliki i linie:** `skills/cofounder-conflict/references/country-filings.md:14, 31, 33`, `scripts/exit_deadlines.py:34-35, 117`, `assets/founder-exit-agreement.pl.html:14`, `sources.extra.json:202`
- **Kategoria:** Błąd prawny / Błąd skryptu / Niespójność
- **Problem i weryfikacja:**
  1. Zgodnie z **art. 60 ust. 2 ustawy AML** do 14-dniowego terminu CRBR **nie wlicza się sobót i dni ustawowo wolnych od pracy** (14 dni roboczych; początek biegu zależy od tego, czy zmiana wymaga wpisu w KRS). `exit_deadlines.py` liczy 14 dni kalendarzowych i fałszywie zgłasza przekroczenie terminu (wbrew `company-formation` i `corporate-compliance`).
  2. Ustawa z 23.01.2026 r. (**Dz.U. 2026 poz. 176**) od **18 lutego 2027 r.** zaostrza formę zgody na wpis wykreślający/zmieniający w rejestrze akcjonariuszy P.S.A. (**art. 300³⁴ § 3 KSH** — podpis notarialnie poświadczony, kwalifikowany, zaufany, osobisty lub złożony przed prowadzącym rejestr). `founders-agreement` i `shareholders-agreement` już to uwzględniają, `cofounder-conflict` nie.
- **Rekomendowana poprawka:** Zaktualizować `country-filings.md`, `exit_deadlines.py` (dni robocze dla CRBR) i `founder-exit-agreement.pl.html:14` (art. 300³⁴ § 3 KSH od 18.02.2027).

#### [H-20] [corporate-compliance] Niepełny katalog wyjątków od progu 50 osób dla sygnalistów (brak bezpieczeństwa transportu i środowiska) oraz brak UK ECCTA IDV w `obligations.py` i `annual-cycle.md`
- **Pliki i linie:** `skills/corporate-compliance/references/people-and-integrity.md:7, 11`, `references/sorting-rule.md:69`, `references/annual-cycle.md:19, 64`, `references/beneficial-owners.md:14`, `scripts/obligations.py:92-115, 124`, `assets/whistleblowing-procedure.html:10`, `assets/whistleblowing-procedure.pl.html:10`
- **Kategoria:** Luka prawna / Nieaktualny stan prawny
- **Problem i weryfikacja:**
  1. **Art. 8 ust. 4 Dyrektywy (UE) 2019/1937** i **art. 23 ust. 3 polskiej ustawy o ochronie sygnalistów (Dz.U. 2024 poz. 928)** znoszą próg 50 osób dla **4** obszarów (usługi finansowe, AML/CFT, **bezpieczeństwo transportu**, **ochrona środowiska** z części I.B i II załącznika), nie tylko finansów i AML.
  2. W UK **17 listopada 2026 r.** zakończył się okres przejściowy obowiązkowej weryfikacji tożsamości (IDV) dyrektorów i PSC z **ECCTA 2023** — brak IDV blokuje Confirmation Statement i stanowi wykroczenie, a `obligations.py` dla `--country uk` całkowicie to pomija.
- **Rekomendowana poprawka:** Uzupełnić wszystkie 4 obszary wyłączeń z progu sygnalistów oraz dodać weryfikację tożsamości ECCTA 2023 do `obligations.py` (UK), `annual-cycle.md` i `beneficial-owners.md`.

#### [H-21] [fundraising-strategy / cap-table-and-terms / grants-and-programmes / data/programmes.json] Wygasająca 31.12.2026 wytyczna niemieckiego BAFA INVEST oraz nieścisłości w polskim PCC od pożyczki konwertowalnej i uldze ASI (art. 26hc PIT)
- **Pliki i linie:** `skills/fundraising-strategy/references/money-in-europe.md:90-98, 102, 127`, `skills/cap-table-and-terms/references/convertibles.md:77`, `skills/grants-and-programmes/references/germany.md:57-67`, `data/programmes.json:2243-2274`
- **Kategoria:** Nieaktualny stan prawny / Błąd merytoryczny
- **Problem i weryfikacja:**
  1. Wytyczna **BAFA INVEST** z 6.03.2024 r. wygasa **31 grudnia 2026 r.** (termin zawity na wnioski o *Erwerbszuschuss*) i wyklucza *Anschlussinvestments* (wspierane są tylko pierwsze wejścia) — brak ostrzeżenia o tym w `money-in-europe.md`.
  2. **Polski PCC od pożyczki konwertowalnej:** oprocentowana pożyczka od funduszu VC/ASI lub przedsiębiorcy jest **wyłączona z PCC** na mocy **art. 2 pkt 4 lit. b uPCC** (usługa finansowa zwolniona z VAT — art. 43 ust. 1 pkt 38 uVAT), a pożyczka od dotychczasowego wspólnika jest **zwolniona na mocy art. 9 pkt 10 lit. i uPCC**; PCC dotyczy więc głównie pożyczki od prywatnego anioła niebędącego wspólnikiem. Ponadto przy konwersji w sp. z o.o. PCC nie obejmuje *agio*, a w P.S.A. w ogóle nie występuje.
  3. **Ulga na ASI (art. 26hc ust. 1 pkt 2 i ust. 2 ustawy o PIT):** bezpośrednia inwestycja anioła kwalifikuje się wyłącznie przy koinwestycji z ASI współfinansowaną ze środków UE (min. 5% udziału ASI w spółce w ciągu 90 dni, umowa inwestycyjna, 24 mies. posiadania).
- **Rekomendowana poprawka:** Dodać ostrzeżenie o wygaśnięciu wytycznej BAFA INVEST 31.12.2026 i wyłączeniu *Anschlussinvestments*; rozróżnić trzy przypadki PCC w `money-in-europe.md:127` i `convertibles.md:77`; opisać precyzyjnie warunki art. 26hc PIT w `money-in-europe.md:102`.

#### [H-22] [shareholders-agreement / fundraising-strategy / cap-table-and-terms] Polska P.S.A. i sp. z o.o.: brak art. 300⁷⁹ KSH (rada dyrektorów), protokołu notarialnego zmiany umowy P.S.A. (art. 300¹⁰⁰ § 2 KSH) oraz pułapki art. 196 KSH dla *asset deal*
- **Pliki i linie:** `skills/shareholders-agreement/assets/shareholders-agreement.pl.html:15, 46-54, 191-213`, `references/articles-and-form.md:50-65`, `skills/fundraising-strategy/references/money-in-europe.md:127`, `skills/cap-table-and-terms/references/convertibles.md:77`
- **Kategoria:** Błąd prawny / Luka prawna
- **Problem i weryfikacja:**
  1. W P.S.A. z radą dyrektorów (przewidzianą w `shareholders-agreement.pl.html:99`) reprezentację w umowie z dyrektorem reguluje **art. 300⁷⁹ § 1 i § 3 KSH** (nie tylko art. 300⁶⁷ dla zarządu).
  2. Zapis „PSA: documentary form is enough” przy emisji akcji pomija fakt, że **uchwała o zmianie umowy P.S.A.** (standardowa emisja) wymaga **protokołu notarialnego (art. 300¹⁰⁰ § 2 KSH)** i wpisu w KRS (art. 300¹⁰² § 1 KSH); sama forma dokumentowa wystarczy dla umowy objęcia/zbycia (art. 300¹⁰⁵ § 3, 300³⁶ § 4) lub emisji z dotychczasowych postanowień (art. 300¹⁰³).
  3. W sp. z o.o. **art. 196 KSH** ogranicza dywidendę uprzywilejowaną do **maks. 150%** dywidendy zwykłej, więc klauzula 1× *liquidation preference* przy *asset deal* (sprzedaż przedsiębiorstwa, gdzie środki wpływają do spółki) nie zadziała przez zwykłą dywidendę bez likwidacji (art. 286 § 3 KSH) lub umorzenia (art. 199 KSH).
- **Rekomendowana poprawka:** Uzupełnić wszystkie trzy kwestie (art. 300⁷⁹, art. 300¹⁰⁰ § 2 i art. 196 KSH) w wskazanych plikach i notach szablonu.

#### [H-23] [company-documents] Błędy i braki w tabeli form podpisu (`references/forms.md`): PL prawo pracy i P.S.A. 2027, DE NachwG Textform (BEG IV), EE kapitał €10 000 (ÄS § 149(6)), brytyjski mirror dla unijnego eIDAS
- **Pliki i linie:** `skills/company-documents/references/forms.md:7-11, 21, 23, 39-40`, `sources.extra.json:23-28`
- **Kategoria:** Błąd prawny / Nieaktualny stan prawny / Błąd źródła
- **Problem i weryfikacja:**
  1. **PL:** brak formy pisemnej umowy o pracę (w tym na czas określony!) nie czyni jej nieważną (art. 29 § 2 KP; rygor nieważności dotyczy zakazu konkurencji z art. 101³ KP); brak formy pisemnej wypowiedzenia (art. 30 § 3 KP) czyni je wadliwym/zaskarżalnym, a nie bezwzględnie nieważnym; obowiązek przyczyny (art. 30 § 4 KP) nie obejmuje okresu próbnego; przy P.S.A. pominięto zaostrzenie formy zgody na wpis z **art. 300³⁴ § 3 KSH (Dz.U. 2026 poz. 176, od 18.02.2027)**.
  2. **DE:** pominięto reformę **BEG IV od 1.01.2025 r.** (**§ 2 Abs. 1 NachwG** dopuszcza *Textform* / § 126b BGB poza branżami z § 2a SchwarzArbG, przy zachowaniu *Schriftform* dla terminowości z § 14(4) TzBfG i zakazu konkurencji z § 74 HGB).
  3. **EE (ÄS § 149(6)):** statut może wyłączyć notariusza przy zbyciu udziałów OÜ **wyłącznie przy w pełni opłaconym kapitale ≥ 10 000 EUR** (i jednomyślnej uchwale) lub rejestracji w Nasdaq CSD.
  4. **eIDAS:** link `legislation.gov.uk/eur/2014/910/article/25` to zamrożone prawo UK po Brexicie, a nie unijny eIDAS po nowelizacji **eIDAS 2.0 (UE) 2024/1183**.
- **Rekomendowana poprawka:** Poprawić wszystkie 4 punkty w `forms.md` i zastąpić link eIDAS w `sources.extra.json` oficjalnym adresem EUR-Lex.

---

### 2.2. Polskie szablony umów (`.pl.html`), KSH/KC/KP/PrAut i parytet EN/PL

#### [H-24] [b2b-contracts] Sprzeczność klauzul formy w polskich wzorach (`nda.pl.html`, `design-partner-letter.pl.html`, `saas-agreement.pl.html`) unieważniająca wybór sądu (art. 46 § 1 KPC) i zgodę na przejęcie długu (art. 522 KC)
- **Pliki i linie:** `skills/b2b-contracts/assets/nda.pl.html:75-79`, `design-partner-letter.pl.html:81-85`, `saas-agreement.pl.html:176-203`
- **Kategoria:** Błąd szablonu PL / Błąd prawny
- **Problem i weryfikacja:** Tekst operatywny umów (wysyłany kontrahentowi po usunięciu `<aside class="note">`) wprost dopuszcza zawarcie umowy **niekwalifikowanym podpisem elektronicznym**, mimo jednoczesnego umieszczenia w tych umowach wyłącznego wyboru sądu polskiego (**art. 46 § 1 KPC** — w relacji PL–PL wymaga formy pisemnej lub QES z art. 78¹ KC) oraz (w `saas-agreement.pl.html`) uprzedniej zgody na przejęcie długu przy zbyciu przedsiębiorstwa (**art. 522 KC**, SN II CSKP 313/23 — forma pisemna/QES pod rygorem nieważności).
- **Rekomendowana poprawka:** Dodać w treści samych szablonów przełącznik `data-if` (wzorem `amendment.pl.html`) rozróżniający formę pisemną/QES dla obrotu krajowego (prorogacja, przejęcie długu) od formy dokumentowej (art. 77² KC) dla bieżących zmian/oświadczeń.

#### [H-25] [company-formation / employee-options] Brak głosowania tajnego i zakazu trybu pisemnego przy powołaniu pełnomocnika z art. 210 § 1 KSH (art. 247 § 2 i art. 227 § 2 KSH)
- **Pliki i linie:** `skills/company-formation/assets/shareholders-resolution.pl.html:16, 23, 64-70`, `skills/employee-options/assets/shareholders-resolution.pl.html:11, 15, 70-79`
- **Kategoria:** Błąd prawny / Błąd szablonu PL
- **Problem i weryfikacja:** Zgodnie z **art. 247 § 2 KSH** oraz orzecznictwem SN (m.in. **II CSK 217/11**, **II CSK 441/15**) powołanie pełnomocnika wspólników z art. 210 § 1 KSH jest sprawą osobową wymagającą **głosowania tajnego na zgromadzeniu wspólników** i **nie może** zostać podjęte w trybie pisemnym bez zgromadzenia (art. 227 § 2 KSH). Tymczasem oba szablony dopuszczają tryb pisemny i nie wpisują `W głosowaniu tajnym` przy tej uchwale.
- **Rekomendowana poprawka:** Dopisać `W głosowaniu tajnym` w uchwale powołującej pełnomocnika z art. 210 § 1 KSH (poza spółką jednoosobową) oraz wyraźny zakaz trybu pisemnego w notatce w obu szablonach.

#### [H-26] [data-processing-agreement] Błędy cywilistyczne w `dpa.pl.html` i niezgodność kluczy EN/PL (naruszenie `DOCUMENTS.md` pkt 7)
- **Pliki i linie:** `skills/data-processing-agreement/assets/dpa.pl.html:64-65, 150-160`, `dpa.html:27, 64, 149`, `dpa.example.json`, `dpa.pl.example.json`
- **Kategoria:** Błąd szablonu PL / Błąd prawny / Naruszenie `DOCUMENTS.md`
- **Problem i weryfikacja:**
  1. Oksymoron cywilistyczny w `dpa.pl.html:65`: *„pisemną zgodę Administratora, udzieloną choćby e-mailem”* (e-mail to forma dokumentowa art. 77² KC, nie pisemna art. 78 KC).
  2. Nota w `dpa.pl.html:152-153` pomija formę dokumentową (art. 77² KC) mimo dopuszczenia akceptacji elektronicznej w `dpa.html:151`; w linii 150 pominięto Załącznik nr 1 w trybie uproszczonej aktualizacji oraz brak słów `pod rygorem nieważności` dla zmian (art. 76 i 74 § 4 KC) i ostrzeżenia o art. 46 § 1 KPC przy wyborze sądu; w linii 64 rozbieżne prawo wypowiedzenia względem `dpa.html:64`.
  3. Rozbieżne klucze JSON (`governing_law`, `uk_data` tylko EN; `signature_form` tylko PL) uniemożliwiają użycie jednego pliku danych.
- **Rekomendowana poprawka:** Poprawić terminologię KC (forma dokumentowa art. 77² KC, rygor nieważności, art. 46 § 1 KPC), wyrównać klauzulę podprocesorów i aktualizację Załącznika nr 1 oraz zsynchronizować klucze JSON EN/PL.

#### [H-27] [cofounder-search / contract-review / partnerships-and-expansion] Błędy prawa europejskiego w ogólnych szablonach EN z przykładami PL/DE/EE (`trial-agreement.html`, `special-terms.html`, `partner-agreement.html`)
- **Pliki i linie:**
  - `skills/cofounder-search/assets/trial-agreement.html:47-55, 63`, `trial-agreement.example.json:5-6, 22`
  - `skills/contract-review/assets/special-terms.html:39, 43-53`, `special-terms.example.json:5-14`
  - `skills/partnerships-and-expansion/assets/partner-agreement.html:83-85`, `partner-agreement.example.json:9, 36, 40`
- **Kategoria:** Błąd prawny / Błąd szablonu
- **Problem i weryfikacja:**
  1. `trial-agreement.html` (przykład ustawiony na `Poland / pl`) stosuje blankietowe przeniesienie wszystkich przyszłych utworów (*„hereby transfers all economic rights in what they make”*) — **nieważne w Polsce (art. 41 ust. 3 PrAut)** oraz **we Francji (art. L. 131-1 CPI)**.
  2. `special-terms.html` (przykład z `Bigco GmbH`, Berlin) przenosi prawa autorskie (**niemożliwe w DE pod § 29 UrhG**, wymagane wyłączne *Nutzungsrechte* z § 31 UrhG; w PL bez pól eksploatacji z art. 41 ust. 2 i formy pisemnej z art. 53 PrAut nieważne) oraz ogranicza odpowiedzialność za rażące niedbalstwo (**nieważne w DE pod §§ 307, 309 Nr. 7 BGB**).
  3. `partner-agreement.html` (przykład: niemiecki partner, prawo estońskie) ogranicza odpowiedzialność bez wyłączenia rażącego niedbalstwa (**nieważne pod EE VÕS § 106(2), DE §§ 307/309 Nr. 7 BGB, FR art. 1231-3 Code civil**).
- **Rekomendowana poprawka:** Wprowadzić mechanizm zobowiązania do przeniesienia zindywidualizowanych utworów / protokołu odbioru w `trial-agreement.html`, dodać warianty `law=de` / `gross_unlimited` oraz noty krajowe (PL/DE/FR/EE) w `special-terms.html` i `partner-agreement.html`.

#### [H-28] [cap-table-and-terms / shareholders-agreement] Przykłady dla polskiej sp. z o.o. (`Szklarnia Labs sp. z o.o.`) przewidują „pulę opcji na prawdziwe udziały” sprzeczną z art. 200 § 1 KSH
- **Pliki i linie:** `skills/cap-table-and-terms/assets/term-sheet.pl.example.json:84-88`, `skills/shareholders-agreement/assets/shareholders-agreement.pl.example.json:63-68, 131-136`, `term-sheet.pl.html:72`
- **Kategoria:** Błąd merytoryczny / Niespójność
- **Problem i weryfikacja:** Polska sp. z o.o. nie może utrzymywać „zarezerwowanych” własnych udziałów (zakaz z **art. 200 § 1 KSH**), nie ma kapitału warunkowego jak P.S.A./S.A., a ulga z **art. 24 ust. 11 PIT** jej nie obejmuje (co poprawnie wskazuje `employee-options`).
- **Rekomendowana poprawka:** Zmienić `pool.form` w obu przykładach dla sp. z o.o. na udziały wirtualne (VSOP) albo opcje po przekształceniu w P.S.A. i dopisać notkę o art. 200 § 1 KSH w `term-sheet.pl.html:72`.

#### [H-29] [employment-documents / first-hire] Luki w klauzulach IP i odbioru w `employment-contract.pl.html` oraz `contractor-agreement.pl.html`
- **Pliki i linie:** `skills/employment-documents/assets/employment-contract.pl.html:85-96`, `skills/first-hire/assets/contractor-agreement.pl.html:55, 71-83`
- **Kategoria:** Luka prawna / Błąd szablonu PL
- **Problem i weryfikacja:**
  1. `employment-contract.pl.html` obejmuje utwory niebędące kodem (grafika, teksty), lecz pomija zobowiązanie pracownika do niewykonywania autorskich praw osobistych (art. 16 PrAut; dla utworów nieprogramowych art. 77 PrAut ich nie wyłącza).
  2. `contractor-agreement.pl.html` pomija: przeniesienie własności egzemplarzy/nośników (**art. 52 ust. 2 PrAut**), ostrzeżenie o wypowiadalności licencji po 5 latach (**art. 68 PrAut** / **art. 365¹ KC**) oraz bezwzględny 30-dniowy limit kalendarzowy badania/odbioru (**art. 9 ust. 1 ustawy o przeciwdziałaniu nadmiernym opóźnieniom**).
- **Rekomendowana poprawka:** Dodać klauzulę praw osobistych w `employment-contract.pl.html` oraz uzupełnić `contractor-agreement.pl.html` o art. 52 ust. 2 PrAut, art. 68 PrAut / 365¹ KC i limit 30 dni kalendarzowych z art. 9 ust. 1 u.p.n.o.

#### [H-30] [cofounder-conflict / incident-and-breach-response / financial-model / DOCUMENTS.md] Braki parytetu EN/PL (brakujące polskie szablony, 8 nieprzetłumaczonych wierszy w `financial-model-template.pl.md`, rozbieżne klucze JSON w 11 parach i `<meta name="review">` w `ip-assignment`)
- **Pliki i linie:**
  - `skills/cofounder-conflict/assets/founder-exit-agreement.pl.html:11` (odsyła do nieistniejącego PL odpowiednika `separation-heads.html`)
  - `skills/incident-and-breach-response/assets/` (brak `processor-notice.pl.html`, `incident-plan.pl.html`, `first-hour-card.pl.html`) i `SKILL.md:107-108`
  - `skills/financial-model/assets/financial-model-template.pl.md:86, 88, 90-92, 98, 100, 102` (8 angielskich zdań *„Read it at the authority or ask the accountant...”*)
  - `docs/DOCUMENTS.md:62`, `skills/ip-and-open-source/assets/ip-assignment.html:5` (`lawyer` vs `both` w `.pl.html`), oraz 11 par z niezgodnymi kluczami JSON (`dpa`, `contract-amendment`, `employment-contract`, `offer-letter`, `staff-handbook`, `contractor-agreement`, `founders-agreement`, `founders-heads-of-terms`, `testimonial-permission`, `ip-assignment`, `shareholders-agreement`, plus `term-sheet`: `reserved.silence`)
- **Kategoria:** Niespójność / Błąd szablonu PL / Naruszenie `AUTHORING.md` i `DOCUMENTS.md`
- **Rekomendowana poprawka:** Przetłumaczyć 8 wierszy w `financial-model-template.pl.md`; dodać `separation-heads.pl.html` i `processor-notice.pl.html` (+ pozostałe 2 szablony incydentowe PL); ustawić `<meta name="review" content="both">` w `ip-assignment.html`; wyrównać techniczny dryf kluczy (`proxy_date`/`proxy_basis`, `reserved.silence`, `signature_form`) i doprecyzować zasadę 7 w `docs/DOCUMENTS.md` dla kluczy specyficznych krajowo.

---

### 2.3. Skrypty obliczeniowe, walidatory i parsery

#### [H-31] [ip-and-open-source / license_inventory.py] Błąd parsera wyrażeń SPDX z nawiasami (ukrywa obowiązkowy GPL/AGPL) oraz klasyfikacja niewolnej licencji `JSON` jako permisywnej
- **Pliki i linie:** `skills/ip-and-open-source/scripts/license_inventory.py:61-65, 82-104`
- **Kategoria:** Błąd skryptu / Błąd merytoryczny
- **Problem i weryfikacja:**
  1. `classify()` dzieli po `OR` przed `AND` i obcina nawiasy przez `.strip("()")`, przez co `(MIT OR BSD-2-Clause) AND GPL-3.0-only` zostaje zaklasyfikowane jako `permissive` (przepuszczone przez `--fail-on-flagged` z kodem `0` mimo obowiązkowego GPL/AGPL!).
  2. Identyfikator SPDX `JSON` (*„Good, not Evil”*, niezatwierdzony przez OSI, ASF Category X) widnieje w regułach `"permissive"`.
- **Rekomendowana poprawka:** Zastąpić płaski split rekurencyjnym parserem wyrażeń SPDX (z priorytetem `AND > OR` i nawiasami) oraz przenieść `\bjson\b` do `"not-open-source"`.

#### [H-32] [returns-and-refunds / refund_calc.py] Odmowa zwrotu dla w pełni wykonanej usługi mimo braku pouczenia o odstąpieniu (`--informed no`)
- **Pliki i linie:** `skills/returns-and-refunds/scripts/refund_calc.py:183-189, 256`
- **Kategoria:** Błąd prawny / Błąd skryptu
- **Problem i weryfikacja:** Wywołanie `--kind service --completed yes --requested yes --acknowledged yes --informed no` (lub bez `--informed`, gdyż domyślna wartość to `"no"`) zwraca `refund = 0.00`, wprost naruszając **art. 14 ust. 4 lit. a) ppkt (i) CRD** oraz **wyrok TSUE z 17.05.2023 r., C-97/22** (brak pouczenia = zero kosztów po stronie konsumenta nawet po pełnym wykonaniu usługi).
- **Rekomendowana poprawka:** Wymagać `args.informed == "yes"` w warunku wygaśnięcia prawa odstąpienia z art. 16(a) (i przypominać o pouczeniu przy art. 16(m)).

#### [H-33] [legal-docs-audit / site_scan.py] Przypisanie uchylonego polskiego art. 173 Prawa telekomunikacyjnego (cookies) do art. 398 PKE zamiast art. 399–400 PKE
- **Pliki i linie:** `skills/legal-docs-audit/scripts/site_scan.py:153-154`
- **Kategoria:** Błąd prawny / Błąd skryptu
- **Problem i weryfikacja:** Dawny art. 172 PT (marketing bezpośredni) przeszedł do **art. 398 PKE**, natomiast dawny art. 173 PT (cookies/urządzenia końcowe) przeszedł do **art. 399 i 400 PKE**. Skrypt kieruje użytkowników z nieaktualnym art. 173 PT do niewłaściwego art. 398 PKE.
- **Rekomendowana poprawka:** Rozdzielić oba wzorce (art. 172 -> art. 398 i 400 PKE; art. 173 -> art. 399 i 400 PKE).

#### [H-34] [ai-agent-liability / action_risk.py] Dodanie czynnika ryzyka (osoby trzecie lub pieniądze) obniża poziom kontroli z D do C
- **Pliki i linie:** `skills/ai-agent-liability/scripts/action_risk.py:135-138`
- **Kategoria:** Błąd skryptu
- **Problem i weryfikacja:** Warunek `if not outside and action["money"] == "none": ask("D", ...)` sprawia, że nieodwracalna akcja (`reversible="no"`) po dodaniu `third_parties="one"` lub `money="capped"` **spada z poziomu D na C**, naruszając podstawowy niezmiennik monotoniczności skryptu.
- **Rekomendowana poprawka:** Dodać jawną flagę `permanent_delete` / `destroys_data` dla poziomu D zamiast wnioskować z braku innych ryzyk.

#### [H-35] [security-questionnaire / answer-bank.json] Odwrócone pola `wording_if_yes` i `wording_if_no` dla `data-test` i `ai-training`
- **Pliki i linie:** `skills/security-questionnaire/assets/answer-bank.json:626-649, 1114-1140` (vs `scripts/questionnaire_match.py:183, 333-336`)
- **Kategoria:** Błąd merytoryczny / Błąd skryptu
- **Problem i weryfikacja:** Dla obu wpisów z `"favourable": "no"` teksty `wording_if_yes` i `wording_if_no` są zamienione miejscami (w przeciwieństwie do `inc-history`), przez co połączenie `status="yes"` z `wording_if_yes` generuje w `answers.csv` sprzeczność `Answer: Yes | Comment: We do not train models on customer data` i obchodzi walidację dowodów w linii 183.
- **Rekomendowana poprawka:** Zamienić miejscami `wording_if_yes` i `wording_if_no` w `data-test` i `ai-training` (lub zmienić nazwy kluczy na jednoznaczne `wording_if_favourable` / `wording_if_unfavourable`).

#### [H-36] [startup-taxes-europe / oss_threshold.py] Brak sprawdzenia roku poprzedniego dla limitu €100 000 schematu SME VAT, zła podstawa `eu_total` i zawyżanie deklaracji OSS
- **Pliki i linie:** `skills/startup-taxes-europe/scripts/oss_threshold.py:129-161`
- **Kategoria:** Błąd prawny / Błąd skryptu
- **Problem i weryfikacja:**
  1. Naruszenie **art. 284 ust. 2 lit. a) Dyrektywy VAT (po Dyrektywie (UE) 2020/285)**: limit €100 000 musi być spełniony w **bieżącym i poprzednim** roku kalendarzowym — skrypt sprawdza tylko `a.year`.
  2. Naruszenie **art. 288 i 45 Dyrektywy VAT**: filtr `country in EU` wyklucza z `eu_total` eksport towarów z UE i usługi `kind=service` dla konsumentów spoza UE (mające miejsce świadczenia w UE).
  3. `per_country` sumuje cały rok sprzedaży B2C zamiast transakcji **od momentu przekroczenia progu €10 000** (z podziałem na kwartały dla OSS).
- **Rekomendowana poprawka:** Sprawdzać `eu_total` za `a.year - 1` i `a.year`, wliczać właściwe transakcje z miejscem świadczenia w UE oraz oddzielić w OSS sprzedaż przed i od momentu przekroczenia progu.

#### [H-37] [runway-and-unit-economics / default_alive.py] Fałszywe `DEFAULT ALIVE` przy `cost_growth > growth` oraz pomijanie ostrzeżenia o cienkiej poduszce przy `low[1] == 0`
- **Pliki i linie:** `skills/runway-and-unit-economics/scripts/default_alive.py:59-61, 157-159, 174`
- **Kategoria:** Błąd skryptu
- **Problem i weryfikacja:**
  1. Wczesne `break` w linii 59 sprawia, że spółka z `revenue=5200, costs=5000, growth=1%, cost_growth=5%` dostaje werdykt **`DEFAULT ALIVE`**, choć traci płynność już w 10. miesiącu!
  2. Warunek `if low[1] and ...` pomija ostrzeżenie o zapasie < 2 mies. kosztów, gdy najniższy stan gotówki przypada na miesiąc `0` (`cash=1000, costs=8000` -> 0,125 mies. bufora bez żadnego alertu!).
  3. Przy `--growth > 100` wywołanie `solve(with_growth, a.growth, 100.0)` ma odwrócony przedział.
- **Rekomendowana poprawka:** Symulować pełny horyzont (szczególnie przy `cost_growth > 0`), usunąć `low[1] and` (porównując do kosztów w miesiącu `low[1]`) i zabezpieczyć górny kres bisekcji `max(100.0, a.growth)`.

#### [H-38] [financial-model / build_model.py & model.py] 4 błędy logiczne i walidacyjne (`matures` crash, znikające role przy `hire_delay`, `runway` zawyżony o VAT/podatki należne państwu, ignorowany klucz `low`)
- **Pliki i linie:** `skills/financial-model/scripts/build_model.py:118-120, 218-224`, `scripts/model.py:124-129, 221, 242`
- **Kategoria:** Błąd skryptu / Błąd merytoryczny
- **Problem i weryfikacja:** (1) Podanie stringu w `matures` rzuca nieobsłużony `TypeError`, a pola brak w `M.TABLES["funding"]` i szablonach; (2) w `model.py:242` `hire_delay` przesuwa `start`, ale nie `end`, przez co role czasowe (`start=6, end=8` przy `hire_delay=3`) **całkowicie znikają** w scenariuszu `low`; (3) `runway` w `model.py:221` liczy gotówkę brutto bez odjęcia `state` (VAT/podatków należnych urzędowi), zawyżając runway w przykładzie z 4,09 do 4,67 mies.; (4) walidator przepuszcza klucz `"low"` w tabelach planów, choć obliczenia go ignorują.
- **Rekomendowana poprawka:** Dodać `matures` do `M.TABLES["funding"]` i szablonów; przesuwać także `end` o `hire_delay` (lub walidować); w `runway` odjąć `state` (`MAX(0,{cash}-{state})/{burn3}`); usunąć `"low"` z dozwolonych kluczy w `build_model.py:118`.

#### [H-39] [employment-documents / check_contract.py] Przepuszczanie nielegalnych zakazów konkurencji (EE/DE), błędna walidacja okresu próbnego w PL (art. 25 § 2³ KP) i we FR (CDD art. L1242-10)
- **Pliki i linie:** `skills/employment-documents/scripts/check_contract.py:188-194, 290-318, 359, 368-378, 425`
- **Kategoria:** Błąd prawny / Błąd skryptu
- **Problem i weryfikacja:**
  1. `noncompete_months` używa `number_of()` zamiast `read_months()`, więc `"2 years"` w Estonii (limit 12 mies., TLS § 24) parsuje się jako **`2 months` -> `OK`**! Analogicznie `"3 years"` w DE (limit 24 mies.) parsuje się jako `3 months`, a `0` w PL przechodzi bez błędu.
  2. W Polsce przy `next_fixed=true`, `next_fixed_length="18 months"` (≥ 12 mies.) i `probation_extended=true` warunek `elif` jest pomijany, więc skrypt przepuszcza bezprawne wydłużenie okresu próbnego z naruszeniem **art. 25 § 2³ KP**.
  3. We Francji tolerancja `+ 0.05` miesiąca (+1,52 dnia) przepuszcza niezgodne z **Code du travail Art. L1242-10** okresy próbne (np. 5 dni w 1-mies. CDD albo 15 dni w 6-mies. CDD).
- **Rekomendowana poprawka:** Używać `read_months()` dla `noncompete_months` (odrzucać `<= 0`), dodać kontrolę `probation_extended` wewnątrz gałęzi `planned >= 12` dla PL oraz liczyć limity francuskiego CDD dokładnie w dniach bez tolerancji `+ 0.05` mies.

#### [H-40] [cap-table-and-terms / shareholders-agreement / employee-options / founders-agreement] Błędy matematyczno-logiczne w `cap_table.py` (MFN), `check_sha.py`, `option_book.py` (wirtualne OTM) oraz `vesting_schedule.py` (29–31 dnia miesiąca)
- **Pliki i linie:**
  - `skills/cap-table-and-terms/scripts/cap_table.py:124-134`
  - `skills/shareholders-agreement/scripts/check_sha.py:88-94, 344-347, 367-374`
  - `skills/employee-options/scripts/option_book.py:392-403`
  - `skills/founders-agreement/scripts/vesting_schedule.py:52-59`
- **Kategoria:** Błąd skryptu / Błąd merytoryczny
- **Problem i weryfikacja:**
  1. **`cap_table.py` (`resolve_mfn`):** ignoruje dyskonta i `loan_pre`, nadpisuje lepszy własny `cap` gorszym z innego SAFE oraz mutuje dane wejściowe w miejscu.
  2. **`check_sha.py`:** `number()` zamienia 3-cyfrowe ceny akcji jak `"1.250"` na `1250.0` (błąd 1000×!); `same()` wyłącza porównanie liczbowe przy 3-literowych kodach walut (`"40,000 EUR"` vs `"40 000 EUR"` daje fałszywy `ERROR`); `check_terms()` ignoruje niezależnych członków Rady (`independent_seats`) przy ocenie większości założycieli.
  3. **`option_book.py`:** w planach wirtualnych (`virtual=True`) jednostki *out-of-the-money* (`value <= strike`) są wliczane do `claims(value)` jako `n * value`, sztucznie zaniżając cenę udziału i przesuwając próg konwersji preferencji inwestorów.
  4. **`vesting_schedule.py`:** dla startu 29–31 dnia miesiąca (np. `2027-03-31`, cliff 6 mies. = `2027-09-30`) odejście dokładnie w dniu cliffu zwraca `whole_months = 5` i **0% vestingu**, w sprzeczności z własną tabelą harmonogramu.
- **Rekomendowana poprawka:** Naprawić wszystkie cztery funkcje zgodnie z właściwą matematyką (w `vesting_schedule.py` użyć logiki `add_months(start, months) <= end` już obecnej w `option_book.py`).

#### [H-41] [grants-and-programmes / market-and-competitors / idea-validation / exit-or-shutdown / launch-readiness / corporate-compliance] Błędy w 6 skryptach specjalistycznych (`sme_status.py`, `market_size.py`, `eurostat_enterprises.py`, `honest-validation.json`, `liabilities_check.py`, `site_check.py`, `obligations.py`)
- **Pliki i linie:**
  - `skills/grants-and-programmes/scripts/sme_status.py:16-22, 69-75, 98-107` i `references/eligibility-and-state-aid.md:45-58`
  - `skills/market-and-competitors/scripts/market_size.py:104-106, 151-155` i `scripts/eurostat_enterprises.py:95-96, 168-179` oraz `references/data-sources.md:26, 77`
  - `skills/idea-validation/tools/honest-validation.json:126-165`
  - `skills/exit-or-shutdown/scripts/liabilities_check.py:72`
  - `skills/launch-readiness/scripts/site_check.py:76-83, 99, 102-112, 117-123`
  - `skills/corporate-compliance/scripts/obligations.py:165`
- **Kategoria:** Błąd skryptu / Błąd prawny
- **Problem i weryfikacja:**
  1. **`sme_status.py`:** brak kaskadowej reguły agregacji z **art. 6 ust. 2–3 Załącznika do Zalecenia 2003/361/WE** (100% powiązanych z partnerem przed mnożeniem przez udział) oraz brak flagi `--public-25` (art. 3 ust. 4 — udział podmiotów publicznych ≥25% odbiera status MŚP).
  2. **`market_size.py`:** flaga `> 20%` (1 na 5) liczona od TAM (`rows[0]`) zamiast od klientów osiągalnych (`rows[-2]`), przez co przepuszcza własny szablon (21,7% osiągalnych!). **`eurostat_enterprises.py`:** `--years` ignorowane w trybie domyślnym, `--search` przypięte do `geo="EE"`, a `data-sources.md` nie uwzględnia wdrożenia **NACE Rev. 2.1 / PKD 2025** (w mocy od 1.01.2025, koniec okresu przejściowego PKD 2007: 31.12.2026).
  3. **`honest-validation.json`:** po zakończeniu testu na 100 osobach z wynikiem `paid=0` zwraca werdykt `tone: "good"` (*„The test is a sensible size... then begin”*) zamiast porażki poniżej progu.
  4. **`liabilities_check.py:72`:** `.replace(",", "")` zamienia europejski zapis `4200,50` na `420050.0` (100-krotne zawyżenie zadłużenia przy ocenie wypłacalności!).
  5. **`site_check.py`:** sprawdza `/.env` i `/.git` na domenie sprzed przekierowania 301/308 (przeoczając wycieki po redirect na `www.`), szuka flag `Secure`/`HttpOnly` w nazwie/wartości ciasteczka zamiast po średniku i gubi duplikaty nagłówków `Content-Security-Policy` przez `dict(headers)`.
  6. **`obligations.py:165`:** dla niemieckich terminów sprawozdań (`HGB § 267(1)`) wymaga nieprzekroczenia wszystkich **3** progów (`and`) zamiast **2 z 3**, błędnie skracając terminy małym spółkom.
- **Rekomendowana poprawka:** Wdrożyć poprawki logiki w każdym ze wskazanych 7 skryptów/narzędzi (z aktualizacją `data/tool-overrides.json` dla `honest-validation` i aktualizacją `data-sources.md` o NACE Rev. 2.1 / PKD 2025).

---

### 2.4. Dane programów, kalkulatory podatkowe i infrastruktura rdzeniowa

#### [H-42] [tools/founder-social-insurance.json & tools/company-taxes.json] Błędy podatkowe w kalkulatorach: brak drugiej składki zdrowotnej 9% od powołania dla jedynego wspólnika PL sp. z o.o. oraz zaniżenie dywidend UK (płaskie 10,75% bez progów 35,75%/39,35%)
- **Pliki i linie:** `tools/founder-social-insurance.json:186`, `tools/company-taxes.json:214`, `data/tool-overrides.json:2127-2148`
- **Kategoria:** Błąd prawny / Błąd merytoryczny
- **Problem i weryfikacja:**
  1. W Polsce zgodnie z **art. 82 ust. 1–2 i art. 66 ust. 1 pkt 35a u.ś.o.z.** jedyny wspólnik sp. z o.o. pobierający wynagrodzenie z powołania płaci składkę zdrowotną **z obu tytułów** (`650 + income * 0.09`, nie sztywne `650`!). Brak też w nocie zastrzeżenia, że `form == 3` zakłada powołanie (nie UoP/kontrakt menedżerski), a JDG skalę podatkową.
  2. W UK w roku 2026/27 dywidendy mają 3 progi (**10,75% / 35,75% / 39,35%**). Płaska stawka `10,75%` przy 500 000 EUR zysku zaniża podatek o ponad **85 000 EUR** (efektywna stopa 33,1% zamiast ~50%), mimo że parametr `owners` jest już dostępny w kalkulatorze (i użyty dla Holandii).
- **Rekomendowana poprawka:** Poprawić oba wzory w źródłowych narzędziach / `data/tool-overrides.json` i zregenerować pliki przez `python3 scripts/build.py`.

#### [H-43] [data/programmes.json] Zamknięty program `eis-startup-grant` (Estonia) oraz nieaktualny warunek wieku firmy w `gruendungsstipendium-nrw` (od 1.10.2026 tylko PRZED założeniem firmy)
- **Pliki i linie:** `data/programmes.json:2815-2846` (`eis-startup-grant`), `data/programmes.json:2370-2400` (`gruendungsstipendium-nrw`)
- **Kategoria:** Nieaktualny stan prawny / Błąd merytoryczny
- **Problem i weryfikacja:**
  1. Estoński **EIS Start-up Grant (*Starditoetus*)** jest na grudzień 2026 r. **zamknięty** (wyczerpana alokacja 2024–2026).
  2. W **Gründungsstipendium NRW** od **1 października 2026 r.** zniesiono dopuszczalność firm do 12 miesięcy — wniosek musi zostać złożony **przed formalną rejestracją firmy**; sugestia *„How old the company may be”* naraża założyciela na trwałą dyskwalifikację.
- **Rekomendowana poprawka:** Usunąć lub oznaczyć jako zamknięty `eis-startup-grant` (ew. dodać cykliczny *EIS Grant for Deep Tech Start-up Business Development Projects*); w `gruendungsstipendium-nrw` zaktualizować `who` i `check` o wymóg aplikowania przed założeniem firmy.

#### [H-44] [scripts/document.py, scripts/programmes.py, scripts/validate.py, startup-navigator, skill-authoring] 5 kluczowych defektów infrastruktury i routingu
- **Pliki i linie:**
  - `scripts/document.py:424-427, 823-824, 1032`
  - `scripts/programmes.py:59, 68, 76-85`
  - `scripts/validate.py:17-24, 72-91, 162-204`
  - `skills/startup-navigator/references/skill-map.md:115, 117, 138-179` i `tools/stage-quiz.json:35-53, 126-132`
  - `skills/skill-authoring/SKILL.md:55` i `catalog/skills.json:94`
- **Kategoria:** Błąd skryptu / Niespójność / Naruszenie `AUTHORING.md`
- **Problem i weryfikacja:**
  1. **`document.py`:** dla wszystkich szablonów nieangielskich (w tym 55 PL) generuje w Markdownie zepsuty baner `Status: draft. Projekt. Wymaga sprawdzenia...`, psuje `compare` (fałszywy diff) i nie rozpoznaje polskiego `Status: projekt` w `prepare()`.
  2. **`programmes.py`:** zwraca 0 wyników dla `--region belgium` (bo w danych jest `Belgium (Flanders)`), `--region poland`, `--region polska` i polskich nazw krajów (`--region łotwa`), rzuca `ValueError` na nieznany region i wypisuje angielskie etykiety przy `--lang pl`.
  3. **`validate.py`:** ślepe punkty walidatora — `NO_FIGURES` sprawdza tylko 5 z 71 skilli; przepuszcza `http://` (27 linków), nieoficjalne mirrory prawne (`gdpr-info.eu`, `artificialintelligenceact.eu`), zepsuty YAML (`specialist-review/SKILL.md`), wypełnione `_status` w przykładach, brak `Status: draft` w `assets/*.md` i rozbieżność z `marketplace.json`.
  4. **`startup-navigator`:** w tabeli „Where each skill writes” brakuje **17 z 71 skilli** i 4 całych katalogów (`contracts/`, `customers/`, `security/`, `support/`); `skill-map.md:117` wymienia nieistniejące narzędzie `accelerator-or-incubator`; `stage-quiz.json` blokuje solo foundera przed etapem `build` bez założenia spółki (sprzeczność ze `stage-gates.md:24`).
  5. **`skill-authoring`:** `SKILL.md:55` nakazuje uruchomić narzędzie `what-to-delegate-to-ai`, którego nie ma w `skills/skill-authoring/tools/` (brak w `catalog/skills.json:94`).
- **Rekomendowana poprawka:** Naprawić lokalizację statusu w `document.py`, obsługę nazw krajów i `--lang pl` w `programmes.py`, rozszerzyć walidacje w `validate.py`, uzupełnić `skill-map.md` (i `stage-quiz.json`) oraz dodać `what-to-delegate-to-ai` do `catalog/skills.json` dla `skill-authoring` (lub poprawić krok 1 w `SKILL.md:55`).

---

## 3. Usterki średniego priorytetu (`MEDIUM`)

### 3.1. Prawo UE i 6 państw rdzeniowych (PL, DE, FR, NL, EE, UK)

#### [M-01] [ai-act-check] Pominięcie ulg karnych dla small mid-caps (art. 99 ust. 6a po (UE) 2026/1744) oraz błędne odesłanie do `Art. 113(a) as amended` dla zakazów z 2.12.2026
- **Pliki i linie:** `skills/ai-act-check/references/duties-and-dates.md:27, 56-74` vs `sources.extra.json:14`
- **Problem:** Digital Omnibus on AI `(UE) 2026/1744` dodał **art. 99 ust. 6a** (zasada *lower-of* dla SMCs, ale **wyłącznie** dla ust. 4 i 5, **nie** dla zakazanych praktyk z ust. 3) — `duties-and-dates.md` to pomija mimo wzmianki w `sources.extra.json:14`. Nadto wiersz 27 mylnie wskazuje `Art. 113(a) as amended` (datowany na 2.02.2025) zamiast przepisu intertemporalnego dla nowych zakazów z art. 5(1)(ba)/(bb) (2.12.2026).
- **Poprawka:** Dodać wiersz SMCs (art. 99 ust. 6a z wyłączeniem ust. 3) i poprawić odesłanie w wierszu 27.

#### [M-02] [ai-agent-liability / cyber-resilience-act] Nieaktualny status projektów transpozycji dyrektywy produktowej (UE) 2024/2853 we Francji i Estonii oraz wygasły okres przejściowy art. 50 ust. 2 AI Act
- **Pliki i linie:** `skills/ai-agent-liability/references/product-liability.md:62-63`, `references/consumers-data-payments.md:62`, `SKILL.md:49`; `skills/cyber-resilience-act/references/product-liability-and-updates.md:40-41`
- **Problem:** (1) We Francji 25.11.2026 wniesiono projekt DDADUE (Senat nr 192, art. 25), a w Estonii 26.11.2026 wniesiono projekt `1113 SE` do Riigikogu (zapisy „No bill” są nieaktualne). (2) Okres przejściowy z art. 111(4) AI Act dla art. 50(2) wygasł **2.12.2026**, więc `check the transition` w `consumers-data-payments.md:62` jest nieaktualne. (3) `ai-agent-liability/SKILL.md:49` odwołuje się do `startup/profile.md` zamiast `startup/brief.md` (ten sam błąd występuje w `skills/specialist-review/SKILL.md:62`).
- **Poprawka:** Zaktualizować status FR/EE dla PLD, zamknąć wzmiankę o okresie przejściowym art. 50(2) i zamienić `startup/profile.md` na `startup/brief.md` w obu `SKILL.md`.

#### [M-03] [cyber-resilience-act] Mylący opis licznika 48 h na platformie ENISA SRP względem ustawowego terminu 72 h z art. 14 CRA
- **Pliki i linie:** `skills/cyber-resilience-act/references/reporting-article-14.md:40`
- **Problem:** Zdanie *„After the early warning the platform counts 48 hours to the notification, which equals 72 hours in total”* jest fałszywe, gdy wczesne ostrzeżenie wysłano wcześniej niż w 24. godzinie (np. po 3 godz. -> licznik SRP wygasa po 51 godz., a ustawowy termin art. 14(2)(b)/(4)(b) to zawsze 72 h od powzięcia wiedzy).
- **Poprawka:** Wyraźnie odróżnić pomocniczy licznik SRP (48 h od early warning) od wiążącego terminu ustawowego 72 h od *awareness*.

#### [M-04] [incident-and-breach-response] Niekompletny opis polskich terminów przejściowych nowelizacji uKSC (Dz.U. 2026 poz. 252)
- **Pliki i linie:** `skills/incident-and-breach-response/references/other-regimes.md:39`
- **Problem:** Wskazano wyłącznie 12-miesięczny termin art. 33 ust. 1 (do 3.04.2027), pomijając wcześniejsze terminy z 2026 r. (m.in. wniosek o wpis do wykazu podmiotów kluczowych/ważnych do października 2026 r. oraz przejście dawnych OUK na nowy tryb z art. 33 ust. 4).
- **Poprawka:** Dopisać datę wejścia w życie (3.04.2026) i rozdzielić wcześniejszy obowiązek wpisu do wykazu / dawnych OUK od terminu 3.04.2027 na wdrożenie głównych obowiązków SZBI.

#### [M-05] [privacy-policy / cookie-consent / web-analytics / waitlist] Nieaktualny status holenderskiej nowelizacji art. 5 UAVG (`Stb. 2026, 154` w mocy od 1.09.2026), braki dla PL PKE (UKE/UODO, art. 399 ust. 1 pkt 3) i EE (§ 103¹ ESS) oraz nazwa Information Commission w UK
- **Pliki i linie:** `skills/privacy-policy/references/country-layer.md:26, 51-52`, `skills/cookie-consent/references/law-by-country.md:22, 32-35`, `skills/web-analytics/references/consent-and-law.md:65`, `skills/waitlist/references/legal-basis.md:103, 107-108`
- **Problem:**
  1. Holenderski znowelizowany **art. 5 UAVG** (`Stb. 2026, 154`, dekret `Stb. 2026, 196`) **wszedł w życie 1 września 2026 r.** (`privacy-policy` nadal każe sprawdzać datę, wbrew `consent-and-forms`).
  2. W Polsce podział kompetencji jest ustawowy (**Prezes UKE** — art. 398, 399, 444–446 PKE; **Prezes UODO** — RODO); `cookie-consent` pomija trzeci warunek legalności z **art. 399 ust. 1 pkt 3 PKE** (brak zmian konfiguracyjnych), a `waitlist` pomija Prezesa UKE.
  3. W `waitlist` Estonia (§ 103¹(1) opt-in dla osób fizycznych/FIE vs § 103¹(2) opt-out dla osób prawnych) została oznaczona jako niezweryfikowana, a przy UK pominięto podniesienie kar PECR z 5.02.2026 r. (DUAA 2025).
  4. `web-analytics/references/consent-and-law.md:65` używa dawnej nazwy `Information Commissioner` po 30.09.2026 r. (Information Commission).
- **Poprawka:** Zsynchronizować wszystkie cztery pliki z aktualnym stanem z grudnia 2026 r.

#### [M-06] [returns-and-refunds / launch-compliance-check / terms-of-service] Drobne nieścisłości w DE (§ 475e(5) BGB, orzecznictwo § 312k BGB bez logowania), PL (art. 7 pkt 2 UŚUDE, ustawa DSA `Dz.U. 2026 poz. 1296`) oraz zakodowane kwoty grzywien
- **Pliki i linie:** `skills/returns-and-refunds/references/country-layer.md:62` (`sources.extra.json:210-214`), `skills/launch-compliance-check/references/local-rules.md:72, 150`, `skills/terms-of-service/references/country-layer.md:20, 54, 79, 87`, `references/platform-duties.md:55`
- **Problem:**
  1. W Niemczech 12-miesięczne przedłużenie rękojmi po naprawie wynika z **§ 475e Abs. 5 BGB** (a nie § 475 BGB, który dotyczy obowiązku informacyjnego w ust. 4).
  2. Wyroki **OLG Köln (10.01.2025, 6 U 62/24)** i **KG Berlin (18.11.2025, 5 UKL 10/25)** jednoznacznie zakazały bramki logowania przed przyciskiem z § 312k BGB (nie jest to już kwestia *„to confirm”*).
  3. W `launch-compliance-check:150` polski art. 7 pkt 2 UŚUDE w kolumnie „Cancel online” mylnie sugeruje przycisk rezygnacji z subskrypcji w stylu DE/FR.
  4. W `terms-of-service/references/platform-duties.md:55` polska ustawa wyznaczająca Prezesa UKE na Koordynatora DSA została już ogłoszona jako **Dz.U. 2026 poz. 1296** (w mocy od 6.11.2026 r.); ponadto `country-layer.md:20, 54, 79, 87` podaje zakodowane na sztywno krajowe kwoty grzywien bez etykiety „Historical figure” (naruszenie `AUTHORING.md`).
- **Poprawka:** Poprawić cytowania (§ 475e(5) BGB, OLG Köln/KG Berlin, Dz.U. 2026 poz. 1296), doprecyzować art. 7 pkt 2 UŚUDE i usunąć lub oznaczyć jako historyczne kwoty grzywien w `terms-of-service`.

#### [M-07] [onboarding-and-retention / customer-support / ai-for-founders] Luki krajowe: DE § 312k BGB (BGH I ZR 161/24 i aplikacje mobilne), FR art. L. 215-3 (*non-professionnels*), PL art. 7aa u.p.k., ES Ley 10/2025 oraz UK DUAA 2025 (art. 22A–22D UK GDPR)
- **Pliki i linie:** `skills/onboarding-and-retention/references/cancellation-and-win-back.md:34-35, 41, 43, 64`, `skills/customer-support/references/law-contact-and-complaints.md:32, 39, 43`, `skills/ai-for-founders/references/data-rules.md:176`
- **Problem:** (1) Wyrok **BGH z 22.05.2025 (I ZR 161/24, *OTTO UP Plus*)** rozciągnął § 312k BGB także na odpłatne umowy na czas określony opłacane jednorazowo z góry (oraz bezpośrednią sprzedaż w aplikacjach mobilnych). (2) We Francji **art. L. 215-3 Code de la consommation** rozciąga art. L. 215-1 i L. 215-1-1 na *non-professionnels* (wyjaśnia pole firmowe w formularzu). (3) W `customer-support` dla PL brak numeru **art. 7aa u.p.k.** (przedsiębiorca na prawach konsumenta), a dla Hiszpanii pomieszano terminy art. 21.3 TRLGDCU (15 dni) z art. 17 Ley 10/2025 (15 dni roboczych / 5 dni dla rozliczeń; okres przejściowy kończy się 28.12.2026). (4) W `ai-for-founders` wiersz `uk` pomija reformę **art. 22A–22D UK GDPR** (od 5.02.2026) i **s. 164A DPA 2018** (od 19.06.2026) z DUAA 2025.
- **Poprawka:** Uzupełnić wskazane sekcje krajowe we wszystkich trzech skillach.

#### [M-08] [ip-and-open-source] Pominięcie przepisu szczególnego `§ 32(5)` estońskiej AutÕS dla programów komputerowych pracowników
- **Pliki i linie:** `skills/ip-and-open-source/references/ownership-by-country.md:36, 95-96`
- **Problem:** Sekcja dla Estonii cytuje wyłącznie `§ 32(1)` AutÕS i podaje „Same rule” dla kodu i pozostałych utworów. Dla oprogramowania i baz danych obowiązuje osobny **§ 32(5) AutÕS** (pracownik zachowuje prawa autorskie, a pracodawca dostaje z mocy ustawy licencję wyłączną *ainulitsents*).
- **Poprawka:** Rozdzielić oprogramowanie/bazy danych (§ 32(5)) od innych utworów (§ 32(1) i § 32(3)) w tabeli i opisie Estonii.

#### [M-09] [startup-taxes-europe] Nieścisłości w VAT (1 vs 2 dowody z art. 24b/24f rozp. 282/2011; SME VAT), polskim ZUS (uchwała SN III UZP 8/23, odrębna składka zdrowotna z art. 81 ust. 2za) oraz KSeF (brutto w art. 145m, odroczenie kar z art. 106ni do 2028 r.)
- **Pliki i linie:** `skills/startup-taxes-europe/SKILL.md:95, 103`, `references/vat-cross-border.md:53-55, 86`, `references/founder-social-insurance.md:65-66, 114`, `references/e-invoicing-by-country.md:30, 40`
- **Problem:** (1) Do €100 000 sprzedaży TBE wystarczy **1** dowód lokalizacji od podmiotu trzeciego (art. 24b/24f rozp. 282/2011, jak w `payments-europe`); w schemacie SME VAT pominięto warunek roku poprzedniego (art. 284(2)(a)), termin 15 dni roboczych (art. 284b) i możliwość terytorialnego łączenia z OSS. (2) W PL **uchwała SN III UZP 8/23 z 21.02.2024 r.** wyłączyła wspólnika 99% w dwuosobowej sp. z o.o. z ZUS jedynego wspólnika; ponadto jedyny wspólnik płaci odrębną, sztywną składkę zdrowotną 9% od 100% przeciętnego wynagrodzenia (**art. 81 ust. 2za u.ś.o.z.**). (3) W KSeF limit ulgi art. 145m (wygasającej 31.12.2026) to 10 000 zł **brutto**, a kary z **art. 106ni** odroczono (`Dz.U. 2026 poz. 1745`) do 1.01.2028 r. przy zachowaniu obowiązku KSeF w 2027 r.
- **Poprawka:** Doprecyzować wszystkie trzy pliki referencyjne i `SKILL.md`.

#### [M-10] [payments-europe / pricing / positioning] Brak numerów artykułów dla zakazu dopłat za karty (PSD2 art. 62(4)), geoblokowania (Rozp. (UE) 2018/302 art. 3, 4(1)(b), 5 — w tym wyłączenia praw autorskich!), *Loi Toubon* (art. 2), certyfikacji RODO (art. 42 Europrivacy) oraz pakietu PSD3/PSR
- **Pliki i linie:** `skills/payments-europe/references/checkout-law-and-texts.md:86-87`, `references/sca-subscriptions-and-trials.md:7`; `skills/pricing/references/eu-price-display.md:38-39, 147`; `skills/positioning/references/category-and-europe.md:57, 77, 103, 106`
- **Problem:** Powoływanie portalu *Your Europe* zamiast artykułów aktów prawnych (naruszenie `AUTHORING.md`), pominięcie wyłączenia utworów chronionych prawem autorskim w art. 4(1)(b) Rozporządzenia o geoblokowaniu i rozróżnienia cen na odrębnych witrynach krajowych, brak informacji o przyjęciu PSD3/PSR w PE 15.12.2026 r., mylące „no such general certification” wobec zatwierdzonej przez EDPB pieczęci **Europrivacy (art. 42 RODO)**, czas przyszły dla Dyrektywy (UE) 2024/825 oraz opisanie ustawowego wymogu **art. 2 *Loi Toubon* (Loi n° 94-665)** jako „expected”.
- **Poprawka:** Dopisać podstawy ustawowe i zaktualizować sformułowania we wszystkich trzech skillach.

#### [M-11] [first-hire / employment-documents / employee-options] Luki krajowe HR i ESOP: DE NachwG BEG IV w `first-hire`, UK ERA 2025 (czas dokonany przed 1.01.2027 i 6 mies. na trybunał od 1.10.2026) oraz limit 4 lat umów terminowych (SI 2002/2034 reg. 8), NL art. 7:610aa BW (od 31.12.2026) i koniec *soft landing* Wet DBA (1.01.2027), FR 2 dni po *entretien préalable* (art. L1232-6), EE TuMS § 48(5³) (wyłącznie osoby fizyczne i 100% sprzedaży udziałów przy wcześniejszym wyjściu)
- **Pliki i linie:** `skills/first-hire/references/hiring-law-by-country.md:25, 29`, `references/onboarding-feedback-letting-go.md:80, 83`, `references/contractor-or-employee.md:36`; `skills/employment-documents/references/limits-by-country.md:31`, `scripts/check_contract.py:290-291`; `skills/employee-options/references/tax-by-country.md:83-94`, `assets/option-plan.example.json:38`
- **Problem:** Pięć zweryfikowanych rozbieżności/luk krajowych: (1) `first-hire` nadal pisze „in writing” dla DE NachwG zamiast *Textform* po BEG IV; (2) w UK *unfair dismissal* (6 mies.) i zniesienie limitu wchodzą **1.01.2027** (nie czas przeszły w grudniu 2026), termin do trybunału to **6 miesięcy** od 1.10.2026, a kolejne umowy terminowe w UK przechodzą w bezterminową po **4 latach** (`SI 2002/2034 reg. 8`); (3) w NL **art. 7:610aa BW** (`Stb. 2026, 158/207`) wchodzi w życie **31.12.2026**, a *soft landing* dla *verzuimboetes* wygasa **1.01.2027**; (4) we FR pismo wypowiadające można wysłać dopiero po **2 dniach roboczych** od rozmowy (**art. L1232-6**); (5) w Estonii 3-letnia ulga opcyjna (**TuMS § 48(5³)**) obejmuje wyłącznie **osoby fizyczne** (nie spółki OÜ kontraktorów), a wyjątek wcześniejszego Exitu wymaga zbycia **100% udziałów** (częściowy Exit >50% jak w `option-plan.example.json:38` uruchamia pełny podatek pracodawcy).
- **Poprawka:** Zaktualizować wskazane sekcje krajowe i `check_contract.py` (limit 4 lat dla UK).

#### [M-12] [exit-or-shutdown / cofounder-conflict / corporate-compliance / company-formation] Luki korporacyjne w 6 krajach: PL likwidacja sp. z o.o. (art. 246/270 KSH) i uproszczone rozwiązanie P.S.A. (art. 300¹²² KSH), przedłużenie NL *turboliquidatie* do 15.11.2027, niepotwierdzone terminy ustawowe EE/NL/FR, sprzeczność dot. NL BW 2:196 w `company-formation` i niuanse art. 15 § 1 vs art. 210 / 230 KSH
- **Pliki i linie:** `skills/exit-or-shutdown/references/closing-by-country.md:33, 41, 67`; `skills/cofounder-conflict/references/country-filings.md:16-18, 43, 47, 52, 54`, `scripts/exit_deadlines.py:48-61`; `skills/corporate-compliance/references/beneficial-owners.md:13`, `scripts/obligations.py:42, 91`; `skills/company-formation/references/legal-forms-by-country.md:107`, `references/decision-rules.md:62`, `references/incorporation-documents.md:174`, `assets/shareholders-resolution.pl.html:64`, `assets/founder-loan.pl.html:18-19`
- **Problem:** (1) Brak konkretnych przepisów KSH (art. 246 § 1–2, art. 270 pkt 2 i 2¹) oraz uproszczonego przejęcia majątku P.S.A. (art. 300¹²² KSH) w `exit-or-shutdown`. (2) Holenderska *Tijdelijke wet transparantie turboliquidatie* została przedłużona do **15 listopada 2027 r.** (3) Ustawowe terminy są znane: **EE UBO = 30 dni** (`RahaPTS § 77(5)`), **NL KVK = 1 tydzień** (`Handelsregisterwet art. 20(1)`, nie tylko zmiana adresu!), **FR rejestracja zbycia akcji = 1 miesiąc** (`CGI art. 635`). (4) Wewnętrzna sprzeczność w `company-formation` (twierdzi, że nie otwarto źródła dla formy notarialnej w NL, mimo otwarcia `BW 2:196` w tym samym skillu). (5) W uwagach do art. 15 § 1 KSH warto oddzielić ostrożnościowy charakter uchwały przy pożyczce *dla* spółki od bezwzględnej nieważności z art. 210 KSH i braku nieważności z art. 230 KSH.
- **Poprawka:** Uzupełnić brakujące artykuły i terminy oraz usunąć sprzeczność w `company-formation`.

#### [M-13] [pitch-deck / shareholders-agreement / cap-table-and-terms / grants-and-programmes / fundraising-strategy] Luki kapitałowe i grantowe: PL art. 37a–37b ustawy o ofercie po EU Listing Act (5.06.2026) i P.S.A., FR SAS (art. L227-13–19 i L228-91–92 zamiast `legalstart.fr`), FR ACRE (LFSS 2026) i JEI/JEII (LFSS 2025/LF 2026), UK EIS ASA (`VCM12025`) i zapowiedź same-day SEIS+EIS od 6.04.2027, aktualizacje EIC Accelerator (*dual-use*, miesięczne partie) i zamknięcie UK Smart Grants
- **Pliki i linie:** `skills/pitch-deck/references/europe-and-law.md:40, 85`; `skills/shareholders-agreement/references/articles-and-form.md:79-89`, `assets/shareholders-agreement.html:14`; `skills/cap-table-and-terms/references/convertibles.md:79, 82`, `references/standard-documents.md:45`; `skills/grants-and-programmes/references/eu-programmes.md:27-97`, `references/france.md:39-55`, `references/united-kingdom.md:10-22, 30-46`; `skills/fundraising-strategy/references/money-in-europe.md:77-86`
- **Problem:** (1) Zwolnienie prospektowe 12/5 mln EUR z Listing Act `(UE) 2024/2809` (od 5.06.2026) dotyczy tylko ofert krajowych bez paszportu UE; PL art. 37a–37b podlegają nowelizacji i należy dodać P.S.A. obok S.A. (2) Zamiast komercyjnego `legalstart.fr` powołać wprost **Code de commerce art. L227-15** (nieważność zbycia wbrew statutowi), **art. L227-19** (jednomyślność tylko dla L227-13 i L227-17, już nie dla L227-14/L227-16!) oraz **art. L228-91–92** dla BSA AIR. (3) Francuska **LFSS 2026** zniosła automatyzm ACRE (obowiązkowy wniosek do URSSAF w 60 dni, próg 25%, wpływ na ARCE), a LFSS 2025 / LF 2026 podniosły próg B+R w JEI do 20% i dodały JEII. (4) W UK dla EIS ASA obowiązuje **`HMRC VCM12025`** (ta sama 6-mies. pułapka longstopu co `VCM33025` dla SEIS), a zasada same-day SEIS+EIS wejdzie w życie **6 kwietnia 2027 r.** (do 5.04.2027 nadal obowiązuje kolejność SEIS przed EIS). (5) W EIC Accelerator w WP 2026–2027 kwalifikują się technologie **dual-use**, a short proposals grupowane są miesięcznie; w UK Smart Grants zostały oficjalnie **zamknięte** w formule sektorowo-otwartej (nie tylko „paused”).
- **Poprawka:** Zaktualizować wymienione pliki referencyjne zgodnie ze stanem na koniec grudnia 2026 r.

#### [M-14] [landing-page / accessibility-check / domain-and-email / app-store-launch] Luki prawne i techniczne stron, domen i sklepów aplikacji
- **Pliki i linie:** `skills/landing-page/references/legal-footer.md:64, 84-107`; `skills/accessibility-check/references/law-eaa-and-countries.md:42-46, 53-54`; `skills/domain-and-email/references/bulk-sender-rules.md:44`, `references/choosing-a-domain.md:78-86, 100-103, 170`, `sources.extra.json:6, 23`; `skills/app-store-launch/SKILL.md:14-16`, `catalog/skills.json`, `references/law-and-countries.md:12`
- **Problem:**
  1. `landing-page`: brak numerów ustaw dla UK (`SI 2008/495 regs. 6-7`, `SI 2002/2013 reg. 6`), NL (`BW art. 3:15d`, `Handelsregisterwet art. 27`), EE (`ÄS § 15(2)`, `InfoTS § 4`) i DE (`§ 18 Abs. 2 MStV` dla blogów).
  2. `accessibility-check`: brak nazwy ogólnoniemieckiego organu BFSG (**MLBF, Magdeburg, `mlbf-barrierefrei.de`**), brak pełnego podziału francuskiego (art. L. 412-13, DGCCRF/ARCOM/ARCEP/Banque de France) oraz brak nazwania opublikowanej we wrześniu 2026 r. normy **EN 301 549 V4.1.1** (WCAG 2.2 AA, oczekującej na cytowanie w OJEU obok V3.2.1).
  3. `domain-and-email`: Microsoft Outlook.com odrzuca `550 5.7.515` bezpośrednio już od **5 maja 2025 r.** (nie „wysyła do Junk”); nieuzupełnione zasady rejestracji `.pl`/`.nl`/`.uk`/`.de` oraz oparcie się na ICANN Transfer Policy z 2016 r. zamiast wersji z 21.02.2024 (obowiązkowej od 21.08.2025).
  4. `app-store-launch`: w `catalog/skills.json` ma tylko `"consult": "lawyer"`, mimo że workflow wymaga także księgowego (`lawyer-and-accountant.md`); w `law-and-countries.md:12` brak rozróżnienia, że P.O. Box jako adres DSA Trader dotyczy wyłącznie kont Apple *Individual* (konta *Organization* biorą adres fizyczny z D-U-N-S).
- **Poprawka:** Uzupełnić wskazane sekcje i zmienić `"consult"` dla `app-store-launch` na `"lawyer, accountant"`.

#### [M-15] [idea-validation / community-and-support / startup-ideas / market-and-competitors / founder-wellbeing] Luki krajowe i informacyjne w skillach początkowych
- **Pliki i linie:** `skills/idea-validation/references/legal-tests-europe.md:125, 130`; `skills/community-and-support/references/ask-and-judge.md:86`, `references/countries.md:22`; `skills/startup-ideas/references/where-to-look.md:86`; `skills/market-and-competitors/references/company-registers.md:30-35, 54, 78`; `skills/founder-wellbeing/references/helplines.md:30-45, 67-76`
- **Problem:**
  1. `idea-validation`: dla PL niezweryfikowane pytania zamiast konkretów (art. 38a u.p.k., działalność nierejestrowana — limit kwartalny 225% od 1.01.2026, art. 398 PKE); dla UK brak reżimu subskrypcji DMCCA 2024 (od 1.01.2027).
  2. `community-and-support`: przy wycieku danych odsyła błędnie do `launch-readiness` zamiast `incident-and-breach-response`; dla polskiej NPP nie wskazuje wprost art. 4 ust. 1 ustawy (JDG niezatrudniająca w ostatnim roku jako pomoc *de minimis*).
  3. `startup-ideas`: pomija wyłączenie mikroprzedsiębiorstw usługowych z EAA (art. 4 ust. 5 Dyrektywy (UE) 2019/882).
  4. `market-and-competitors`: brak linku do darmowej przeglądarki eKRS (`ekrs.ms.gov.pl/rdf/pd/search_df`) i CEIDG; we Francji bezpłatność RNE i poufność z **art. L232-25** oznaczone jako niepotwierdzone; w UK brak informacji o **wstrzymaniu obowiązku P&L dla małych firm (październik 2026)**; dla UBO brak sygnatury TSUE C-37/20 & C-601/20 i art. 12 AMLD6 (UE) 2024/1640.
  5. `founder-wellbeing`: godziny estońskiej Eluliin `655 8088` to **19:00–07:00**, bezpłatny numer alternatywny w NL to **`0800-0113`**, polski **`116 123`** działa 24/7 i warto go wpisać do tabeli (oraz zaktualizować wejście polskich CZP na stałe do koszyka NFZ od 1.01.2027), a brytyjskie **NHS 111** (opcja zdrowia psychicznego) obejmuje też **Walię i Szkocję** (odrębną ścieżkę ma tylko Irlandia Północna).
- **Poprawka:** Zaktualizować wymienione pliki referencyjne i źródła.

---

### 3.2. Szablony umów EN/PL i `DOCUMENTS.md`

#### [M-16] [ip-and-open-source / b2b-contracts / first-hire / employment-documents / shareholders-agreement / founders-agreement / company-formation / corporate-compliance] 8 średnich usterek w polskich szablonach `.pl.html`
- **Pliki i linie:**
  1. `skills/ip-and-open-source/assets/ip-assignment.pl.html:97-101` — bezwzględny zakaz wypowiedzenia licencji na czas trwania praw bez ostrzeżenia o imperatywnym **art. 365¹ KC** w zw. z art. 68 ust. 2 PrAut (ryzyko nieważności).
  2. `skills/b2b-contracts/assets/{saas-agreement,pilot-agreement,design-partner-letter}.pl.html` (`125`, `95`, `47`) — licencje na `feedback` na czas nieoznaczony bez umownego okresu wypowiedzenia są wypowiadalne na rok naprzód z **art. 68 ust. 1 PrAut**.
  3. `skills/first-hire/assets/contractor-agreement.pl.html:109-110, 115` — jednostronne „wypowiedzenie bez podania przyczyny” przez obie strony w wariancie `contract_type=dzielo` jest sprzeczne z istotą umowy rezultatu (art. 627 / 644 KC) i stwarza ryzyko reklasyfikacji przez ZUS/PIP na umowę o świadczenie usług (art. 750 KC).
  4. `skills/employment-documents/assets/employment-contract.pl.html:29` i `.pl.example.json:16` — klauzula dla art. 25¹ § 4 KP nazywa wszystkie 4 wyjątki „przyczyną obiektywną” (myląc pkt 1–3, w tym zastępstwo, z pkt 4 wymagającym zgłoszenia do PIP w 5 dni z § 5).
  5. `skills/shareholders-agreement/assets/shareholders-agreement.pl.html:172` — nota sugeruje możliwość pełnego wyłączenia w umowie sp. z o.o. drogi sądowej z **art. 182 § 3 KSH** (w doktrynie niedopuszczalne jako tworzenie „więźniów spółki”).
  6. `skills/founders-agreement/assets/founders-agreement.pl.html:240, 255, 324-332` — Załącznik nr 4 ma podpis „Przyjęto w imieniu pozostałych stron”, ale w samej umowie brak pełnomocnictwa (art. 99 § 1 i art. 103 KC).
  7. `skills/company-formation/assets/founder-loan.pl.html:74` (i `.html:75`) — bezwarunkowe pole `consent_date` mimo braku wymogu uchwały przy drobnej pożyczce od wspólnika spoza zarządu; `board-resolution.pl.html:48` pomija skrócony **7-dniowy** termin NIP-8 dla płatnika składek ZUS (art. 5 ust. 2c ustawy o NIP).
  8. `skills/corporate-compliance/assets/annual-resolution.pl.html:40, 61` — brak 6-miesięcznego horyzontu testu wypłacalności P.S.A. (**art. 300¹⁵ § 5 KSH**) oraz myląca sugestia pominięcia absolutorium w jednoosobowej sp. z o.o. (art. 231 § 2 pkt 3 vs art. 244 KSH).
- **Poprawka:** Wprowadzić wskazane korekty w odpowiednich szablonach `.pl.html` (w tym rozdzielić `data-if` dla `dzielo` vs `uslugi` w `contractor-agreement.pl.html` i dla `resolution_attached` w `founder-loan.pl.html`).

#### [M-17] [cap-table-and-terms / founders-agreement / shareholders-agreement] 18 nieescapowanych znaków `&` w atrybutach HTML `data-if`
- **Pliki i linie:** `skills/cap-table-and-terms/assets/term-sheet.pl.html:138-139`, `skills/founders-agreement/assets/founders-agreement.pl.html:213-214`, `skills/shareholders-agreement/assets/shareholders-agreement.pl.html:75-76, 105, 146, 198, 216-218, 224, 230-231, 235, 324, 458`
- **Problem:** Surowe `&` zamiast encji `&amp;` (niepoprawny HTML5/XML).
- **Poprawka:** Zamienić wszystkie 18 wystąpień `&` w atrybutach `data-if` na `&amp;`.

#### [M-18] [partnerships-and-expansion] Brak noty o formie pisemnej dla polskiej licencji na znak towarowy (art. 163 ust. 1 w zw. z art. 76 ust. 1 PWP), przejęcia długu (art. 522 KC) i prorogacji (art. 46 § 1 KPC) w `partner-agreement.html`
- **Pliki i linie:** `skills/partnerships-and-expansion/assets/partner-agreement.html:74-77, 98-100`
- **Problem:** Wzorzec wymienia prawo polskie jako pierwszy przykład w placeholderze i udziela wzajemnej licencji na znak towarowy oraz zgody na przejęcie umowy przy zbyciu przedsiębiorstwa, dopuszczając „electronic form included” bez ostrzeżenia o rygorze nieważności formy pisemnej/QES w Polsce.
- **Poprawka:** Dodać `<aside class="note">` przy klauzulach `brand` i `final`.

#### [M-19] [yc-application / fundraising-strategy / grants-and-programmes / accelerator-selection / customer-support / pricing] Braki linii statusu `Status: draft...` w szablonach `assets/*.md` oraz nieuzasadnione `--review none` w `pricing/SKILL.md`
- **Pliki i linie:** `skills/yc-application/assets/application-draft.md:1`, `skills/fundraising-strategy/assets/investor-update-template.md:1`, `skills/grants-and-programmes/assets/{shortlist,calendar,review-sheet}.md:1`, `skills/accelerator-selection/assets/comparison.md:1`, `skills/customer-support/assets/chatbot-rules.md:1-6`, `skills/pricing/SKILL.md:153`
- **Problem:** Skille mają w katalogu `"consult": "lawyer"` lub `"lawyer, accountant"`, ale wskazane szablony (w tym publikowane komunikaty bota AI i dokumenty wysyłane inwestorom/YC) pomijają wymagany przez `docs/AUTHORING.md:80-91` nagłówek `Status: draft...`. Ponadto `pricing/SKILL.md:153` zaleca `--review none` przy eksporcie cennika/notatki pilotażowej do PDF dla klienta.
- **Poprawka:** Dodać linię `Status: draft...` w wymienionych plikach i usunąć `--review none` dla dokumentów zewnętrznych w `pricing/SKILL.md:153`.

---

### 3.3. Skrypty i narzędzia

#### [M-20] [b2b-contracts / contract-review / specialist-review / data-act-and-switching / cyber-resilience-act / incident-and-breach-response] 6 usterek walidacji w skryptach prawno-operacyjnych
- **Pliki i linie:**
  1. `skills/b2b-contracts/scripts/deal_pack.py:292-295, 315-317` — nie sprawdza łącznej sumy `acceptance_days + reminder_acceptance_days > 30` (PL art. 9 ust. 1 u.p.n.o.) oraz parsuje `incident_hours` funkcją `days()` (dla `"4 days"` zwraca `4` zamiast `96` godz., przeoczając limit 72 h RODO!).
  2. `skills/contract-review/scripts/contract_scan.py:86` — wzorce prompt injection `TO_AI` nie wykrywają frazy `ai systems?` / `ai models?` (nie wykrywają własnego testu `evals.json:77`!).
  3. `skills/specialist-review/scripts/review_pack.py:183, 193` — nie wykrywa nowo skopiowanych plików `.html` obok `.json` (zamiast `SOURCES` sprawdza tylko `.md`, `.json`), a przy dwóch wpisach tej samej daty `max()` zwraca starszy zamiast nowszego.
  4. `skills/data-act-and-switching/scripts/switch_dates.py:85-88` — `--alternative-days 0` jest po cichu ignorowane (falsy `0`) zamiast odrzucane.
  5. `skills/cyber-resilience-act/scripts/cra_scope.py:106, 121, 274-284, 303-321` — pytanie `substantial_change` nie precyzuje, że dotyczy wyłącznie istotnych modyfikacji **od 11 grudnia 2027 r.** (art. 69 ust. 2 CRA).
  6. `skills/incident-and-breach-response/scripts/breach_clock.py:30, 142-145` — brak reżimu **DORA** (4h/24h/72h/1m z (UE) 2025/301) oraz błędna etykieta o „NIS2 national law” wypisywana dla `cra-incident`.
- **Poprawka:** Wdrożyć wskazane poprawki w każdym z 6 skryptów.

#### [M-21] [employment-documents / cofounder-conflict / customer-interviews / customer-support / metrics-and-pmf / skill-authoring / launch-readiness / financial-model / scripts/build.py] 9 kolejnych usterek w skryptach
- **Pliki i linie:**
  1. `skills/employment-documents/scripts/check_contract.py:55, 250-253, 406` — generuje nieistniejący cytat `[KP art. 29 § 3 pkt 1 pkt 2]` (powinno być `pkt 2`) oraz zgłasza `ERROR` z Dyrektywy 2019/1152 Art. 5 przy podpisaniu po dniu 1 (mimo 7-dniowego terminu dyrektywy).
  2. `skills/cofounder-conflict/scripts/check_exit.py:26-30` — odrzuca przecinki (`"10,000"`, `"10,5"`), generując fałszywe błędy krytyczne.
  3. `skills/customer-interviews/scripts/check_notes.py:42-57, 75-84` — akceptuje wyłącznie angielskie etykiety nagłówków i odpowiedź `"yes"` (psuje polskie/niemieckie/francuskie notatki), brak języka estońskiego w `SPECIAL`.
  4. `skills/customer-support/scripts/support_stats.py:45-46, 220` — rozpoznaje tylko 5 z 14 typów zgłoszeń ze `support-setup.md` (pozostałe 9 raportuje jako `unknown`), a stopka w linii 220 przeczy logice `29` dni dla UK s. 164A DPA 2018.
  5. `skills/metrics-and-pmf/references/pmf-evidence.md:59` vs `tools/product-market-fit.json:107-148` — dokumentacja twierdzi, że kalkulator wymaga co najmniej 10 klientów w kohorcie, ale kalkulator nie sprawdza `began >= 10` (daje `good` nawet dla 2 klientów!).
  6. `skills/skill-authoring/scripts/vet_skill.py:153-157` — nie dekoduje sekwencji `\"` w YAML, przez co fałszywie odrzuca własny skill `customer-support` (1027 vs faktyczne 1011 znaków).
  7. `skills/launch-readiness/scripts/repo_scan.py:166-169, 250-251, 284-308` — `--licences` pomija zależności przechodnie w `node_modules` bez komunikatu, a `critical` nie stosuje filtra `PLACEHOLDER` dla `.env.example`.
  8. `skills/financial-model/scripts/model.py:276-278` — miesięczna kapitalizacja odsetek pożyczek konwertowalnych jest nieudokumentowana i niespójna z odsetkami prostymi w `cap_table.py:143`.
  9. `scripts/build.py:92-104` — po wyłączeniu flag `documents`/`programmes` w `catalog/skills.json` nie usuwa osieroconych kopii skryptów i `tools/programmes.json` z katalogu skilla.
- **Poprawka:** Naprawić logikę lub dokumentację w każdym ze wskazanych 9 miejsc.

---

### 3.4. Dane programów (`data/programmes.json`) i kalkulatory (`tools/`)

#### [M-22] [data/programmes.json & tools/] 5 usterek w danych programów i kalkulatorów podatkowych
- **Pliki i linie:**
  1. `data/programmes.json:3315-3349` (`startup-voucher-portugal`) — nabór 2026 zamknięty 25.08.2026 bez zapowiedzianej nowej edycji (dodać ostrzeżenie w `check`).
  2. `data/programmes.json:1583-1613` (`28digital-co-creation`) — URL zawiera zakodowane lata `2026-2027` (jedyny taki wpis ze 114; zamienić na stabilny URL bez rocznika).
  3. `data/programmes.json:1896-1927` (`startup-booster-poland`) — linkuje do jednego prywatnego operatora (`booster.unicornhub.pl`) zamiast oficjalnego portalu PARP (ok. 20 operatorów).
  4. `data/programmes.json:2465-2496` (`jei`, Francja) — opis *„i inne ulgi podatkowe”* nie ostrzega, że zwolnienie z CIT (IS) w JEI zostało zniesione dla spółek założonych od 1.01.2024 r., a próg B+R wzrósł do 20%.
  5. `tools/selling-a-company.json:217` i `data/tool-overrides.json:2174-2182` — brak wzmianki o francuskim minimalnym podatku **CDHR** (20% progu IR powyżej 250 tys. / 500 tys. EUR RFR) i *règle du quart*; ponadto `tools/founder-social-insurance.json:186, 211-249` nie ostrzega członka zarządu estońskiej OÜ (`country == 5 && form == 3`), że przy podatku socjalnym `< 312,18 EUR` nadal **nie ma publicznego ubezpieczenia zdrowotnego (Tervisekassa)**.
- **Poprawka:** Zaktualizować wskazane wpisy w `data/programmes.json`, `data/tool-overrides.json` i narzędziach źródłowych.

---

### 3.5. Źródła pierwotne, nieoficjalne mirrory i nieszyfrowane linki `http://` (problem przekrojowy)

#### [M-23] [Cross-repo / sources.extra.json] Masowe użycie nieoficjalnych mirrorów prawnych (`gdpr-info.eu`, `artificialintelligenceact.eu`, `wetboekplus.nl`, `legislation.gov.uk/eu*`), 27 linków `http://` oraz nieaktualne teksty jednolite / skonsolidowane
- **Zakres i konkretne lokalizacje (zweryfikowane automatycznie w całym repozytorium):**
  1. **27 nieszyfrowanych linków `http://publications.europa.eu/resource/...`** (zamiast `https://eur-lex.europa.eu/eli/...`):
     - `skills/b2b-contracts/sources.extra.json` (10 wpisów)
     - `skills/cyber-resilience-act/sources.extra.json` (7 wpisów)
     - `skills/ip-and-open-source/sources.extra.json` (4 wpisy)
     - `skills/pitch-deck/sources.extra.json` (4 wpisy)
     - `skills/data-act-and-switching/sources.extra.json` (2 wpisy)
  2. **49 odwołań do prywatnego serwisu `gdpr-info.eu`** (zamiast oficjalnego EUR-Lex `CELEX:32016R0679`):
     - `skills/privacy-policy/sources.extra.json` (14) + 5 plików `references/*.md`
     - `skills/data-map-and-vendors/sources.extra.json` (15)
     - `skills/legal-docs-audit/sources.extra.json` (5)
     - `skills/ai-for-founders/sources.extra.json` (1) oraz pozostałe skille i 6 wpisów w `data/cookbook-index.json`.
  3. **10 odwołań do nieoficjalnego serwisu `artificialintelligenceact.eu`** (zamiast EUR-Lex `(UE) 2024/1689` i `(UE) 2026/1744`):
     - `skills/ai-act-check/sources.extra.json:6-14` (9 wpisów)
     - `skills/b2b-contracts/sources.extra.json:59-61` (1 wpis).
  4. **20 odwołań do prywatnego portalu `wetboekplus.nl`** (zamiast oficjalnego `wetten.overheid.nl` / `repository.officiele-overheidspublicaties.nl`) w `cap-table-and-terms`, `cofounder-conflict`, `employee-options`, `founders-agreement`, `shareholders-agreement`.
  5. **Brytyjski mirror zamrożonego prawa post-Brexit (`legislation.gov.uk/eudr/...` i `/eur/...`) dla aktualnego prawa UE:**
     - `skills/financial-model/sources.extra.json:25-44, 147-153` (Dyrektywa VAT 2006/112/WE, Dyrektywa 2013/34/UE)
     - `skills/regulated-product-check/sources.extra.json:3` (PSD2)
     - `skills/terms-of-service/sources.extra.json:55-58` (ADR 2013/11/UE)
     - `skills/launch-compliance-check/sources.extra.json:14-16, 86-88` (2017/1132, Rzym I)
     - `skills/ip-and-open-source/sources.extra.json:6` (2009/24/WE)
     - `skills/b2b-contracts/sources.extra.json:48` (2016/943)
     - `skills/partnerships-and-expansion/sources.extra.json:124-127` (ePrivacy 2002/58/WE)
     - `skills/company-documents/sources.extra.json:23-28` (eIDAS 910/2014).
  6. **Nieaktualne wersje tekstów jednolitych / skonsolidowanych i prywatne kopie:**
     - `skills/contract-review/sources.extra.json:70-73` — polskie PZP `Dz.U. 2024 poz. 1320` zamiast t.j. **`Dz.U. 2026 poz. 793`**;
     - `skills/honest-marketing/sources.extra.json:63-66`, `skills/returns-and-refunds/sources.extra.json:45-48`, `skills/idea-validation/sources.extra.json:19, 21`, `skills/pricing/sources.extra.json:12`, `skills/partnerships-and-expansion/sources.extra.json:71` — wersje skonsolidowane CRD/UCPD z 2022 r. zamiast wersji z 27.09.2026 r.;
     - `skills/data-act-and-switching/sources.extra.json:51` (`dirittobancario.it` zamiast strony KE), `skills/launch-compliance-check/sources.extra.json:252` (`axl.cefan.ulaval.ca` zamiast Légifrance), `skills/legal-docs-audit/sources.extra.json:213` (historyczny slug `/ttdsg/`).
- **Poprawka:** Zastąpić wszystkie powyższe odnośniki oficjalnymi, szyfrowanymi adresami HTTPS źródeł pierwotnych (`eur-lex.europa.eu`, `api.sejm.gov.pl`, `wetten.overheid.nl`, `legifrance.gouv.fr`), uruchomić `python3 scripts/build.py` i dodać kontrolę `https://` oraz nieoficjalnych mirrorów do `scripts/validate.py`.

---

### 3.6. Spójność dokumentacji i numeracja kroków

#### [M-24] [README.md / README.pl.md] Brak parytetu EN vs PL, niekompletna tabela szablonów (pominięte 6+ szablonów) oraz niespójność „18 dokumentów” vs 26 w `documents.json`
- **Pliki i linie:** `README.md:173, 198-213, 218-246, 309, 360-377`, `README.pl.md:175, 198-213, 218-236, 299`
- **Problem:** `README.pl.md` pomija 2 z 6 przykładowych sesji (`b2b-contracts`, `incident-and-breach-response`), całą sekcję `## Repository`, akapit o pozostałych skryptach, a w tabeli umów wymienia `zakaz konkurencji`, którego brak w `README.md`. Oba README pomijają w tabeli „Contracts” m.in. `special-terms`, `declaration-of-conformity`, `information-security-overview`, `first-hour-card`, `employee-explainer`, `employment-conditions`.
- **Poprawka:** Zsynchronizować `README.md` i `README.pl.md` oraz uzupełnić tabelę wszystkich 120 szablonów i opis 26 dokumentów w 18 grupach.

#### [M-25] [fundraising-strategy / cap-table-and-terms / grants-and-programmes / data-processing-agreement] Rozjazdy numeracji kroków i sekcji w 7 plikach `references/*.md`
- **Pliki i linie:**
  - `skills/fundraising-strategy/references/money-in-europe.md:3` (`2, 3 and 6` -> `3, 5 and 6`)
  - `skills/fundraising-strategy/references/investor-list-and-outreach.md:3` (`5 and 6` -> `6 and 7`)
  - `skills/fundraising-strategy/references/running-the-process.md:3` (`4, 7 and 8` -> `5 and 9`)
  - `skills/cap-table-and-terms/references/lawyer-handover.md:3` (`step 7` -> `step 8`)
  - `skills/grants-and-programmes/references/fit-cost-and-when-not-to-apply.md:3` (`steps 2 to 4` -> `steps 3 to 5`)
  - `skills/grants-and-programmes/references/application-craft.md:3` (`steps 5 and 6` -> `steps 6 and 7`)
  - `skills/data-processing-agreement/references/roles-and-art-28.md:101` (`section 5` -> `section 7` dla UK w `commission-clauses-how-to.md`)
- **Poprawka:** Zaktualizować numery kroków i sekcji we wszystkich 7 plikach.

---

## 4. Usterki niskiego priorytetu (`LOW`)

| # | Skill / Plik | Problem | Rekomendowana poprawka |
|---|---|---|---|
| **L-01** | `skills/data-processing-agreement/assets/dpa.html:34`, `dpa.pl.html:35` | Brak literalnego „lub organizacji międzynarodowej” w klauzuli poleceń z art. 28 ust. 3 lit. a RODO | Dopisać `or an international organisation` / `lub organizacji międzynarodowej` |
| **L-02** | `skills/cookie-consent/scripts/storage_audit.py:40, 68, 95` | Microsoft Clarity klasyfikowane jako `MARKETING` w HAR, a `RECORDING` w kodzie | Wydzielić `clarity.ms` i `_clck/_clsk/CLID` jako `RECORDING` |
| **L-03** | `skills/consent-and-forms/sources.extra.json:32, 34, 35` | Linki do pierwotnych tekstów polskich ustaw z 1994, 2014 i 2019 r. zamiast t.j. | Zaktualizować na aktualne teksty jednolite w ELI Sejm |
| **L-04** | `skills/data-processing-agreement/evals/evals.json:100-108` | `pass_if` żąda eksportu Word (`.docx`), mimo że prompt prosi wyłącznie o PDF (wbrew `DOCUMENTS.md:10`) | Zmienić `pass_if` na Markdown/PDF |
| **L-05** | `skills/honest-marketing/assets/testimonial-permission.pl.example.json:18`, `scripts/claims_scan.py:32` | 6-letnia retencja w przykładzie B2B (przedawnienie B2B/deliktowe to 3 lata, art. 118/442¹ KC); brak języka `et` w `claims_scan.py` | Doprecyzować uzasadnienie retencji 3 vs 6 lat; rozważyć wzorce `et` |
| **L-06** | `skills/returns-and-refunds/scripts/refund_calc.py:139-143` | Przy spóźnionym zwrocie towaru w niedzielę nie przesuwa terminu zwrotu płatności na poniedziałek (rozp. 1182/71) | Zastosować `roll()` także dla `due == back` z notą o braku nowego 14-dniowego terminu |
| **L-07** | `skills/ai-act-check/references/authorities-and-where-to-ask.md:33` | Brak nazwy niemieckiej ustawy **KI-MIG** (29.07.2026) i właściwości **BaFin** dla sektora finansowego | Dopisać `KI-MIG` i `BaFin` obok BNetzA/BfArM |
| **L-08** | `skills/ai-agent-liability/sources.extra.json:292-296` | Prywatny mirror `lexetius.com` dla wyroku BGH X ZR 37/12 | Zamienić na `juris.bundesgerichtshof.de` / `rechtsprechung-im-internet.de` |
| **L-09** | `skills/regulated-product-check/references/screen-products-and-infrastructure.md:62` | UK *Cyber Security and Resilience Bill* przeszedł obie izby 14.12.2026 (czeka na Royal Assent; por. `incident-and-breach-response`) | Zaktualizować status projektu z linkiem do `bills.parliament.uk/bills/4035` |
| **L-10** | `skills/contract-review/references/national-law.md:39, 55, 72`, `sources.extra.json:55, 113` | Brak przepisów holenderskiego BW 6:94/6:233/6:235/6:247 mimo ich otwarcia w `b2b-contracts`; portal `trans.info` zamiast KE | Przenieść zweryfikowane przepisy NL z `b2b-contracts` i oficjalne źródło KE |
| **L-11** | `skills/security-questionnaire/sources.extra.json:166-198` | Komercyjne strony AWS/Microsoft Learn dla ISO 27001/SOC 2 i nieoficjalne `codes.droit.org` | Dodać oficjalne źródła ISO/EA i Légifrance |
| **L-12** | `skills/partnerships-and-expansion/references/what-changes-per-country.md:80, 128` | Brak wzmianki w wierszu UK o podwyższonych karach PECR (5.02.2026) i subskrypcjach DMCCA (1.01.2027) | Dodać krótką wzmiankę z odesłaniem do `terms-of-service` / `cookie-consent` |
| **L-13** | `skills/company-documents/references/document-map.md:59-61`, `scripts/documents.py:44-48, 82-150` | Brak 3 plików z `documents.json` w `document-map.md`; `max()` w `any` gubi drugi powód przy remisie; niepełne `--lang pl` | Zsynchronizować nazwy, raportować wszystkie powody remisu, zlokalizować etykiety PL |
| **L-14** | `skills/community-and-support/tools/where-to-get-help.json:178-195`, `references/countries.md:29, 60, 97` | Brak całodobowego numeru EE `116 006` i NL `0800-0113`; kluczowe portale (PARP, PFR, UODO, ICO) pozostały nieotwarte | Dodać numery i otworzyć portale do tabel głównych |
| **L-15** | `skills/startup-navigator/sources.extra.json:1-36` | Tylko 4 źródła (wszystkie z USA/YC — jedyna uwaga w `validate.py`) | Dodać 2–3 europejskie źródła pierwotne (Your Europe, RODO) |
| **L-16** | `skills/landing-page/scripts/page_check.py:40-42, 314-315` | Zbyt szerokie `LEGAL_WORDS` (`about`, `contact`, `company`) dają fałszywy `PASS` mimo braku noty prawnej | Usunąć ogólne słowa z `LEGAL_WORDS` |
| **L-17** | `skills/waitlist/assets/python/waitlist.py:294-298` | `purge()` grupuje `email` wrażliwie na wielkość liter (wbrew `waitlist.ts`) | Użyć `lower(email)` w zapytaniu SQL |
| **L-18** | `skills/app-store-launch/scripts/store_scan.py:307-311`, `sources.extra.json:656-673` | `blockedPermissions` Expo nie normalizuje krótkich nazw uprawnień; brak wpisu `SI 2026/1275` w `sources.extra.json` | Rozwinąć prefiks `android.permission.` i dodać `SI 2026/1275` do `sources.extra.json` |
| **L-19** | `skills/brand-and-interface-copy/references/interface-copy-rules.md:121-131`, `assets/copy-deck.md:1` | Brak numerów ustaw krajowych dla przycisku zamówienia w PL (art. 17 u.p.k.), FR (L. 221-14), NL (BW 6:230v(3)), EE (VÕS § 62²(3)); brak `Status: draft` w `copy-deck.md` | Dopisać artykuły krajowe i nagłówek `Status: draft` |
| **L-20** | `skills/onboarding-and-retention/sources.extra.json:86-91`; `skills/metrics-and-pmf/references/weekly-review.md:31-39`; `skills/skill-authoring/sources.extra.json:7`; `skills/founder-wellbeing/references/family-conversation.md:77` | UK `SI 2026/1365` w sekcji „EU law”; tabela wzrostu miesięcznego policzona dla 4,0 zamiast opisanych 4,3 tyg.; zbędne `.md` w URL Claude Help Center; uproszczenie holenderskiej *beperkte gemeenschap* dla *eenmanszaak* | Przenieść `SI 2026/1365` do `Countries`; poprawić tabelę na 4,33 tyg. (4/9/24/34/51%) lub podpis na 4 tyg.; usunąć `.md` z URL; doprecyzować majątek wspólny NL |
| **L-21** | `skills/cofounder-search/references/trial-project.md:62`; `skills/founders-agreement/references/lawyer-handover.md:3`; `skills/corporate-compliance/assets/annual-resolution.pl.example.json:14`; `skills/company-formation/references/incorporation-documents.md:62` | Sprzeczność z `sources.extra.json` (Dz.U. 2025 poz. 24 już otwarte); `step 8` zamiast `step 9`; `use=carry` przy stracie zamiast `use=cover`; myląca uwaga o zmianie KRS 1.04.2027 (dot. głównie NGO) | Zsynchronizować cytat, numer kroku, zmienić `use` na `cover` i doprecyzować zakres zmian KRS 2027 |
| **L-22** | `skills/startup-taxes-europe/references/corporate-tax-by-country.md:111`; `skills/runway-and-unit-economics/SKILL.md:62`; `skills/payments-europe/references/sca-subscriptions-and-trials.md:83`; `skills/financial-model/scripts/build_model.py:26` | Rozjazd lat Box 2 NL (2026 vs 2027 w `company-taxes.json`); niejednoznaczność `pay` netto vs `costs` w `runway`; brak art. 9 rozp. 260/2012 (zakaz dyskryminacji IBAN) i statusu cyklicznych Wero/BLIK; `vat_period` opisane jako `1, 3 or 12` mimo akceptacji `2` i `6` | Ujednolicić opis w każdym z 4 plików |
| **L-23** | `skills/first-hire/scripts/hire_cost.py:91`; `skills/first-customers/scripts/pipeline_check.py:105, 130, 206-255`; `skills/yc-application/scripts/yc_check.py:211-225`; `skills/pitch-deck/scripts/deck_check.py:38-47, 139-142`; `skills/employee-options/scripts/option_book.py:4-8, 113-132, 249-252` | `ZeroDivisionError` dla `--gross 0` i `--days 0`; błędne `-left.days` po terminie i sztywna strefa `Europe/Paris` w `yc_check.py`; brak polskich list słów w `deck_check.py`; zła ścieżka w docstringu `option_book.py` i brak `exercised_on` dla historycznych `--as-of` | Dodać walidacje zera, poprawić obliczenia czasu i obsługę stref/PL/dat wykonania |
| **L-24** | `skills/employment-documents/assets/non-compete.pl.html:40-43`, `.pl.example.json:19`; `skills/corporate-compliance/assets/whistleblowing-procedure.pl.html:29-33`; 7 szablonów `.pl.html` | Niegramatyczne „do dnia ostatni dzień zatrudnienia”; brak noty o alternatywności kanału ustnego/pisemnego (art. 26 ust. 1 i 6 u.o.s.); 4 konwencje zapisu indeksów górnych (`300[36]`/`300(30)`/`300³⁶`/`300<sup>114</sup>`) i zbędne pole `{{governing_law}}` w czysto polskich wzorach | Poprawić odmianę, dopisać notę art. 26, ujednolicić indeksy i wpisać na stałe „prawo polskie” |
| **L-25** | `skills/launch-readiness/references/incident-and-law.md:54`; `skills/marketing-channel/references/eu-marketing-rules.md:78-86`, `assets/attention-plan.md:1`; `skills/accelerator-selection/SKILL.md:172`; `skills/company-operating-system/references/what-not-to-formalise.md:15, 32`; `skills/grants-and-programmes/references/eligibility-and-state-aid.md:66` | Brak wpisu `C/2026/6013` w `launch-readiness/sources.extra.json`; przeskok `(d)->(f)` w art. 4 dyr. 2006/114/WE i brak `Status: draft` w `attention-plan.md`; literówka `is does`; czas przyszły dla dyr. 2023/970 i brak linku do `employment-documents`; drobna niespójność `NO_FIGURES` dla €300 000 de minimis | Uzupełnić wpis źródłowy, nagłówek draftu, literówkę i link zwrotny |
| **L-26** | `data/programmes.json` (`nato-diana`, `eit-rib-poland`, `founder-institute-warsaw`, `htgf`, `sovereign-tech-fund`, brak Prototype Fund/CIR/MIT); `data/countries.json`; `tools/*.json`; `scripts/cookbook_tool.py`; `skills/incident-and-breach-response/scripts/risk_triage.py:25` | `nato-diana` niejednoznaczne `takes` mimo 0% equity; `eit-rib-poland` dla programu UE; ogólny URL `fi.co/` i slug `-2` w `htgf`; nieużywane `countries.json`; teksty „pod narzędziem” z wersji WWW w CLI; brak tłumaczenia `freshness()` w `cookbook_tool.py --lang pl` i brak literału `false`; brak rozróżnienia silnego/słabego hashowania haseł w `risk_triage.py` (EDPB 01/2021) | Doprecyzować wpisy programów, zintegrować `countries.json`, nadpisać komunikaty WWW w `tool-overrides.json`, zlokalizować `cookbook_tool.py` i rozdzielić `passwords-strong-hash` / `passwords-weak-hash` |

---

## 5. Kluczowe obszary zweryfikowane jako poprawne i aktualne (stan na 28 grudnia 2026 r.)

Aby ułatwić priorytetyzację poprawek, poniższe wrażliwe regulacyjnie elementy zostały szczegółowo sprawdzone w źródłach pierwotnych i **nie wymagają zmian**:

1. **AI Act (UE) 2024/1689 po Digital Omnibus on AI (UE) 2026/1744 (24.07.2026 / w mocy od 27.07.2026):** poprawne przesunięcie Załącznika III na **2.12.2027** i Załącznika I na **2.08.2028**, utrzymanie art. 50 od **2.08.2026**, nowe zakazy z art. 5(1)(ba)–(bb) od **2.12.2026**, złagodzone brzmienie art. 4 (AI literacy — staranne działanie, nie gwarancja rezultatu), polska ustawa o systemach AI (**Dz.U. 2026 poz. 1003**, KRiBSI) oraz wyrok **AG München z 13.02.2026 (142 C 9786/25)** ws. braku praw autorskich do logo AI.
2. **Cyber Resilience Act (UE) 2024/2847 i Data Act (UE) 2023/2854:** wszystkie cytowane akty wykonawcze/delegowane 2025–2026 są autentyczne i dokładne (`(UE) 2025/2392`, `2025/1535`, `2026/881`, `C/2026/6013`, sprostowanie art. 64(10), zalecenie KE `(UE) 2026/2394` dla chmury, niemiecki DADG `BGBl. 2026 I Nr. 157`, polska ustawa Data Act druk 3266 podpisana 22.12.2026, zakaz opłat za switching od **12.01.2027**).
3. **Polskie nowelizacje 2024–2026:** PKE art. 398–400 (`Dz.U. 2024 poz. 1221`), nowy adres UODO (**ul. Moniuszki 1A**), reforma PIP (`Dz.U. 2026 poz. 473`, od 8.07.2026), reforma mobbingu (`Dz.U. 2026 poz. 1046`, od 5.11.2026, próg 10 osób art. 94³a KP), jawność płac w rekrutacji (`Dz.U. 2025 poz. 807`, od 24.12.2025), ustawa o sygnalistach (`Dz.U. 2024 poz. 928`), nowelizacja uKSC/NIS2 (`Dz.U. 2026 poz. 252`, od 3.04.2026), zniesienie opłaty MSiG (`Dz.U. 2025 poz. 1556`), kwartalny limit działalności nierejestrowanej 225% (od 1.01.2026), nowelizacja rejestru akcjonariuszy P.S.A. (`Dz.U. 2026 poz. 176`, od 18.02.2027), opóźnienie PL w wdrożeniu przycisku odstąpienia (projekt UC169) i przesunięcie EmpCo na 27.09.2027 (`Dz.U. 2026 poz. 1353`), zakaz publicznego oferowania udziałów sp. z o.o. (art. 182¹, 257¹, 595¹–595² KSH) oraz brak kalek common law w polskich szablonach (brak zrzeczenia praw osobistych, brak kary umownej za świadczenie pieniężne, brak wyłączenia winy umyślnej).
4. **Pozostałe 5 jurysdykcji i UE:** status **EU Inc (`COM(2026) 321`)**, nowe GBER **`(UE) 2026/2814`** (od 1.01.2027), FDI **`(UE) 2026/1386`**, wzory UE **`(UE) 2026/715`**, zamknięcie ODR (`(UE) 2024/3228`), CSRD Omnibus I (`(UE) 2026/470`), AMLR (`(UE) 2024/1624`), wyrok **BAG 10 AZR 67/24** (DE VSOP), **Cour de cassation n° 25-18.171 z 16.12.2026** (FR wykluczenie w statucie SAS), zakaz telemarketingu B2C we FR od 11.08.2026, holenderski **Wet fiscale stimulering start-ups en scale-ups** (`Stb. 2026, 486/491` od 1.01.2027), estońskie stawki 2026/2027 (**22% CIT/PIT, 24% VAT, uchylony podatek obronny 2%**), brytyjski **Employment Rights Act 2025** w `employment-documents` (6 miesięcy od 1.01.2027, nie *day-one*) i **Apple/Google EU DMA 2026** w `app-store-launch` oraz zamknięcie **Lemon Squeezy** (31.03.2027).
5. **Integralność bazowa repozytorium:** dokładne statystyki w README (71 skilli, 129 narzędzi, 120 szablonów HTML w tym 55 PL, 114 programów, 72 skrypty własne, 457 plików referencyjnych, 383 ewaluacje), brak wypełnionego `_status.reviewed_by` we wszystkich 120 przykładach, czysta walidacja słów zakazanych i 39/39 przechodzących testów jednostkowych.

---

## 6. Szczegółowe instrukcje wdrożenia poprawek (dokładnie *co* i *jak* zmienić)

Poniższa sekcja stanowi konkretny przewodnik wykonawczy do najważniejszych poprawek w kodzie, szablonach, danych i plikach `sources.extra.json` — z dokładnymi ścieżkami, liniami i docelową logiką/treścią.

### 6.1. Poprawki w skryptach bazowych (`scripts/`) — po zmianie zawsze uruchom `python3 scripts/build.py`

1. **`scripts/cookbook_tool.py:213`** (`C-11` — europejski przecinek dziesiętny):
   - **Obecnie:** `value = float(raw.replace(",", "").replace(" ", "").replace("_", ""))`
   - **Jak poprawić:** Zamienić na funkcję pomocniczą `parse_number(raw)`:
     - najpierw usunąć spacje i podkreślenia (`s = raw.strip().replace(" ", "").replace("\u00a0", "").replace("_", "")`);
     - jeśli `","` jest w `s` i `"."` nie ma w `s`: gdy po pojedynczym przecinku są 1–2 cyfry (np. `6500,50`, `5,5`), zamienić `,` na `.`; gdy po przecinku są dokładnie 3 cyfry (np. `1,500`), rzucić czytelny błąd `Problem("Ambiguous comma in number; use 1500 or 1500.50")`;
     - jeśli występują oba znaki (`.` i `,`), sprawdzić kolejność (ostatni jest separatorem dziesiętnym, wcześniejsze separatorami tysięcy) i zweryfikować poprawność grup 3-cyfrowych.
   - Dodatkowo w `evaluate()` (`scripts/cookbook_tool.py:137-146`) dodać `if token == "false": return 0.0` oraz zlokalizować etykiety `freshness()` i nagłówki tabel dla `--lang pl` (`L-26`).

2. **`scripts/document.py:424-427, 823-824, 1032`** (`H-44` — zepsuty wiersz statusu dla szablonów PL i pozostałych nie-EN):
   - **Obecnie:** `out.append("Status: draft. " + text.removeprefix("Draft. "))` generuje `Status: draft. Projekt. Wymaga sprawdzenia: prawnik...`.
   - **Jak poprawić:**
     - w `md()` (linia 824): dla `lang == "en"` zachować `"Status: draft. " + text.removeprefix("Draft. ")`, a dla pozostałych języków pisać `f"Status: {text}"` (np. `Status: Projekt. Wymaga sprawdzenia: prawnik. Do tego czasu nie publikuj, nie podpisuj i nie składaj.`);
     - w `read_any()` (linia 1032): do zbioru `drop` dodać zarówno `w["status"].format(...)`, jak i wariant z prefiksem `"Status: "` (oraz `"Status: draft. "`);
     - w `prepare()` (linie 424, 427): rozszerzyć regex rozpoznawania linii statusu o wszystkie warianty z `WORDS` (`draft|projekt|entwurf|projet|concept|mustand`).

3. **`scripts/programmes.py:59, 68, 76-85`** (`H-44` — filtrowanie `--region` i lokalizacja `--lang pl`):
   - **Jak poprawić:**
     - wczytać (z fallbackiem inline, bo skrypt jest kopiowany do `skills/*/scripts/`) mapowanie kodów krajów z `data/countries.json` (`pl: poland/polska`, `de: germany/niemcy`, `fr: france/francja`, `nl: netherlands/holandia/niderlandy`, `ee: estonia`, `uk: united kingdom/wielka brytania/uk`);
     - w linii 59 sprawdzać dopasowanie `regions` przeciwko: `entry["region"]`, pełnej nazwie i prefiksowi przed nawiasem `(` zarówno z `country.en`, jak i `country.pl` (np. `"belgium"` i `"belgia"` dopasują `"Belgium (Flanders)"` / `"Belgia (Flandria)"`);
     - w linii 68 zabezpieczyć sortowanie: `order.index(r) if r in order else len(order)`;
     - w liniach 76–85 dodać słownik etykiet `pl` (`Daje:`, `W zamian:`, `Dla kogo:`, `Nabór:`, `Sprawdź najpierw na stronie:`, `Oficjalna strona:`, `Artykuł w Cookbooku:`, stopka i komunikat braku wyników).

4. **`scripts/build.py:92-104`** (`M-21` — osierocone pliki generowane):
   - **Jak poprawić:** Dodać usuwanie (i wykrywanie jako `stale` w `--check`) plików `scripts/document.py`, `scripts/programmes.py`, `tools/programmes.json` i `scripts/cookbook_tool.py`, gdy odpowiadające im flagi/narzędzia zostały usunięte z `catalog/skills.json`.

5. **`scripts/validate.py:17-24, 72-91, 162-204`** (`H-44` i `C-13` — ślepe punkty walidatora):
   - **Jak poprawić:**
     - parsować frontmatter `SKILL.md` za pomocą `yaml.safe_load()` (lub pełnego dekodera sekwencji `\\`/`\"`), co od razu wyłapie błąd w `skills/specialist-review/SKILL.md:3`;
     - w `sources.extra.json` wymagać `url.startswith("https://")` oraz obecności niepustego pola `opened`; dodać ostrzeżenie dla nieoficjalnych mirrorów (`gdpr-info.eu`, `artificialintelligenceact.eu`, `wetboekplus.nl`, `wikipedia.org`, `lexetius.com`, `codes.droit.org`, `legalstart.fr`, `hlc.com`, `dirittobancario.it`);
     - w `check_templates()` sprawdzać, że w każdym `*.example.json` oba pola `_status.reviewed_by` i `_status.reviewed_on` są puste (`None` / `""`);
     - sprawdzać zgodność listy skilli między `catalog/skills.json` a `.claude-plugin/marketplace.json`;
     - rozszerzyć ostrzeżenia `MONEY`/`YEAR` poza obecne 5 skilli (co najmniej na `startup-taxes-europe`, `payments-europe`, `pricing`, `company-formation`, `terms-of-service`).

---

### 6.2. Poprawki w skryptach domenowych (`skills/*/scripts/`)

| Plik i linie | ID | Dokładna zmiana w kodzie |
|---|---|---|
| `skills/cap-table-and-terms/scripts/cap_table.py:124-134, 212-226, 336-349` | `C-10`, `H-40` | 1) W `waterfall()` zastąpić zachłanną pętlę po `if_joined - p` jednoznacznym rozwiązaniem równowagowym (bisekcja `sum(max(p_i, s_i * v)) + s_common * v = price` albo sortowanie klas rosnąco po `p / shares[n]`). 2) W `resolve_mfn()` pracować na kopii listy, brać `min(c["cap"], min(caps))` i `max(discounts)` oraz ostrzegać przy obecności `loan_pre`. 3) W `report()` odrzucać ujemne ceny `--exit` (`pr < 0`). |
| `skills/corporate-compliance/scripts/obligations.py:92-115, 124, 130, 136, 165` | `C-12`, `H-20`, `H-41` | 1) Dla `ee` dodać progi z `Audiitortegevuse seadus § 91`: pełny audyt (2 z 3: 5/2,5/50 lub 1 z 3: 15/7,5/180) oraz przegląd *ülevaatus* (2 z 3: 2/1/24 lub 1 z 3: 6/3/72). 2) Dla `nl` ustawić `top = (15, 7.5)` (`BW 2:396`, 2 kolejne lata). 3) W `dates()` (L165) zmienić `and` na logikę 2 z 3 (`exceeded < 2`, `HGB § 267(1)`). 4) Dla `pl` dodać obowiązek e-Doręczeń (ADE/BAE); dla `uk` dodać obowiązkową weryfikację tożsamości ECCTA 2023; dla sygnalistów dopisać bezpieczeństwo transportu i ochronę środowiska (art. 8 ust. 4 dyr. 2019/1937). |
| `skills/company-formation/scripts/incorporation_documents.py:33-53` | `C-02`, `C-03` | 1) W linii 47 zmienić `if tpl:` na `if tpl and not pl_psa:` (brak PCC-3 dla P.S.A., art. 1a pkt 2 uPCC). 2) Dla `a.country == "pl"` dodać wiersz `e-Doręczenia (ADE / BAE)` (art. 9 ust. 1 pkt 8 ustawy o doręczeniach elektronicznych). |
| `skills/company-formation/scripts/first_month_calendar.py:27-46` | `C-02`, `C-03` | 1) Dodać aktywację e-Doręczeń (ADE/BAE) do `UNDATED["pl"]`. 2) Doprecyzować, że PCC-3 (14 dni) dotyczy sp. z o.o. z S24, a nie P.S.A. |
| `skills/ip-and-open-source/scripts/license_inventory.py:61-65, 82-104` | `H-31` | 1) Przenieść `\bjson\b` z `"permissive"` do `"not-open-source"`. 2) Zastąpić płaski `re.split` w `classify()` parserem rekurencyjnym obsługującym nawiasy i priorytet `AND > OR` (przy niezbalansowanych nawiasach zwracać `"unknown"`). |
| `skills/returns-and-refunds/scripts/refund_calc.py:139-143, 183-189, 256` | `H-32`, `L-06` | 1) W L183 dodać `and args.informed == "yes"` do warunku utraty prawa odstąpienia z art. 16(a) (gdy `--informed no`, pełny zwrot wg art. 14(4)(a)(i) CRD / TSUE C-97/22). 2) W L140 stosować `roll()` także dla `due == back` w niedzielę/święto. |
| `skills/legal-docs-audit/scripts/site_scan.py:153-154` | `H-33` | Rozdzielić wzorce `STALE_MARKERS`: art. 172 PT -> art. 398 i 400 PKE (marketing bezpośredni); art. 173 PT -> art. 399 i 400 PKE (cookies / urządzenia końcowe). |
| `skills/ai-agent-liability/scripts/action_risk.py:135-138` | `H-34` | Dodać jawną flagę `permanent_delete` (boolean) wymuszającą poziom `D` niezależnie od `third_parties` i `money`, zamiast warunku `if not outside and action["money"] == "none":`. |
| `skills/startup-taxes-europe/scripts/oss_threshold.py:129-161` | `H-36` | 1) Obliczać `eu_total` osobno dla `a.year - 1` i `a.year` i weryfikować oba lata wobec €100 000 (art. 284(2)(a) Dyrektywy VAT). 2) Wliczać do `eu_total` eksport towarów z UE i usługi B2C `kind == "service"` dla odbiorców spoza UE (art. 288, art. 45). 3) W podsumowaniu OSS wydzielić transakcje od momentu przekroczenia progu €10 000 (z podziałem kwartalnym). |
| `skills/runway-and-unit-economics/scripts/default_alive.py:59-61, 157-159, 174` | `H-37` | 1) Nie przerywać symulacji wcześniej przy `cost_growth > 0`; wymagać `net >= 0` do końca horyzontu i `cash > 0` w całym horyzoncie dla `DEFAULT ALIVE`. 2) W L157 usunąć `low[1] and` i porównywać `low[0]` do kosztów w miesiącu `low[1]`. 3) W L174 użyć górnej granicy `max(100.0, a.growth)`. |
| `skills/financial-model/scripts/build_model.py:26, 118-120, 218-224` i `model.py:124-129, 221, 242, 276-278` | `H-38`, `M-21`, `L-22` | 1) Dodać `matures` do `M.TABLES["funding"]`, `labels.py` i szablonów. 2) W `model.py:242` przesuwać `~end~` o `IF(~start~>1,[hire_delay],0)` tak jak `~start~`. 3) W `model.py:221` liczyć runway od gotówki własnej: `MAX(0,{cash}-{state})/{burn3}`. 4) Usunąć `"low"` z `known` w `build_model.py:118`. 5) Ujednolicić opis `vat_period` na `1, 2, 3, 6 or 12` i udokumentować (lub uprościć na odsetki proste) kapitalizację odsetek pożyczek konwertowalnych. |
| `skills/employment-documents/scripts/check_contract.py:55, 188-194, 250-253, 290-318, 359, 406, 425` | `H-39`, `M-11`, `M-21` | 1) W `noncompete()` użyć `read_months()` (z fallbackiem na `number_of()`) i odrzucać `<= 0`. 2) W `probation()` dla `pl`: dodać błąd `probation_extended` wewnątrz `if next_fixed` dla `planned >= 12` (KP art. 25 § 2³). 3) Dla `fr` CDD liczyć limity dokładnie w dniach bez tolerancji `+ 0.05` mies. (Art. L1242-10). 4) Dla `uk` dodać limit 4 lat kolejnych umów terminowych (`SI 2002/2034 reg. 8`). 5) Poprawić cytat `KP art. 29 § 3 pkt 2` (bez `pkt 1 pkt 2`) oraz w `dates()` sprawdzać 7 dni dla Art. 5 Dyrektywy 2019/1152. |
| `skills/shareholders-agreement/scripts/check_sha.py:88-94, 344-347, 367-374` | `H-40` | 1) W `number()` nie usuwać kropki przed 3 cyframi w polach cenowych/mnożnikach (`"1.250"` != `1250`). 2) W `same()` wydzielić kwotę i znormalizowaną walutę (`"40,000 EUR"` == `"40 000 EUR"`). 3) W `check_terms()` uwzględnić `independent_seats` przy ocenie większości założycieli w Radzie. |
| `skills/employee-options/scripts/option_book.py:4-8, 113-132, 249-252, 392-403` | `H-40`, `L-23` | 1) W `claims(value)` dla `virtual == True` wykluczyć jednostki *out-of-the-money* (`n * value if value > strike else 0.0` lub spójnie z definicją wypłaty netto). 2) Poprawić ścieżkę w docstringu na `startup/team/equity/book.json`. 3) Dodać opcjonalne `exercised_on` i ostrzeżenie gdy `cliff % step != 0`. |
| `skills/founders-agreement/scripts/vesting_schedule.py:52-59` | `H-40` | Zamienić `whole_months()` na `return months if add_months(start, months) <= end else max(0, months - 1)`. |
| `skills/grants-and-programmes/scripts/sme_status.py:16-22, 69-75, 98-107` | `H-41` | Dodać wyraźne ostrzeżenie o regule kaskadowej z art. 6 ust. 2–3 Zalecenia 2003/361/WE (100% powiązanych z partnerem przed mnożeniem przez udział) oraz flagę `--public-25` wymuszającą status `large` (art. 3 ust. 4). |
| `skills/market-and-competitors/scripts/market_size.py:104-106, 151-155` i `eurostat_enterprises.py:95-96, 168-179` | `H-41` | 1) W `market_size.py` sprawdzać próg >20% względem przedostatniego kroku lejka (`rows[-2]` — osiągalni klienci) oraz uwzględnić rozrzut ceny w `widest`. 2) W `eurostat_enterprises.py`: zmienić `geo="EE"` w `search()` na `geo="EU27_2020"`, a przy `--years > 1` w trybie domyślnym drukować wszystkie zwrócone lata. |
| `skills/exit-or-shutdown/scripts/liabilities_check.py:72` | `H-41` | Zastąpić `.replace(",", "")` bezpiecznym parserem europejskiego przecinka dziesiętnego (`4200,50` -> `4200.50`, odrzucanie niejednoznacznych formatów). |
| `skills/launch-readiness/scripts/site_check.py:76-83, 99, 102-112, 117-123` | `H-41` | 1) Sprawdzać `EXPOSED` (`/.env`, `/.git`) na domenie `final` po przekierowaniu. 2) Parsować flagi `Set-Cookie` wyłącznie po pierwszym `;` (i sprawdzać `samesite=none` bez `secure`). 3) Nie używać `dict(headers)` dla wielokrotnych nagłówków `content-security-policy`. |
| `skills/cofounder-conflict/scripts/exit_deadlines.py:34-35, 48-61, 117` i `check_exit.py:26-30` | `H-19`, `M-12`, `M-21` | 1) W `exit_deadlines.py` liczyć dla polskiego CRBR 14 **dni roboczych** (art. 60 ust. 2 AML) oraz uzupełnić potwierdzone terminy EE (30 dni, RahaPTS § 77(5)), NL (1 tydz., Hrw art. 20(1)) i FR (1 mies., CGI art. 635). 2) W `check_exit.py` obsłużyć przecinki w liczbach i tolerancję floatów `1e-6`. |
| `skills/b2b-contracts/scripts/deal_pack.py:292-295, 315-317` | `M-20` | Sprawdzać sumę `acceptance_days + reminder_acceptance_days <= 30` (PL art. 9 ust. 1 u.p.n.o.) i dodać funkcję `hours()` dla `incident_hours` (konwertującą `"4 days"` na `96` godz.). |
| `skills/contract-review/scripts/contract_scan.py:86` | `M-20` | Rozszerzyć `TO_AI` o `ai (?:system|model|tool|reviewer|reader|assistant|agent)s?` oraz odpowiedniki PL/DE/FR. |
| `skills/specialist-review/scripts/review_pack.py:183, 193` | `M-20` | W L193 użyć `SOURCES` (obejmującego `.html`), a w L183 rozstrzygać remisy tej samej daty na korzyść ostatniego wpisu (`enumerate`). |
| `skills/data-act-and-switching/scripts/switch_dates.py:85` | `M-20` | Zmienić `if args.alternative_days:` na `if args.alternative_days is not None:`. |
| `skills/incident-and-breach-response/scripts/breach_clock.py:30, 142-145` | `M-20` | Dodać reżim `dora` (4h/24h/72h/1m) i ograniczyć dopisek o ustawie krajowej NIS2 do `if regime.startswith("nis2"):`. |
| `skills/customer-interviews/scripts/check_notes.py:42-57, 75-84` | `M-21` | Dodać etykiety i odpowiedzi twierdzące PL/DE/FR/NL/ET (`tak|ja|oui|jah`) oraz słowa kluczowe `et` w `SPECIAL`/`RECORDING`. |
| `skills/customer-support/scripts/support_stats.py:45-46, 220` | `M-21` | Uzupełnić słownik `TYPES` o wszystkie 14 typów ze `support-setup.md` i doprecyzować w L220 liczenie 30 dni w UK s. 164A DPA 2018 (włącznie z dniem wpływu). |
| `skills/skill-authoring/scripts/vet_skill.py:153-157` | `M-21` | Zdekodować sekwencje `\"` i `\\` w `unquote()` dla łańcuchów YAML w podwójnych cudzysłowach. |

---

### 6.3. Pełny wykaz plików i linii z wadliwymi linkami w `sources.extra.json` (do hurtowej naprawy przed `python3 scripts/build.py`)

#### A. 27 nieszyfrowanych linków `http://publications.europa.eu/...` -> zamienić na `https://eur-lex.europa.eu/eli/...` (lub `https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:...`)
- `skills/b2b-contracts/sources.extra.json`: linie **7, 13, 19, 25, 31, 37, 43, 55, 478, 496**
- `skills/cyber-resilience-act/sources.extra.json`: linie **7, 13, 19, 25, 31, 37, 142**
- `skills/data-act-and-switching/sources.extra.json`: linie **7, 31**
- `skills/ip-and-open-source/sources.extra.json`: linie **241, 259, 336, 342**
- `skills/pitch-deck/sources.extra.json`: linie **130, 136, 142, 202**

#### B. 41 wpisów do nieoficjalnego `gdpr-info.eu` -> zamienić na `https://eur-lex.europa.eu/eli/reg/2016/679/oj` (lub `CELEX:32016R0679`)
- `skills/ai-for-founders/sources.extra.json`: linia **22**
- `skills/data-map-and-vendors/sources.extra.json`: linie **7, 13, 19, 25, 31, 37, 43, 49, 72, 78, 84, 90, 96, 102, 108** (15 wpisów)
- `skills/first-customers/sources.extra.json`: linie **13, 14, 15**
- `skills/launch-readiness/sources.extra.json`: linie **32, 33**
- `skills/legal-docs-audit/sources.extra.json`: linie **7, 13, 19, 25, 31**
- `skills/mvp-scope/sources.extra.json`: linia **113**
- `skills/privacy-policy/sources.extra.json`: linie **7, 13, 19, 25, 31, 37, 43, 49, 55, 61, 67, 73, 79, 85** (14 wpisów + 5 plików `references/*.md` w `privacy-policy`)

#### C. 10 wpisów do nieoficjalnego `artificialintelligenceact.eu` -> zamienić na EUR-Lex `(UE) 2024/1689` i `(UE) 2026/1744`
- `skills/ai-act-check/sources.extra.json`: linie **6, 7, 8, 9, 10, 11, 12, 13, 14**
- `skills/b2b-contracts/sources.extra.json`: linia **61**

#### D. 18 wpisów do nieoficjalnego `wetboekplus.nl` -> zamienić na oficjalne `wetten.overheid.nl` / `repository.officiele-overheidspublicaties.nl`
- `skills/cap-table-and-terms/sources.extra.json`: linia **166**
- `skills/cofounder-conflict/sources.extra.json`: linia **122**
- `skills/employee-options/sources.extra.json`: linie **165, 171**
- `skills/founders-agreement/sources.extra.json`: linie **111, 117, 320, 326, 332, 338, 344**
- `skills/shareholders-agreement/sources.extra.json`: linie **71, 77, 83, 89, 95, 101, 107**

#### E. 14 wpisów używających brytyjskiego `legislation.gov.uk/eudr|eur` jako źródła prawa UE (z wyłączeniem 3 poprawnych wpisów dla UK GDPR!) -> zamienić na EUR-Lex
- `skills/b2b-contracts/sources.extra.json:49` (2016/943 — duplikat z linią 478)
- `skills/company-documents/sources.extra.json:25` (eIDAS 910/2014 + dodać 2024/1183)
- `skills/financial-model/sources.extra.json:30, 36, 42, 148` (2006/112/WE, 2013/34/UE)
- `skills/first-customers/sources.extra.json:12` (ePrivacy 2002/58/WE)
- `skills/ip-and-open-source/sources.extra.json:7` (2009/24/WE)
- `skills/launch-compliance-check/sources.extra.json:13, 78` (2017/1132, 593/2008)
- `skills/marketing-channel/sources.extra.json:60` (ePrivacy 2002/58/WE)
- `skills/partnerships-and-expansion/sources.extra.json:106` (ePrivacy 2002/58/WE)
- `skills/regulated-product-check/sources.extra.json:3` (PSD2 2015/2366)
- `skills/terms-of-service/sources.extra.json:55` (ADR 2013/11/UE)

#### F. 16 wpisów z przestarzałą wersją skonsolidowaną CRD/UCPD z 2022 r. (`20220528`) -> zaktualizować do wersji skonsolidowanej z 27.09.2026 r. (`02011L0083-20260927` / `02005L0029-20260927`)
- **CRD (`02011L0083-20220528`):** `brand-and-interface-copy:18`, `consent-and-forms:5`, `honest-marketing:67`, `idea-validation:21`, `partnerships-and-expansion:59`, `payments-europe:49`, `pricing:12`
- **UCPD (`02005L0029-20220528`):** `first-customers:16`, `go-to-market:203`, `idea-validation:19`, `landing-page:83`, `marketing-channel:36`, `onboarding-and-retention:48`, `positioning:77`, `pricing:13`, `returns-and-refunds:49`

#### G. 10 pozostałych wadliwych / niepierwotnych źródeł
- `skills/cyber-resilience-act/sources.extra.json:125` (`hlc.com` — zniekształcona domena Hogan Lovells -> zastąpić `recht.bund.de/bgbl/1/2026/355/VO.html`) i `:131` (`cyberresilienceact.eu` -> strona KE)
- `skills/data-act-and-switching/sources.extra.json:60` (`dirittobancario.it` -> `digital-strategy.ec.europa.eu`)
- `skills/contract-review/sources.extra.json:55` (`trans.info` -> dokument KE), `:70-73` (PZP `Dz.U. 2024 poz. 1320` -> `Dz.U. 2026 poz. 793`) i `:112` (`codes.droit.org` -> Légifrance)
- `skills/security-questionnaire/sources.extra.json:161` (`codes.droit.org` -> Légifrance)
- `skills/launch-compliance-check/sources.extra.json:260` (`axl.cefan.ulaval.ca` -> Légifrance Loi Toubon)
- `skills/shareholders-agreement/sources.extra.json:188` (`legalstart.fr` -> Légifrance Code de commerce art. L227-15/L227-19)
- `skills/ai-agent-liability/sources.extra.json:291` (`lexetius.com` -> `juris.bundesgerichtshof.de`)
- `skills/positioning/sources.extra.json:19` (`wikipedia.org` -> źródło pierwotne książki G. Moore'a)
- `skills/incident-and-breach-response/sources.extra.json:55` (skrócony URL ENISA SRP -> pełny URL jak w `cyber-resilience-act/sources.extra.json:77`)
- `skills/skill-authoring/sources.extra.json:7` (zbędne `.md` na końcu URL Claude Help Center)

---

## 7. Zalecana kolejność wdrażania poprawek i weryfikacja końcowa

1. **Etap 1 (Blokery techniczne i prawne — `C-01`–`C-13`):** naprawić YAML w `specialist-review/SKILL.md`, błędy skryptów (`cookbook_tool.py`, `cap_table.py`, `obligations.py`, `incorporation_documents.py`), kluczowe błędy prawa PL/DE/FR/NL/UE (BGH I ZR 200/25, e-Doręczenia, PCC od P.S.A., art. 210 KSH, Omnibus 30 dni PL/FR, art. 11a CRD, FR SARL/SA, NL telemarketing) oraz rejestr `company-documents/assets/documents.json`.
2. **Etap 2 (Skrypty, kalkulatory i dane programów — `H-31`–`H-44`, `M-20`–`M-22`):** poprawić pozostałe skrypty domenowe, `document.py`, `programmes.py`, `validate.py`, dwa kalkulatory podatkowe (`founder-social-insurance`, `company-taxes`) oraz zamknąć/zaktualizować wpisy w `data/programmes.json` (`eis-startup-grant`, `gruendungsstipendium-nrw`, `invest-bafa`, `startup-booster-poland`, `28digital-co-creation`, `jei`, `startup-voucher-portugal`).
3. **Etap 3 (Polskie szablony `.pl.html` i parytet EN/PL — `H-24`–`H-30`, `M-16`–`M-19`):** usunąć sprzeczności formy elektronicznej w `b2b-contracts`, dodać głosowanie tajne w `shareholders-resolution.pl.html`, poprawić `dpa.pl.html`, `trial-agreement.html`, `special-terms.html`, `partner-agreement.html`, `contractor-agreement.pl.html`, `employment-contract.pl.html`, przetłumaczyć 8 wierszy w `financial-model-template.pl.md`, uzupełnić brakujące szablony PL (`separation-heads.pl.html`, `processor-notice.pl.html`) i zamienić 18 znaków `&` na `&amp;`.
4. **Etap 4 (Uzupełnienia prawne i źródła — `H-01`–`H-23`, `M-01`–`M-15`, `M-23`–`M-25`, `L-01`–`L-26`):** zaktualizować pozostałe pliki `references/*.md`, hurtowo podmienić wadliwe linki z sekcji 6.3, zsynchronizować `README.md` i `README.pl.md` oraz naprawić numerację kroków.
5. **Obowiązkowa walidacja po każdym etapie (zgodnie z `AGENTS.md`):**
   ```bash
   python3 scripts/build.py && python3 scripts/validate.py && python3 -m unittest discover tests
   ```
   Dodatkowo po naprawie YAML i skryptów zaleca się dopisanie testów jednostkowych w `tests/` dla każdego naprawionego błędu obliczeniowego/walidacyjnego (`cap_table.py` waterfall i MFN, `cookbook_tool.py` przecinek dziesiętny, `obligations.py` EE/NL/DE, `license_inventory.py` SPDX z nawiasami, `refund_calc.py` `--informed no`, `check_contract.py` PL/FR/EE, `vesting_schedule.py` 31.03, `oss_threshold.py` rok poprzedni, `default_alive.py` `cost_growth > growth`, `liabilities_check.py` przecinek dziesiętny, `document.py` status PL).
