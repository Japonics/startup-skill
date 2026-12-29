Status: draft (projekt). Niesprawdzone przez księgowego. Przed sprawdzeniem nie wysyłaj do inwestora, banku ani instytucji przyznającej dotację.

# Model finansowy: (firma)

36 miesięcy, początek: (RRRR-MM), waluta: (EUR, PLN). Przygotowano: (RRRR-MM-DD).
Tekst w nawiasach okrągłych to podpowiedź: zastąp go. Każda liczba ma status (znane, założone, nieznane) i źródło, które ktoś inny może otworzyć. Stawek podatku i składek szukaj u urzędu, nie w pamięci. Pusta komórka „Ostrożny” lub „Bez rundy” znaczy: tak jak w bazowym.

## 1. Najpierw to, co niewygodne

- Bez nowego finansowania środki skończą się: (miesiąc).
- W scenariuszu ostrożnym: (miesiąc). W bazowym: (miesiąc albo „nie w ciągu 36 miesięcy”).
- Wzrost w modelu: (%) miesięcznie. Wzrost dotychczasowy: (%) miesięcznie z ostatnich (liczba) miesięcy.
- Pieniądze w planie bez podpisanej umowy: (co, ile). Najniższy stan środków, jeśli nie przyjdą: (kwota, miesiąc).
- Trzy założenia, które najmocniej zmieniają wynik: (nazwa, status).

## 2. Założenia

### Stan początkowy (konto i księgi na dzień przed miesiącem 1)

| Założenie | Jednostka | Bazowy | Ostrożny | Bez rundy | Status | Źródło | Jak dobrać wartość |
|---|---|---|---|---|---|---|---|
| Środki na rachunkach bankowych | (waluta) |  |  |  |  |  | Wyciąg bankowy |
| Należności od klientów, z VAT | (waluta) |  |  |  |  |  | Wystawione faktury; model zakłada zapłatę w miesiącu 1 |
| Zobowiązania wobec dostawców i innych wierzycieli | (waluta) |  |  |  |  |  | Model zakłada zapłatę w miesiącu 1 |
| VAT do zapłaty (do zwrotu: minus) | (waluta) |  |  |  |  |  | Od księgowego; model zakłada rozliczenie w miesiącu 1 |
| Zaliczki na PIT i składki do zapłaty | (waluta) |  |  |  |  |  | Od księgowego; model zakłada zapłatę w miesiącu 1 |
| Sprzęt i aktywowane prace rozwojowe, wartość księgowa | (waluta) |  |  |  |  |  | Księgi |
| Przedpłaty klientów na przyszłe okresy | (waluta) |  |  |  |  |  | Zafakturowane umowy roczne: część jeszcze niezrealizowana, bez VAT |

### Abonamenty

| Założenie | Jednostka | Bazowy | Ostrożny | Bez rundy | Status | Źródło | Jak dobrać wartość |
|---|---|---|---|---|---|---|---|
| Dziś płacący klienci w planach miesięcznych | liczba |  |  |  |  |  | Z systemu rozliczeń, nie z liczby rejestracji |
| Dziś płacący klienci w planach rocznych | liczba |  |  |  |  |  | Model zakłada odnowienia równo w ciągu pierwszego roku |
| Pierwszy miesiąc, w którym nowi klienci mogą płacić | nr miesiąca |  |  |  |  |  | 1, jeżeli sprzedaż już trwa |
| Nowi klienci w pierwszym miesiącu sprzedaży | liczba |  |  |  |  |  | Średnia z ostatnich trzech miesięcy |
| Miesięczny wzrost liczby nowych klientów | % |  |  |  |  |  | Porównaj z własną historią przychodów |
| Najwięcej nowych klientów miesięcznie, których obsłuży zespół | liczba |  |  |  |  |  | Liczba osób x liczba umów na osobę miesięcznie. Zatrzymuje krzywą |
| Miesięczny odpływ klientów z planów miesięcznych | % |  |  |  |  |  | Policzony na własnych danych |
| Cena za klienta miesięcznie, bez VAT | (waluta) |  |  |  |  |  | Średnia faktycznie płacona, po rabatach |
| Roczna podwyżka cen | % |  |  |  |  |  | Tylko jeżeli pozwala na to umowa |
| Nowi klienci płacący za rok z góry | % |  |  |  |  |  | Policzone na własnych danych |
| Rabat za płatność za rok z góry | % |  |  |  |  |  | Własny cennik |
| Umowy roczne, które są odnawiane | % |  |  |  |  |  | Nieznane przed pierwszymi odnowieniami: napisz to wprost |

