"""Every text of the report in other languages. The English text in the scripts is the key.

To add a language: copy the table, translate the right-hand side, add the months and the entry in LANGUAGES.
tests/test_models.py finds a text that is missing here.
"""

PL = {
    "Profit and loss, cash flow and balance sheet": "Rachunek wyników, przepływy pieniężne i bilans",
    "Base scenario, {0}. Years of the model: months 1 to 12, 13 to 24, 25 to 36.": "Scenariusz bazowy, {0}. Lata modelu: miesiące 1-12, 13-24, 25-36.",
    "Cash at the end of each month": "Środki na koniec każdego miesiąca",
    # frame, scenarios
    "Status: draft. Not reviewed by an accountant. Do not send to an investor, a bank or a grant body before review.":
        "Status: draft (projekt). Niesprawdzone przez księgowego. Przed sprawdzeniem nie wysyłaj do inwestora, banku ani instytucji przyznającej dotację.",
    "Financial model: {0}": "Model finansowy: {0}",
    "Company": "Spółka",
    "Assumptions": "Założenia", "Use of funds": "Wykorzystanie środków",
    "Base": "Bazowy", "Low": "Ostrożny", "No raise": "Bez rundy",
    "{cur}": "{cur}", "number": "liczba", "%": "%", "months": "miesiące", "month number": "nr miesiąca", "1 or 0": "1 lub 0", "1, 2, 3, 6 or 12": "1, 2, 3, 6 lub 12",
    # choices of the drop-down lists
    "known": "znane", "assumed": "założone", "unknown": "nieznane", "yes": "tak", "no": "nie", "none": "brak",
    "product": "produkt", "sales": "sprzedaż", "service": "obsługa", "admin": "zarząd i biuro",
    "marketing": "marketing", "technology": "technologia", "professional": "doradcy", "office": "biuro", "other": "inne", "equipment": "sprzęt",
    "equity": "udziały", "loan": "pożyczka", "convertible": "pożyczka konwertowalna",
    # words shared by several places
    "line {0}": "wiersz {0}", "Name": "Nazwa", "Status": "Status", "Source": "Źródło", "Figures": "Dane", "Share": "Udział", "Together": "Razem",
    "Change": "Zmiana", "Lowest cash": "Najniższy stan środków", "Cash ends": "Środki kończą się", "{0} in month {1}": "{0} w miesiącu {1}",
    "{0} (month {1})": "{0} (miesiąc {1})", "not within 36 months": "nie w ciągu 36 miesięcy", "before month 1": "przed miesiącem 1", "Purpose": "Przeznaczenie",
    "Effect on cash in month {0}": "Wpływ na stan środków w miesiącu {0}",
    "Cash after month {0}": "Środki po miesiącu {0}", "Revenue in year {0}": "Przychody w roku {0}", "Net result in year {0}": "Wynik netto w roku {0}",
    "Yearly recurring revenue in month 36": "Roczny przychód powtarzalny (ARR) w miesiącu 36", "Paying customers in month 36": "Płacący klienci w miesiącu 36",
    "People in month 36": "Liczba osób w miesiącu 36", "Gross margin in year 3": "Marża brutto ze sprzedaży w roku 3",
    "What moves the result most": "Co najmocniej zmienia wynik",
    # report
    "36 months, starting in {0}, amounts in {1}. A plan built on the assumptions below, not a prediction.":
        "36 miesięcy, początek: {0}, kwoty w {1}. To plan oparty na poniższych założeniach, a nie prognoza tego, co się wydarzy.",
    "First, the uncomfortable part": "Najpierw to, co niewygodne",
    "**Without new money the cash ends {0}.**": "**Bez nowego finansowania środki skończą się {0}.**",
    "Without new money the cash lasts the whole 36 months, if the assumptions hold.": "Bez nowego finansowania środków wystarczy na całe 36 miesięcy, o ile założenia się sprawdzą.",
    "**Even with the round and everything in the base scenario, the cash ends {0}.** The plan does not work as written.":
        "**Nawet z rundą i wszystkim, co zakłada scenariusz bazowy, środki skończą się {0}.** W tej postaci plan się nie domyka.",
    "In the low scenario the cash ends {0}.": "W scenariuszu ostrożnym środki skończą się {0}.",
    "In the low scenario the cash lasts the whole 36 months.": "W scenariuszu ostrożnym środków wystarczy na całe 36 miesięcy.",
    "The base scenario counts on money nobody has signed: {0}. If the plan were spent as written and none of it came, the lowest point would be {1}, {2}.":
        "Scenariusz bazowy liczy na pieniądze, na które nie ma podpisanej umowy: {0}. Gdyby wydatki poszły zgodnie z planem, a te pieniądze nie przyszły, najniższy stan środków wyniósłby {1}, {2}.",
    "Revenue grows by {0} a month over the first twelve months.": "Przychody rosną o {0} miesięcznie przez pierwsze dwanaście miesięcy.",
    "The last {0} months grew by {1}, compounded.": "W okresie historycznym (liczba miesięcy: {0}) rosły o {1} miesięcznie, licząc procentem składanym.",
    "There is no revenue history to compare it with.": "Nie ma historii przychodów, z którą można to porównać.",
    "Of {0} inputs {1} are known, {2} assumed and {3} unknown.": "Liczba danych wejściowych: {0}. Znane: {1}, założone: {2}, nieznane: {3}.",
    "If debts may not be paid when they fall due, directors in many European countries have duties with short deadlines. See a lawyer when it shows here, not when the account is empty.":
        "Jeżeli zobowiązania mogą nie zostać zapłacone w terminie, na członkach zarządu w wielu krajach Europy ciążą obowiązki z krótkimi terminami. Idź do prawnika, gdy widać to tutaj, a nie gdy konto jest puste.",
    "Three scenarios": "Trzy scenariusze",
    "First month below the reserve": "Pierwszy miesiąc poniżej rezerwy gotówkowej",
    "Each assumption of the base scenario made worse by a fifth, or three months later. Sorted by the effect on cash in month {0}.":
        "Każde założenie scenariusza bazowego pogorszone o jedną piątą albo przesunięte o trzy miesiące. Kolejność według wpływu na stan środków w miesiącu {0}.",
    "Base scenario, month {0} to {1}. Costs as they are incurred, without VAT.": "Scenariusz bazowy, miesiące od {0} do {1}. Koszty w miesiącu poniesienia, bez VAT.",
    "Cash before month {0}: {1}. Cash after month {2}: {3}.": "Środki przed miesiącem {0}: {1}. Środki po miesiącu {2}: {3}.",
    "Check before you use it": "Sprawdź przed użyciem",
    "Nothing found by the script. That does not make the assumptions right.": "Skrypt niczego nie znalazł. To nie znaczy, że założenia są trafne.",
    "Left at the model's default (nothing entered): {0}.": "Pozostawione wartości domyślne modelu (nic nie wpisano): {0}.",
    "How the model simplifies": "Uproszczenia modelu",
    "Customers are averages, so fractions appear. Yearly plans are earned in twelve equal parts. VAT follows the invoice date, not the payment. "
    "Corporate tax is calculated once a tax year without advance payments, reliefs or differences between accounting and tax. Costs of raising money are an expense. "
    "A convertible stays a debt until the month you gave for its conversion. Grants are earned evenly over the project. The accountant decides what the books will really show.":
        "Liczby klientów są średnimi, dlatego pojawiają się ułamki. Przychód z planów rocznych jest rozliczany w dwunastu równych częściach. VAT liczony jest od daty faktury, a nie zapłaty. "
        "Podatek dochodowy (CIT) jest liczony raz na rok podatkowy, bez zaliczek, ulg i różnic między wynikiem księgowym a podatkowym; model nie tworzy rezerwy ani aktywów z tytułu odroczonego podatku. "
        "Koszty pozyskania finansowania obciążają wynik. Pożyczka konwertowalna pozostaje zobowiązaniem do miesiąca, w którym według Twoich danych zamienia się na udziały. "
        "Przychód z dotacji rozłożony jest równo na czas projektu. O tym, co naprawdę znajdzie się w księgach, decyduje księgowy.",
    # warnings
    '{0} for "{1}" is a placeholder: the value is unknown.': "{0} w pozycji „{1}” to wartość tymczasowa: prawdziwa nie jest znana.",
    "{0}: unknown, the figures are placeholders.": "{0}: nieznane, liczby są tymczasowe.",
    "The balance sheet is out by {0}: the model has a fault. Do not use it.": "Bilans nie zgadza się o {0}: model zawiera błąd. Nie używaj go.",
    "Fewer than four months of revenue: the growth rate has no history behind it.": "Mniej niż cztery miesiące przychodów: tempo wzrostu nie ma oparcia w historii.",
    "The model grows revenue by {0} a month in its first year. Your last {1} months grew by {2}. Say what changes, or use your own rate.":
        "W pierwszym roku modelu przychody rosną o {0} miesięcznie. W okresie historycznym (liczba miesięcy: {1}) rosły o {2}. Napisz, co się zmieni, albo przyjmij własne dotychczasowe tempo.",
    "New customers grow without a ceiling. Set new_max: how many can this team win and set up in a month?": "Liczba nowych klientów rośnie bez ograniczeń. Ustaw new_max: ilu klientów ten zespół zdoła pozyskać i wdrożyć w miesiącu?",
    "Churn is zero. Nobody keeps every customer: count who left.": "Odpływ klientów wynosi zero. Nikt nie zatrzymuje wszystkich: policz, kto odszedł.",
    "The low scenario is the same as the base. Give it fewer customers, a higher churn, a later round and later grants.": "Scenariusz ostrożny jest taki sam jak bazowy. Przyjmij w nim mniej klientów, większy odpływ, późniejszą rundę i późniejsze dotacje.",
    "The low scenario ends with more cash than the base. Check what you entered as low.": "Scenariusz ostrożny kończy się wyższym stanem środków niż bazowy. Sprawdź, co wpisano jako low.",
    "Somebody works without pay. Show what the job would cost: the plan is not real until it can pay the founders.": "Ktoś pracuje bez wynagrodzenia. Pokaż, ile kosztowałaby ta praca: plan jest realny dopiero wtedy, gdy stać go na wynagrodzenia założycieli.",
    "No use of AI or hosting per customer is entered. If the product calls a model, that cost grows with customers.": "Nie wpisano użycia AI ani hostingu na klienta. Jeżeli produkt korzysta z modelu AI, ten koszt rośnie razem z liczbą klientów.",
    "No pay rise in three years.": "Przez trzy lata nikt nie dostaje podwyżki.",
    "Every customer pays in the month of the invoice. True for cards, rarely for companies and never for public bodies.": "Każdy klient płaci w miesiącu wystawienia faktury. Tak jest przy płatności kartą, rzadko w firmach, a w instytucjach publicznych nigdy.",
    "No VAT in the model. Right only if sales and purchases carry none.": "W modelu nie ma VAT. To poprawne tylko wtedy, gdy nie ma go ani w sprzedaży, ani w zakupach.",
    "{0}: unsigned money in month {1}. Raising often takes six months or more: test a delay.": "{0}: pieniądze bez podpisanej umowy już w miesiącu {1}. Pozyskanie finansowania często trwa pół roku lub dłużej: sprawdź wariant z opóźnieniem.",
    "{0}: falls due in month {1} and does not convert in the model. Where would the money come from?": "{0}: termin spłaty przypada w miesiącu {1}, a w modelu nie ma konwersji na udziały. Skąd wezmą się pieniądze?",
    "{0}: without a round it does not convert and falls due in month {1}, with {2} owed on all convertibles. The no-raise scenario does not repay it.":
        "{0}: bez rundy nie dojdzie do konwersji, a termin spłaty przypada w miesiącu {1}. Zobowiązanie ze wszystkich pożyczek konwertowalnych wyniesie wtedy {2}. Scenariusz „Bez rundy” nie uwzględnia tej spłaty.",
    "{0}: to earn it you must spend about {1} of eligible costs by month {2}; the whole plan spends {3} in that time. Check what counts as eligible.":
        "{0}: aby rozliczyć dotację, trzeba do miesiąca {2} ponieść około {1} kosztów kwalifikowalnych, a cały plan przewiduje w tym czasie {3}. Sprawdź, które koszty są kwalifikowalne.",
    "{0}: not signed, and the base scenario counts it. Set grant_on to 0 to see the plan without it.": "{0}: bez podpisanej umowy, a scenariusz bazowy na to liczy. Ustaw grant_on na 0, żeby zobaczyć plan bez tej dotacji.",
    "{0}: no source. Read it at the authority, write the page and the day.": "{0}: brak źródła. Sprawdź u właściwego organu, zapisz stronę i datę.",
    "{0}: employer's cost without a source. Read it at the authority or ask the accountant.": "{0}: koszty pracodawcy bez źródła. Sprawdź u właściwego organu albo zapytaj księgowego.",
    # sensitivity
    "a fifth higher": "o jedną piątą więcej", "a fifth lower": "o jedną piątą mniej", "3 months more": "o 3 miesiące dłużej", "3 months later": "3 miesiące później", "none for 3 months": "brak przez 3 miesiące",
    "Pay of all roles": "Wynagrodzenia na wszystkich stanowiskach", "New hires": "Nowe zatrudnienia", "Other costs": "Pozostałe koszty", "Unsigned round": "Runda bez podpisanej umowy",
    "3 months later, with its hires": "3 miesiące później, razem z zatrudnieniami", "a fifth smaller, same spending": "o jedną piątą mniejsza, wydatki bez zmian",
    "Grant payments": "Wypłaty dotacji", "Unsigned grants": "Dotacje bez podpisanej umowy", "refused": "odmowa przyznania",
    # use of funds
    "Product team": "Zespół produktu", "Sales and marketing team": "Zespół sprzedaży i marketingu", "Support and delivery team": "Zespół obsługi i wdrożeń", "Management and office team": "Zarząd i biuro",
    "AI, hosting and other direct costs": "AI, hosting i inne koszty bezpośrednie", "Advisers": "Doradcy", "Office, hiring and other": "Biuro, rekrutacja i inne",
    "Equipment": "Sprzęt", "Interest, loans repaid, cost of the deal": "Odsetki, spłata pożyczek, koszty transakcji",

    "Rounds, loans and convertibles": "Rundy, pożyczki i pożyczki konwertowalne",
    # sheet Summary



    # assumptions
    "Assumption": "Założenie", "Unit": "Jednostka", "How to choose it": "Jak dobrać wartość",
    "Opening position (the bank and the books on the day before month 1)": "Stan początkowy (konto i księgi na dzień przed miesiącem 1)",
    "Cash in the bank": "Środki na rachunkach bankowych", "Bank statement": "Wyciąg bankowy",
    "Customers owe us, with VAT": "Należności od klientów, z VAT", "Invoices out; assumed paid in month 1": "Wystawione faktury; model zakłada zapłatę w miesiącu 1",
    "We owe suppliers and other creditors": "Zobowiązania wobec dostawców i innych wierzycieli", "Assumed paid in month 1": "Model zakłada zapłatę w miesiącu 1",
    "VAT owed (a refund due to us: minus)": "VAT do zapłaty (do zwrotu: minus)", "Accountant; assumed settled in month 1": "Od księgowego; model zakłada rozliczenie w miesiącu 1",
    "Payroll tax and contributions owed": "Zaliczki na PIT i składki do zapłaty", "Accountant; assumed paid in month 1": "Od księgowego; model zakłada zapłatę w miesiącu 1",
    "Equipment and capitalised development, book value": "Sprzęt i aktywowane prace rozwojowe, wartość księgowa", "Books": "Księgi",
    "Paid in advance by customers, not yet earned": "Przedpłaty klientów na przyszłe okresy", "Yearly contracts already invoiced: the part still to deliver, net of VAT": "Zafakturowane umowy roczne: część jeszcze niezrealizowana, bez VAT",
    "Subscriptions": "Abonamenty",
    "Paying customers on monthly plans today": "Dziś płacący klienci w planach miesięcznych", "Billing system, not sign-ups": "Z systemu rozliczeń, nie z liczby rejestracji",
    "Paying customers on yearly plans today": "Dziś płacący klienci w planach rocznych", "Assumed to fall due evenly over the first year": "Model zakłada odnowienia równo w ciągu pierwszego roku",
    "First month in which new customers can pay": "Pierwszy miesiąc, w którym nowi klienci mogą płacić", "1 if already selling": "1, jeżeli sprzedaż już trwa",
    "New customers in the first month of sales": "Nowi klienci w pierwszym miesiącu sprzedaży", "Average of the last three months": "Średnia z ostatnich trzech miesięcy",
    "Growth of new customers a month": "Miesięczny wzrost liczby nowych klientów", "Compare with your own history below": "Porównaj z własną historią przychodów",
    "Most new customers a month the team can win and set up": "Najwięcej nowych klientów miesięcznie, których obsłuży zespół", "People x deals each closes a month. Stops the curve": "Liczba osób x liczba umów na osobę miesięcznie. Zatrzymuje krzywą",
    "Monthly customers who leave each month": "Miesięczny odpływ klientów z planów miesięcznych", "Counted: see unit economics": "Policzony na własnych danych",
    "Price a customer a month, net of VAT": "Cena za klienta miesięcznie, bez VAT", "Average really paid, after discounts": "Średnia faktycznie płacona, po rabatach",
    "Price increase a year": "Roczna podwyżka cen", "Only if the contract allows it": "Tylko jeżeli pozwala na to umowa",
    "New customers who pay a year in advance": "Nowi klienci płacący za rok z góry", "Counted": "Policzone na własnych danych",
    "Discount for paying a year in advance": "Rabat za płatność za rok z góry", "Your price list": "Własny cennik",
    "Yearly contracts that renew": "Umowy roczne, które są odnawiane", "Unknown before the first renewal round: say so": "Nieznane przed pierwszymi odnowieniami: napisz to wprost",
    "Usage": "Opłaty za użycie",
    "Uses per customer a month": "Liczba użyć na klienta miesięcznie", "Requests, documents, minutes: from the logs": "Zapytania, dokumenty, minuty: z logów",
    "Uses charged on top of the subscription": "Użycia płatne ponad abonament", "0 if usage is included": "0, jeżeli użycie jest w cenie",
    "Price of one charged use, net of VAT": "Cena jednego płatnego użycia, bez VAT", "Price list": "Cennik",
    "Cost of serving customers": "Koszty obsługi klientów",
    "AI and hosting cost of one use": "Koszt AI i hostingu jednego użycia", "Provider's price page x tokens or seconds in the logs": "Cennik dostawcy x tokeny lub sekundy z logów",
    "Hosting and tools, fixed a month": "Hosting i narzędzia, stały koszt miesięczny", "Invoices": "Faktury",
    "Hosting, storage, messages per customer a month": "Hosting, dane, wiadomości na klienta miesięcznie", "Invoices / customers": "Faktury / liczba klientów",
    "Payment fees, share of the invoiced amount": "Prowizje za płatności, udział w kwocie faktur", "Provider's price page": "Cennik dostawcy",
    "Paid marketing per new customer": "Płatny marketing na nowego klienta", "Ad and event spend / new customers from it": "Wydatki na reklamę i wydarzenia / pozyskani tak nowi klienci",
    "People and other costs": "Zespół i pozostałe koszty",
    "Pay rise a year": "Roczna podwyżka wynagrodzeń", "Expect one; month 13 is the first": "Załóż ją; pierwsza przypada w miesiącu 13",
    "Part of the pay cost that is due next month": "Część kosztu wynagrodzeń płatna w następnym miesiącu", "Withheld tax and contributions: from a payslip or the accountant": "Zaliczki na PIT i składki: z listy płac albo od księgowego",
    "New hires start later by": "Nowe osoby zaczynają później o", "Notice periods are long in Europe": "Okresy wypowiedzenia w Europie są długie",
    "Other costs higher than planned by": "Pozostałe koszty wyższe od planu o", "For the low scenario": "Dla scenariusza ostrożnego",
    "Getting paid and paying": "Terminy płatności",
    "Invoices paid later than the month they are issued": "Faktury opłacane po miesiącu wystawienia", "Receivables list. Card payments: 0": "Z listy należności. Płatności kartą: 0",
    "Late invoices are paid after": "Późniejsze faktury opłacane są po", "Real days to payment, not the terms": "Rzeczywisty czas do zapłaty, a nie termin z umowy",
    "We pay suppliers after": "Dostawcom płacimy po", "0 for cards and subscriptions": "0 przy płatności kartą i abonamentach",
    "VAT (read the rules at the authority; ask the accountant)": "VAT (sprawdź przepisy u organu podatkowego; zapytaj księgowego)",
    "VAT rate on sales, average": "Średnia stawka VAT od sprzedaży", "Sales on which we charge VAT": "Sprzedaż, od której naliczamy VAT", "Without reverse charge, exports and exempt sales": "Bez odwrotnego obciążenia, eksportu i sprzedaży zwolnionej",
    "VAT rate on purchases, average": "Średnia stawka VAT od zakupów", "Purchases with VAT that we can deduct": "Zakupy z VAT podlegającym odliczeniu",
    "Not salaries, not reverse charge. Exempt company: 0, and enter costs with VAT": "Bez wynagrodzeń i odwrotnego obciążenia. Firma zwolniona: 0, a koszty wpisz z VAT",
    "VAT period, months": "Okres rozliczeniowy VAT, miesiące", "VAT is paid after the period ends by": "VAT płacimy po końcu okresu, po", "A refund arrives after the period ends by": "Zwrot VAT przychodzi po końcu okresu, po",
    "Corporate income tax, simplified": "Podatek dochodowy (CIT), w uproszczeniu",
    "Tax rate on profit": "Stawka podatku dochodowego", "Losses from earlier years that may still be used": "Straty z lat ubiegłych do odliczenia", "Tax return": "Zeznanie podatkowe",
    "Part of a year's profit that old losses may cover": "Część rocznego dochodu, którą mogą pokryć straty", "Last calendar month of the tax year": "Ostatni miesiąc kalendarzowy roku podatkowego",
    "Articles of association or registration": "Umowa spółki albo rejestr", "Tax is paid after the year ends by": "Podatek płacimy po końcu roku, po",
    "Accounting choices": "Zasady rachunkowości",
    "Equipment is written off over": "Okres amortyzacji sprzętu", "Accountant": "Od księgowego",
    "Product team pay booked as an asset": "Wynagrodzenia zespołu produktu aktywowane w bilansie", "0 unless the accountant confirms the conditions. Does not change cash": "0, dopóki księgowy nie potwierdzi warunków. Nie zmienia stanu środków",
    "Capitalised development is written off over": "Okres amortyzacji prac rozwojowych",
    "Funding switches and reserve": "Przełączniki finansowania i rezerwa gotówkowa",
    "Unsigned rounds and loans arrive (1 yes, 0 no)": "Rundy i pożyczki bez umowy dochodzą do skutku (1/0)", "0 in the no-raise scenario": "0 w scenariuszu Bez rundy",
    "Unsigned rounds and loans arrive later by": "Rundy i pożyczki bez umowy przychodzą później o", "Hires marked 'needs the round' move with it": "Zatrudnienia zależne od rundy przesuwają się razem z nią",
    "Unsigned grants arrive (1 yes, 0 no)": "Dotacje bez umowy dochodzą do skutku (1/0)", "0 until the agreement is signed is the honest default": "Uczciwa wartość do czasu podpisania umowy to 0",
    "Grant payments arrive later by": "Wypłaty dotacji przychodzą później o", "Ask a past winner how long it really took": "Zapytaj wcześniejszego beneficjenta, ile to naprawdę trwało",
    "Cash we never want to go below": "Rezerwa gotówkowa, poniżej której nie schodzimy", "Three months of costs is a rule of thumb": "Praktyczna reguła: trzymiesięczne koszty",
    "Use of funds: first month": "Wykorzystanie środków: pierwszy miesiąc", "The month the round arrives": "Miesiąc wpływu rundy",
    "Use of funds: number of months": "Wykorzystanie środków: liczba miesięcy", "How long the round has to last": "Na jak długo runda ma wystarczyć",
    # plans

    "Services and one-off sales": "Usługi i sprzedaż jednorazowa",
    "Amount in first month": "Kwota w pierwszym miesiącu", "Growth a month": "Wzrost miesięczny", "First month": "Pierwszy miesiąc", "Last month (blank: goes on)": "Ostatni miesiąc (puste: bez końca)", "Direct cost, share of sales": "Koszt bezpośredni, udział w sprzedaży",
    "People: roles, never names": "Zespół: stanowiska, nigdy nazwiska",
    "Team": "Zespół", "People": "Liczba osób", "Gross pay a month each": "Wynagrodzenie brutto miesięcznie na osobę", "Employer's cost on top": "Koszty pracodawcy ponad brutto", "First month (1: already here)": "Pierwszy miesiąc (1: już pracuje)",
    "Last month (blank: stays)": "Ostatni miesiąc (puste: zostaje)", "One-off cost of hiring": "Jednorazowy koszt rekrutacji", "Only if the round comes": "Tylko jeśli dojdzie do rundy",
    "Other costs and equipment, net of VAT": "Pozostałe koszty i sprzęt, bez VAT",
    "Category": "Kategoria", "Amount a month": "Kwota miesięcznie", "Growth a year": "Wzrost roczny", "Last month (same as first: one-off)": "Ostatni miesiąc (taki sam jak pierwszy: jednorazowo)",
    "Grants that repay costs": "Dotacje refundujące koszty",
    "Grant, whole amount": "Dotacja, pełna kwota", "Share of eligible costs it covers": "Intensywność: udział w kosztach kwalifikowalnych", "Project starts": "Początek projektu", "Project ends": "Koniec projektu",
    "Paid in advance": "Zaliczka", "Held back until the end": "Zatrzymane do końcowego rozliczenia", "We report every (months)": "Rozliczenie co ile miesięcy", "Money comes after a report by": "Wypłata po rozliczeniu, po ilu miesiącach",
    "Last part comes after the end by": "Ostatnia część po końcu projektu, po ilu miesiącach", "Agreement signed": "Umowa podpisana",
    "Kind": "Rodzaj", "Amount": "Kwota", "Month it arrives (0: already here)": "Miesiąc wpływu (0: już wpłynęło)", "Legal and other costs of the deal": "Koszty prawne i inne koszty transakcji", "Interest a year": "Oprocentowanie roczne",
    "Loan: months before repayment": "Pożyczka: karencja w spłacie, miesiące", "Loan: repaid over (months)": "Pożyczka: okres spłaty w miesiącach", "Convertible: turns into shares in month": "Konwertowalna: zamiana na udziały w miesiącu", "Convertible: falls due in month": "Konwertowalna: termin spłaty w miesiącu", "Signed": "Podpisane",
    # lines of the scenarios

    "Months": "Miesiące", "Month": "Miesiąc", "Calendar month": "Miesiąc kalendarzowy",
    "Profit and loss": "Rachunek zysków i strat (wariant uproszczony)",
    "Revenue": "Przychody netto ze sprzedaży", "AI and hosting for use": "AI i hosting zależne od użycia", "Hosting": "Hosting", "Payment fees": "Prowizje za płatności",
    "Direct cost of services and one-off sales": "Koszty bezpośrednie usług i sprzedaży jednorazowej", "People: support and delivery": "Wynagrodzenia: obsługa i wdrożenia", "Gross profit": "Zysk brutto ze sprzedaży",
    "Grant income (as the costs are incurred)": "Przychody z dotacji (w miarę ponoszenia kosztów)", "People: product, without what is capitalised": "Wynagrodzenia: produkt, bez części aktywowanej",
    "People: sales and marketing": "Wynagrodzenia: sprzedaż i marketing", "People: management and office": "Wynagrodzenia: zarząd i biuro", "Marketing": "Marketing", "Technology for the team": "Technologia dla zespołu",
    "Accountant, lawyer, advisers": "Księgowość, prawnicy, doradcy", "Office": "Biuro", "Other, with one-off costs of hiring": "Inne, z jednorazowymi kosztami rekrutacji",
    "Result before depreciation, interest and tax (EBITDA)": "Wynik przed amortyzacją, odsetkami i podatkiem (EBITDA)", "Depreciation and amortisation": "Amortyzacja", "Interest": "Odsetki",
    "Costs of raising money": "Koszty pozyskania finansowania", "Result before tax": "Wynik brutto (przed opodatkowaniem)", "Corporate income tax": "Podatek dochodowy (CIT)", "Net result": "Wynik netto",
    "Cash flow": "Przepływy pieniężne (metoda bezpośrednia)",
    "From customers, with VAT": "Wpływy od klientów, z VAT", "From grants": "Wpływy z dotacji", "To suppliers, with VAT": "Płatności dla dostawców i za sprzęt, z VAT", "To employees and for payroll tax": "Wynagrodzenia, zaliczki na PIT i składki",
    "VAT paid (minus) or refunded": "VAT zapłacony (minus) lub zwrócony", "Cash from running the company": "Przepływy z działalności bieżącej, z zakupem sprzętu", "Equity": "Wpłaty na kapitał własny",
    "Loans and convertibles received": "Otrzymane pożyczki, także konwertowalne", "Loans repaid": "Spłata pożyczek", "Interest and costs of raising money": "Odsetki i koszty pozyskania finansowania",
    "Cash at the end of the month": "Środki pieniężne na koniec miesiąca", "Of which owed to the state": "W tym należne państwu (VAT, PIT, składki, CIT)", "Cash has run out (1 yes)": "Środki się skończyły (1: tak)",
    "Cash has been below the reserve (1 yes)": "Środki spadły poniżej rezerwy (1: tak)",
    "Balance sheet": "Bilans",
    "Cash": "Środki pieniężne", "Customers owe us": "Należności od klientów", "Grants owed to us": "Należności z tytułu dotacji", "VAT owed to us": "Należności z tytułu VAT", "Equipment and capitalised development": "Sprzęt i aktywowane prace rozwojowe",
    "Assets": "Aktywa razem", "We owe suppliers": "Zobowiązania wobec dostawców", "We owe payroll tax and contributions": "Zobowiązania z tytułu PIT i składek", "We owe VAT": "Zobowiązania z tytułu VAT", "We owe corporate tax": "Zobowiązania z tytułu CIT",
    "Paid in advance by customers (deferred revenue)": "Przychody przyszłych okresów (przedpłaty klientów)", "Grants received in advance": "Przychody przyszłych okresów (dotacje)", "Loans": "Zobowiązania z tytułu pożyczek", "Convertibles, with interest": "Pożyczki konwertowalne, z odsetkami",
    "Liabilities": "Zobowiązania i przychody przyszłych okresów", "Equity (opening, plus money for shares, plus results)": "Kapitał własny (stan pocz., wpłaty, wyniki)", "Check: assets - liabilities - equity (must be 0)": "Kontrola: aktywa minus pasywa (musi być 0)",
    "Numbers investors ask for": "Wskaźniki, o które pytają inwestorzy",
    "Paying customers": "Płacący klienci", "Monthly recurring revenue (MRR)": "Miesięczny przychód powtarzalny (MRR)", "Yearly recurring revenue (MRR x 12)": "Roczny przychód powtarzalny (ARR = MRR x 12)", "Recurring revenue per customer": "Przychód powtarzalny na klienta",
    "Gross margin": "Marża brutto ze sprzedaży", "Sales and marketing cost per new customer": "Koszt sprzedaży i marketingu na nowego klienta", "Months until a customer has paid that back": "Zwrot tego kosztu, w miesiącach",
    "Net burn (cash used without new funding)": "Zużycie gotówki netto (bez nowego finansowania)", "Net burn, average of three months": "Zużycie gotówki netto, średnia z trzech miesięcy", "Runway at that burn, without money owed to the state, months (0: not burning)": "Na ile miesięcy wystarczy środków bez kwot należnych państwu (0: brak zużycia)",
    "Working: customers and billing": "Obliczenia: klienci i fakturowanie",
    "New customers": "Nowi klienci", "Price a month": "Cena miesięczna", "Monthly customers who left": "Klienci, którzy odeszli z planów miesięcznych", "Customers on monthly plans": "Klienci w planach miesięcznych",
    "Yearly contracts started or renewed": "Umowy roczne zawarte lub odnowione", "Customers on yearly plans": "Klienci w planach rocznych", "Customers, average in the month": "Klienci, średnio w miesiącu",
    "Invoiced: monthly plans": "Zafakturowane: plany miesięczne", "Invoiced: yearly plans, the whole year at once": "Zafakturowane: plany roczne, cały rok z góry",
    "Earned from new yearly contracts, one twelfth a month": "Przychód z nowych umów rocznych, 1/12 miesięcznie", "Earned from yearly plans": "Przychód z planów rocznych", "Uses": "Liczba użyć",
    "Service or one-off sale": "Usługa lub sprzedaż jednorazowa", "Invoiced, net of VAT": "Zafakturowane, bez VAT", "VAT on sales": "VAT należny", "Invoiced, with VAT": "Zafakturowane, z VAT",
    "Working: people and purchases": "Obliczenia: zespół i zakupy",
    "Pay with employer's cost": "Wynagrodzenie z kosztami pracodawcy", "All pay with employer's cost": "Wynagrodzenia razem z kosztami pracodawcy", "Payroll tax and contributions due next month": "PIT i składki płatne w następnym miesiącu",
    "Product pay booked as an asset": "Aktywowane wynagrodzenia zespołu produktu", "Cost": "Koszt", "Purchases, net of VAT": "Zakupy, bez VAT", "VAT on purchases that we deduct": "VAT naliczony do odliczenia", "Purchases, with VAT": "Zakupy, z VAT",
    "Working: VAT and corporate tax": "Obliczenia: VAT i CIT",
    "Number of the calendar month": "Numer miesiąca kalendarzowego", "A VAT period ends (1 yes)": "Koniec okresu rozliczeniowego VAT (1: tak)", "VAT collected in this period so far": "VAT narastająco w okresie rozliczeniowym",
    "VAT to settle for the period (minus: refund)": "VAT do rozliczenia za okres (minus: zwrot)", "VAT owed (minus: owed to us)": "Saldo VAT (minus: do zwrotu)",
    "Tax is calculated (1 yes; month 36 closes the model)": "Obliczenie CIT (1: tak; miesiąc 36 zamyka model)", "Result of this tax year so far": "Wynik brutto roku podatkowego narastająco", "Old losses used": "Odliczone straty z lat ubiegłych",
    "Losses left to use": "Straty pozostałe do odliczenia", "Corporate tax owed": "CIT do zapłaty",
    "Working: assets, grants and funding": "Obliczenia: aktywa, dotacje i finansowanie",
    "Depreciation of new equipment": "Amortyzacja nowego sprzętu", "Equipment bought": "Zakup sprzętu", "Amortisation of capitalised development": "Amortyzacja prac rozwojowych", "Grant earned": "Dotacja przypadająca na miesiąc",
    "Months already reported and paid": "Miesiące rozliczone i wypłacone", "Grant received so far": "Dotacja otrzymana narastająco", "Grant received": "Dotacja otrzymana", "Grants earned and not yet received": "Dotacje należne, jeszcze nieotrzymane",
    "Funding received": "Otrzymane finansowanie", "Repaid or turned into shares": "Spłacone lub zamienione na udziały", "Still owed": "Pozostałe zadłużenie", "Costs of the deal": "Koszty transakcji",
    # years
    "Year 1": "Rok 1", "Year 2": "Rok 2", "Year 3": "Rok 3", ", at the end of the year": ", na koniec roku",
    "Gross margin of the year": "Marża brutto ze sprzedaży w roku", "Cash at the end of the year": "Środki pieniężne na koniec roku",
    # not a text: how digits are written ("1,234.5" becomes "1 234,5")
    "digits": str.maketrans({",": "\u00a0", ".": ","}),
}
MONTHS = {
    "pl": ("styczeń luty marzec kwiecień maj czerwiec lipiec sierpień wrzesień październik listopad grudzień".split(),
           "w styczniu,w lutym,w marcu,w kwietniu,w maju,w czerwcu,w lipcu,w sierpniu,we wrześniu,w październiku,w listopadzie,w grudniu".split(",")),
}
LANGUAGES = {"en": {}, "pl": PL}


class Language:
    def __init__(self, code="en"):
        self.code, self.table = code, LANGUAGES[code]

    def __call__(self, text, *values):
        """The text in this language, with the values in the places {0}, {1}. A missing text stays English."""
        found = self.table.get(text, text)
        return found.format(*values) if values else found

    def number(self, value, form=""):
        return format(value, form).translate(self.table.get("digits", {}))

    def month(self, day, inside=False):
        """'March 2028', or 'in March 2028' inside a sentence."""
        if self.code not in MONTHS:
            return f"{'in ' if inside else ''}{day:%B %Y}"
        return f"{MONTHS[self.code][inside][day.month - 1]} {day.year}"