### Opłaty za użycie

| Założenie | Jednostka | Bazowy | Ostrożny | Bez rundy | Status | Źródło | Jak dobrać wartość |
|---|---|---|---|---|---|---|---|
| Liczba użyć na klienta miesięcznie | liczba |  |  |  |  |  | Zapytania, dokumenty, minuty: z logów |
| Użycia płatne ponad abonament | % |  |  |  |  |  | 0, jeżeli użycie jest w cenie |
| Cena jednego płatnego użycia, bez VAT | (waluta) |  |  |  |  |  | Cennik |

### Koszty obsługi klientów

| Założenie | Jednostka | Bazowy | Ostrożny | Bez rundy | Status | Źródło | Jak dobrać wartość |
|---|---|---|---|---|---|---|---|
| Koszt AI i hostingu jednego użycia | (waluta) |  |  |  |  |  | Cennik dostawcy x tokeny lub sekundy z logów |
| Hosting i narzędzia, stały koszt miesięczny | (waluta) |  |  |  |  |  | Faktury |
| Hosting, dane, wiadomości na klienta miesięcznie | (waluta) |  |  |  |  |  | Faktury / liczba klientów |
| Prowizje za płatności, udział w kwocie faktur | % |  |  |  |  |  | Cennik dostawcy |
| Płatny marketing na nowego klienta | (waluta) |  |  |  |  |  | Wydatki na reklamę i wydarzenia / pozyskani tak nowi klienci |

### Zespół i pozostałe koszty

| Założenie | Jednostka | Bazowy | Ostrożny | Bez rundy | Status | Źródło | Jak dobrać wartość |
|---|---|---|---|---|---|---|---|
| Roczna podwyżka wynagrodzeń | % |  |  |  |  |  | Załóż ją; pierwsza przypada w miesiącu 13 |
| Część kosztu wynagrodzeń płatna w następnym miesiącu | % |  |  |  |  |  | Zaliczki na PIT i składki: z listy płac albo od księgowego |
| Nowe osoby zaczynają później o | miesiące |  |  |  |  |  | Okresy wypowiedzenia w Europie są długie |
| Pozostałe koszty wyższe od planu o | % |  |  |  |  |  | Dla scenariusza ostrożnego |

### Terminy płatności

| Założenie | Jednostka | Bazowy | Ostrożny | Bez rundy | Status | Źródło | Jak dobrać wartość |
|---|---|---|---|---|---|---|---|
| Faktury opłacane po miesiącu wystawienia | % |  |  |  |  |  | Z listy należności. Płatności kartą: 0 |
| Późniejsze faktury opłacane są po | miesiące |  |  |  |  |  | Rzeczywisty czas do zapłaty, a nie termin z umowy |
| Dostawcom płacimy po | miesiące |  |  |  |  |  | 0 przy płatności kartą i abonamentach |

### VAT (sprawdź przepisy u organu podatkowego; zapytaj księgowego)

| Założenie | Jednostka | Bazowy | Ostrożny | Bez rundy | Status | Źródło | Jak dobrać wartość |
|---|---|---|---|---|---|---|---|
| Średnia stawka VAT od sprzedaży | % |  |  |  |  |  | Sprawdź u właściwego organu albo zapytaj księgowego. Zapisz stronę i datę. |
| Sprzedaż, od której naliczamy VAT | % |  |  |  |  |  | Bez odwrotnego obciążenia, eksportu i sprzedaży zwolnionej |
| Średnia stawka VAT od zakupów | % |  |  |  |  |  | Sprawdź u właściwego organu albo zapytaj księgowego. Zapisz stronę i datę. |
| Zakupy z VAT podlegającym odliczeniu | % |  |  |  |  |  | Bez wynagrodzeń i odwrotnego obciążenia. Firma zwolniona: 0, a koszty wpisz z VAT |
| Okres rozliczeniowy VAT, miesiące | 1, 2, 3, 6 lub 12 |  |  |  |  |  | Sprawdź u właściwego organu albo zapytaj księgowego. Zapisz stronę i datę. |
| VAT płacimy po końcu okresu, po | miesiące |  |  |  |  |  | Sprawdź u właściwego organu albo zapytaj księgowego. Zapisz stronę i datę. |
| Zwrot VAT przychodzi po końcu okresu, po | miesiące |  |  |  |  |  | Sprawdź u właściwego organu albo zapytaj księgowego. Zapisz stronę i datę. |

### Podatek dochodowy (CIT), w uproszczeniu

| Założenie | Jednostka | Bazowy | Ostrożny | Bez rundy | Status | Źródło | Jak dobrać wartość |
|---|---|---|---|---|---|---|---|
| Stawka podatku dochodowego | % |  |  |  |  |  | Sprawdź u właściwego organu albo zapytaj księgowego. Zapisz stronę i datę. |
| Straty z lat ubiegłych do odliczenia | (waluta) |  |  |  |  |  | Zeznanie podatkowe |
| Część rocznego dochodu, którą mogą pokryć straty | % |  |  |  |  |  | Sprawdź u właściwego organu albo zapytaj księgowego. Zapisz stronę i datę. |
| Ostatni miesiąc kalendarzowy roku podatkowego | nr miesiąca |  |  |  |  |  | Umowa spółki albo rejestr |
| Podatek płacimy po końcu roku, po | miesiące |  |  |  |  |  | Sprawdź u właściwego organu albo zapytaj księgowego. Zapisz stronę i datę. |

### Zasady rachunkowości

| Założenie | Jednostka | Bazowy | Ostrożny | Bez rundy | Status | Źródło | Jak dobrać wartość |
|---|---|---|---|---|---|---|---|
| Okres amortyzacji sprzętu | miesiące |  |  |  |  |  | Od księgowego |
| Wynagrodzenia zespołu produktu aktywowane w bilansie | % |  |  |  |  |  | 0, dopóki księgowy nie potwierdzi warunków. Nie zmienia stanu środków |
| Okres amortyzacji prac rozwojowych | miesiące |  |  |  |  |  | Od księgowego |

### Przełączniki finansowania i rezerwa gotówkowa

| Założenie | Jednostka | Bazowy | Ostrożny | Bez rundy | Status | Źródło | Jak dobrać wartość |
|---|---|---|---|---|---|---|---|
| Rundy i pożyczki bez umowy dochodzą do skutku (1/0) | 1 lub 0 |  |  |  |  |  | 0 w scenariuszu Bez rundy |
| Rundy i pożyczki bez umowy przychodzą później o | miesiące |  |  |  |  |  | Zatrudnienia zależne od rundy przesuwają się razem z nią |
| Dotacje bez umowy dochodzą do skutku (1/0) | 1 lub 0 |  |  |  |  |  | Uczciwa wartość do czasu podpisania umowy to 0 |
| Wypłaty dotacji przychodzą później o | miesiące |  |  |  |  |  | Zapytaj wcześniejszego beneficjenta, ile to naprawdę trwało |
| Rezerwa gotówkowa, poniżej której nie schodzimy | (waluta) |  |  |  |  |  | Praktyczna reguła: trzymiesięczne koszty |
| Wykorzystanie środków: pierwszy miesiąc | nr miesiąca |  |  |  |  |  | Miesiąc wpływu rundy |
| Wykorzystanie środków: liczba miesięcy | miesiące |  |  |  |  |  | Na jak długo runda ma wystarczyć |

## 3. Plany

### Usługi i sprzedaż jednorazowa

| Nazwa | Kwota w pierwszym miesiącu | Wzrost miesięczny | Pierwszy miesiąc | Ostatni miesiąc | Koszt bezpośredni, udział w sprzedaży | Status | Źródło |
|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |

### Zespół: stanowiska, nigdy nazwiska

| Nazwa | Zespół | Liczba osób | Wynagrodzenie brutto miesięcznie na osobę | Koszty pracodawcy ponad brutto | Pierwszy miesiąc | Ostatni miesiąc | Jednorazowy koszt rekrutacji | Tylko jeśli dojdzie do rundy | Status | Źródło |
|---|---|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |

Do wyboru: Zespół: produkt, sprzedaż, obsługa, zarząd i biuro. Tylko jeśli dojdzie do rundy: tak, nie.

### Pozostałe koszty i sprzęt, bez VAT

| Nazwa | Kategoria | Kwota miesięcznie | Wzrost roczny | Pierwszy miesiąc | Ostatni miesiąc | Tylko jeśli dojdzie do rundy | Status | Źródło |
|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |

Do wyboru: Kategoria: marketing, technologia, doradcy, biuro, inne, sprzęt. Tylko jeśli dojdzie do rundy: tak, nie.

### Dotacje refundujące koszty

| Nazwa | Dotacja, pełna kwota | Intensywność: udział w kosztach kwalifikowalnych | Początek projektu | Koniec projektu | Zaliczka | Zatrzymane do końcowego rozliczenia | Rozliczenie co ile miesięcy | Wypłata po rozliczeniu, po ilu miesiącach | Ostatnia część po końcu projektu, po ilu miesiącach | Umowa podpisana | Status | Źródło |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |

Do wyboru: Umowa podpisana: tak, nie.

### Rundy, pożyczki i pożyczki konwertowalne

| Nazwa | Rodzaj | Kwota | Miesiąc wpływu | Koszty prawne i inne koszty transakcji | Oprocentowanie roczne | Pożyczka: karencja w spłacie, miesiące | Pożyczka: okres spłaty w miesiącach | Konwertowalna: zamiana na udziały w miesiącu | Konwertowalna: termin spłaty w miesiącu | Podpisane | Status | Źródło |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |  |  |  |  |  |
|  |  |  |  |  |  |  |  |  |  |  |  |  |

Do wyboru: Rodzaj: udziały, pożyczka, pożyczka konwertowalna. Podpisane: tak, nie.

## 4. Wyniki

### Trzy scenariusze

|  | Bazowy | Ostrożny | Bez rundy |
|---|---|---|---|
| Środki kończą się |  |  |  |
| Najniższy stan środków |  |  |  |
| Pierwszy miesiąc poniżej rezerwy gotówkowej |  |  |  |
| Środki po miesiącu 12 |  |  |  |
| Środki po miesiącu 24 |  |  |  |
| Środki po miesiącu 36 |  |  |  |

### Rachunek zysków i strat (wariant uproszczony)

|  | Rok 1 | Rok 2 | Rok 3 |
|---|---|---|---|
| Abonamenty |  |  |  |
| Opłaty za użycie |  |  |  |
| Usługi i sprzedaż jednorazowa |  |  |  |
| **Przychody netto ze sprzedaży** |  |  |  |
| AI i hosting zależne od użycia |  |  |  |
| Hosting |  |  |  |
| Prowizje za płatności |  |  |  |
| Koszty bezpośrednie usług i sprzedaży jednorazowej |  |  |  |
| Wynagrodzenia: obsługa i wdrożenia |  |  |  |
| **Zysk brutto ze sprzedaży** |  |  |  |
| Przychody z dotacji (w miarę ponoszenia kosztów) |  |  |  |
| Wynagrodzenia: produkt, bez części aktywowanej |  |  |  |
| Wynagrodzenia: sprzedaż i marketing |  |  |  |
| Wynagrodzenia: zarząd i biuro |  |  |  |
| Marketing |  |  |  |
| Technologia dla zespołu |  |  |  |
| Księgowość, prawnicy, doradcy |  |  |  |
| Biuro |  |  |  |
| Inne, z jednorazowymi kosztami rekrutacji |  |  |  |
| **Wynik przed amortyzacją, odsetkami i podatkiem (EBITDA)** |  |  |  |
| Amortyzacja |  |  |  |
| Odsetki |  |  |  |
| Koszty pozyskania finansowania |  |  |  |
| **Wynik brutto (przed opodatkowaniem)** |  |  |  |
| Podatek dochodowy (CIT) |  |  |  |
| **Wynik netto** |  |  |  |

### Przepływy pieniężne (metoda bezpośrednia)

|  | Rok 1 | Rok 2 | Rok 3 |
|---|---|---|---|
| Wpływy od klientów, z VAT |  |  |  |
| Wpływy z dotacji |  |  |  |
| Płatności dla dostawców i za sprzęt, z VAT |  |  |  |
| Wynagrodzenia, zaliczki na PIT i składki |  |  |  |
| VAT zapłacony (minus) lub zwrócony |  |  |  |
| Podatek dochodowy (CIT) |  |  |  |
| **Przepływy z działalności bieżącej, z zakupem sprzętu** |  |  |  |
| Wpłaty na kapitał własny |  |  |  |
| Otrzymane pożyczki, także konwertowalne |  |  |  |
| Spłata pożyczek |  |  |  |
| Odsetki i koszty pozyskania finansowania |  |  |  |
| **Środki pieniężne na koniec miesiąca** |  |  |  |
| W tym należne państwu (VAT, PIT, składki, CIT) |  |  |  |

### Bilans

|  | Rok 1 | Rok 2 | Rok 3 |
|---|---|---|---|
| Środki pieniężne |  |  |  |
| Należności od klientów |  |  |  |
| Należności z tytułu dotacji |  |  |  |
| Należności z tytułu VAT |  |  |  |
| Sprzęt i aktywowane prace rozwojowe |  |  |  |
| **Aktywa razem** |  |  |  |
| Zobowiązania wobec dostawców |  |  |  |
| Zobowiązania z tytułu PIT i składek |  |  |  |
| Zobowiązania z tytułu VAT |  |  |  |
| Zobowiązania z tytułu CIT |  |  |  |
| Przychody przyszłych okresów (przedpłaty klientów) |  |  |  |
| Przychody przyszłych okresów (dotacje) |  |  |  |
| Zobowiązania z tytułu pożyczek |  |  |  |
| Pożyczki konwertowalne, z odsetkami |  |  |  |
| **Zobowiązania i przychody przyszłych okresów** |  |  |  |
| **Kapitał własny (stan pocz., wpłaty, wyniki)** |  |  |  |
| Kontrola: aktywa minus pasywa (musi być 0) |  |  |  |

### Wskaźniki, o które pytają inwestorzy

|  | Rok 1 | Rok 2 | Rok 3 |
|---|---|---|---|
| Płacący klienci |  |  |  |
| Miesięczny przychód powtarzalny (MRR) |  |  |  |
| Roczny przychód powtarzalny (ARR = MRR x 12) |  |  |  |
| Marża brutto ze sprzedaży |  |  |  |
| Liczba osób |  |  |  |
| Zużycie gotówki netto (bez nowego finansowania) |  |  |  |
| Na ile miesięcy wystarczy środków bez kwot należnych państwu (0: brak zużycia) |  |  |  |

### Środki na koniec każdego miesiąca

| Miesiąc | Bazowy | Ostrożny | Bez rundy |
|---|---|---|---|
| 1 |  |  |  |
| 2 |  |  |  |
| 3 |  |  |  |
| 4 |  |  |  |
| 5 |  |  |  |
| 6 |  |  |  |
| 7 |  |  |  |
| 8 |  |  |  |
| 9 |  |  |  |
| 10 |  |  |  |
| 11 |  |  |  |
| 12 |  |  |  |
| 13 |  |  |  |
| 14 |  |  |  |
| 15 |  |  |  |
| 16 |  |  |  |
| 17 |  |  |  |
| 18 |  |  |  |
| 19 |  |  |  |
| 20 |  |  |  |
| 21 |  |  |  |
| 22 |  |  |  |
| 23 |  |  |  |
| 24 |  |  |  |
| 25 |  |  |  |
| 26 |  |  |  |
| 27 |  |  |  |
| 28 |  |  |  |
| 29 |  |  |  |
| 30 |  |  |  |
| 31 |  |  |  |
| 32 |  |  |  |
| 33 |  |  |  |
| 34 |  |  |  |
| 35 |  |  |  |
| 36 |  |  |  |

### Wykorzystanie środków

| Przeznaczenie | (waluta) | Udział |
|---|---|---|
|  |  |  |
|  |  |  |
|  |  |  |

## 5. Pytania do księgowej lub księgowego

- (stan początkowy, koszty pracodawcy, okres VAT, straty, dotacje, prace rozwojowe)

## 6. Czego jeszcze nie wiemy

- (założenie, jak i do kiedy to sprawdzimy)
