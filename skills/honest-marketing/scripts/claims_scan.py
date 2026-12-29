#!/usr/bin/env python3
"""Lists sentences and page elements that need proof before they stay on a website or in an ad.

    claims_scan.py ./site
    claims_scan.py index.html ads.txt --lang de
    claims_scan.py --url https://example.eu --url https://example.eu/pricing --format json
    claims_scan.py ./site --kind review --kind rating

It reads HTML, Markdown, plain text, CSV, JSON language files and component files (jsx, tsx, vue,
svelte, astro). With --url it downloads that page with one GET request; it follows no links and
submits nothing. It looks for: superlatives, absolutes, "the first / the only", certification
words, numbers without a source nearby, "trusted by", savings and revenue promises, AI claims,
environmental and health words, comparisons, scarcity, countdown scripts, "free", strike-through
prices, star ratings, rating data for search engines, quotes without a person who can be traced,
stand-in names, stock portraits, pop-ups about other people's purchases and filler text.

Every line of the output means "check this". The script does not know whether a claim is true and
does not judge whether it is lawful. No finding does not mean no problem: text in images, video,
PDFs or loaded later by scripts is not seen. Patterns exist for en, pl, de, fr and nl.

Exit code: 0 when the scan ran, with or without findings; 2 when nothing could be read.
Standard library only.
"""
import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

LANGS = ("en", "pl", "de", "fr", "nl", "et")
MARKUP = {".html", ".htm", ".xhtml", ".php", ".jsx", ".tsx", ".vue", ".svelte", ".astro", ".njk", ".liquid", ".twig"}
PLAIN = {".md", ".mdx", ".txt", ".csv"}
SKIP = {"node_modules", ".git", "dist-types", "vendor", "__pycache__", ".next", ".nuxt", "coverage"}
MAX_BYTES = 5_000_000
AGENT = "claims-scan/1.0 (one-page check by the site owner)"

QUESTIONS = {
    "superlative": "Can you prove it against every competitor, today? If not, say what the product does.",
    "absolute": "Is it true without exception? If not, state the measure, the condition or the limit.",
    "first-or-only": "Which market, which date, checked how? One counter-example makes it false.",
    "certification": "Which certificate or approval, issued by whom, valid until when, for what scope? Link it or remove it.",
    "number": "No source or date seen in this block. Where does the number come from, when, and how was it counted?",
    "trusted-by": "Are these real, current customers who agreed to be named, or a real count?",
    "promise": "How many customers got this result, over what period, and is it typical? Results that depend on the user are not a guarantee.",
    "ai-claim": "Does the product do this today with AI? Which test shows the accuracy? Who checks the output?",
    "environment": "Which measured fact stands behind it, and does it cover the whole product? Offsetting does not make a product neutral.",
    "health": "Does this describe a medical purpose or a health effect? Stop and check with regulated-product-check first.",
    "comparison": "Same need, objective, verifiable, representative, dated, and no belittling? A named competitor means a lawyer reads it.",
    "scarcity": "Is the limit real, and does it end when you say so?",
    "countdown": "What happens at zero? If the offer stays or the timer restarts, remove it.",
    "free": "Does the user pay anything, now or after a trial? Say when payment starts, how much, and how to stop.",
    "price-reduction": "What was the lowest price in the 30 days before the reduction, and is it shown where the rule applies?",
    "rating": "Where do the ratings come from, how many, are all of them counted, and does the page say how you check the authors?",
    "rating-data": "Ratings are sent to search engines. Are the same reviews visible on this page, real and explained?",
    "review": "Who said this? A quote needs a real, traceable person, their permission, and their own words.",
    "stand-in-name": "This looks like a placeholder or a typical invented name. Is this a real person or company?",
    "stock-portrait": "The picture comes from a placeholder or stock service. A stock face next to a quote makes the quote look invented.",
    "activity-popup": "Do these messages show real, recent events? Invented activity has to go.",
    "filler": "Filler text is still on the page.",
    "roadmap": "Does the page say plainly that this does not exist yet, without a date you cannot hold?",
}

# kind -> language -> pattern. Case is ignored.
WORDS = {
    "superlative": {
        "en": r"\bthe (?:very )?(?:best|fastest|cheapest|easiest|safest|smartest|leading|most (?:advanced|accurate|powerful|trusted|popular|secure|reliable))\b|\bworld[- ]class\b|\bbest[- ]in[- ]class\b|\b(?:market|industry)[- ]leading\b|\bmarket leader\b|\bunrivall?ed\b|\bunmatched\b|\b(?:no\.?|number|#) ?(?:1|one)\b",
        "pl": r"\bnajleps\w+|\bnajszybs\w+|\bnajtańs\w+|\bnajbezpieczniejs\w+|\bnajnowocześniejs\w+|\bnajskuteczniejs\w+|\bnajpopularniejs\w+|\blider(?:em)? rynku\b|\bwiodąc\w+|\bbezkonkurencyjn\w+|\bnumer(?:em)? (?:1|jeden)\b|\bnr 1\b",
        "de": r"\b(?:der|die|das|den|dem) (?:beste|schnellste|günstigste|einfachste|sicherste|führende|modernste|beliebteste)[nrs]?\b|\bmarktführer\w*|\bweltklasse\b|\bunschlagbar\w*|\b(?:nr\.?|nummer) ?(?:1|eins)\b",
        "fr": r"\b(?:le|la|les) (?:meilleure?s?|plus (?:rapide|simple|sûre?|fiable|puissante?|complète?|avancée?|précise?)s?)\b|\bleader (?:du|sur le) marché\b|\binégalée?s?\b|\bn[°o]\.? ?1\b|\bnuméro (?:1|un)\b",
        "nl": r"\b(?:de|het) (?:beste|snelste|goedkoopste|makkelijkste|veiligste|toonaangevende|meest (?:geavanceerde|betrouwbare|gebruikte))\b|\bmarktleider\b|\bongeëvenaard\w*|\b(?:nr\.?|nummer) ?(?:1|één|een)\b",
        "et": r"\b(?:kõige|maailma|turu) (?:parem|parim|kiirem|odavam|lihtsam|turvalisem|populaarsem)\w*|\bpari(?:m|ma|mad|mat)\b|\bturuliider\w*|\bjuhtiv\w*|\b(?:number|nr\.?) ?(?:1|üks)\b",
    },
    "absolute": {
        "en": r"\bguarantee[ds]?\b|\b100 ?% (?!renewable|cotton)\w+|\b(?:completely|totally|fully|absolutely) (?:secure|safe|anonymous|private|automated|error[- ]free)\b|\b(?:zero|no) (?:risk|errors|downtime|hallucinations)\b|\brisk[- ]free\b|\bunbreakable\b|\bunhackable\b|\bnever (?:fails|loses|goes down|miss(?:es)?)\b|\bbank[- ](?:level|grade)\b|\bmilitary[- ]grade\b",
        "pl": r"\bgwarant(?:ujemy|owan\w+|uje)\b|\bgwarancj\w+ (?:wynik\w*|sukces\w*|zysk\w*|oszczędności)|\b100 ?% \w+|\b(?:w pełni|całkowicie|absolutnie) (?:bezpieczn\w+|anonimow\w+|automatyczn\w+)|\bbez (?:żadnego )?ryzyka\b|\bnigdy nie (?:zawodzi|zgubi\w*)|\bbezbłędn\w+",
        "de": r"\bgarantier\w+|\b100 ?% ?\w+|\b(?:absolut|völlig|vollständig|komplett) (?:sicher|anonym|automatisch|fehlerfrei)\w*|\bohne (?:jedes )?risiko\b|\brisikofrei\w*|\bfehlerfrei\w*|\bhundertprozentig\w*",
        "fr": r"\bgaranti(?:e?s?|ssons)\b|\b100 ?% \w+|\b(?:totalement|entièrement|complètement|parfaitement) (?:sûre?s?|sécurisée?s?|anonymes?|automatiques?)\b|\bsans (?:aucun )?risque\b|\bzéro (?:risque|erreur)\b|\binfaillible\b",
        "nl": r"\bgegarandeerd\w*|\bgaranderen\b|\b100 ?% \w+|\b(?:volledig|helemaal|absoluut) (?:veilig|anoniem|automatisch|foutloos)\w*|\bzonder (?:enig )?risico\b|\brisicoloos\b|\bfoutloos\b",
        "et": r"\bgaranteeri\w*|\bgarantii\w* tulemus\w*|\b100 ?% \w+|\b(?:täiesti|täielikult|absoluutselt) (?:turvali\w+|anonüüm\w+|automaat\w+)|\bilma (?:igasuguse )?riskita\b|\briskivaba\w*|\bveatu\w*",
    },
    "first-or-only": {
        "en": r"\b(?:the|europe's|world's) (?:first|only) (?!steps?|name|time|thing|month|week|day|year|two|three|four|five|six|ten|few|line|page|person|people|contact|call|meeting|invoice|version|button|label|customers?|one )\w+|\bfirst[- ]ever\b|\bfirst of its kind\b",
        "pl": r"\b(?:pierwsz\w+|jedyn\w+) (?:w polsce|na rynku|w europie|na świecie|tak\w+|narzędzi\w+|aplikacj\w+|platform\w+|system\w*)",
        "de": r"\b(?:der|die|das) (?:einzige|erste)[nrs]? (?!schritt|monat|woche|tag|mal)\w+|\bweltweit erste\w*|\beinzigartig\w*",
        "fr": r"\b(?:le|la) (?:premi(?:er|ère)|seule?|unique) (?!fois|étape|mois|jour|semaine)\w+|\bunique au monde\b",
        "nl": r"\b(?:de|het) (?:enige|eerste) (?!stap|maand|week|dag|keer)\w+|\bals enige\b",
        "et": r"\b(?:esimene|ainus|ainuke) (?:eestis|euroopas|maailmas|turul|omataoli\w+|lahendus|rakendus|platvorm|tööriist)\w*|\bainulaad\w+",
    },
    "certification": {
        "en": r"\b(?:gdpr|rgpd|iso ?\d*|soc ?2|hipaa|ce|ai act)[- ]?(?:certified|certification|approved)\b|\bcertified\b|\bfully compliant\b|\b(?:gdpr|ai act)[- ](?:compliant|ready)\b|\b(?:recommended|approved|endorsed) by\b|\baward[- ]winning\b|\biso ?27001\b|\bsoc ?2\b",
        "pl": r"\bcertyfikowan\w+|\bcertyfikat\w*|\b(?:zgodn\w+ z|zgodność z) (?:rodo|gdpr|ai act)\b|\bpolecan\w+ przez\b|\bzatwierdzon\w+ przez\b|\bnagradzan\w+|\biso ?27001\b",
        "de": r"\bzertifiziert\w*|\bdsgvo[- ]?(?:konform|zertifiziert|geprüft)\w*|\bempfohlen von\b|\bgeprüft von\b|\bpreisgekrönt\w*|\biso ?27001\b",
        "fr": r"\bcertifiée?s?\b|\bconformes? (?:au|à la) (?:rgpd|réglementation|loi)\b|\brecommandée?s? par\b|\bapprouvée?s? par\b|\bprimée?s?\b|\biso ?27001\b",
        "nl": r"\bgecertificeerd\w*|\bavg[- ]?(?:proof|compliant|gecertificeerd)\b|\baanbevolen door\b|\bgoedgekeurd door\b|\bbekroond\w*|\biso ?27001\b",
        "et": r"\bsertifitseeri\w+|\bsertifikaa\w+|\b(?:gdpr|iküm)[- ]?(?:i )?(?:nõuetele )?vasta\w+|\b(?:soovitab|heaks kiitnud)\b|\bauhinna\w+|\biso ?27001\b",
    },
    "trusted-by": {
        "en": r"\b(?:trusted|loved|used|chosen) by\b|\bjoin (?:over |more than )?[\d.,]+\w*\b|\bas (?:seen|featured) (?:in|on)\b|\bour (?:happy )?customers include\b",
        "pl": r"\bzaufal\w+ nam\b|\bdołącz do (?:ponad )?[\d., ]+|\bkorzysta(?:ją)? (?:już )?(?:ponad )?[\d., ]+|\bpisali o nas\b|\bnasi klienci\b",
        "de": r"\bvertrau(?:en|t) (?:uns|auf)\b|\bbekannt aus\b|\büber [\d.,]+ (?:zufriedene )?(?:kunden|nutzer|unternehmen)|\bunsere kunden\b",
        "fr": r"\bils nous font confiance\b|\brejoignez (?:plus de |les )?[\d., ]+|\bils parlent de nous\b|\bvu (?:dans|sur|à la)\b",
        "nl": r"\bvertrouwd door\b|\bsluit je aan bij\b|\bbekend van\b|\bonze klanten\b|\bgebruikt door\b",
        "et": r"\bmeid usalda\w+|\bliitu (?:üle )?[\d., ]+|\bmeie klien(?:did|tide)\b|\bmeist (?:räägi|kirjuta)\w+",
    },
    "promise": {
        "en": r"\b(?:save|earn|make|increase|boost|double|triple|cut|reduce|grow)s?\b[^.!?]{0,50}(?:\d|half|double)|\bpays for itself\b|\bdouble your\b|\bmore (?:revenue|sales|profit)\b",
        "pl": r"\b(?:oszczędz\w+|zarob\w+|zwiększ\w*|podw[oó]\w+|obniż\w*|skróć|skraca\w*)\b[^.!?]{0,50}\d|\bpodwój\w*|\bzwraca się w\b",
        "de": r"\b(?:spar(?:en|e|t)|verdien\w+|steiger\w+|verdoppel\w+|senk\w+|reduzier\w+)\b[^.!?]{0,50}\d|\d[^.!?]{0,30}\b(?:sparen|steigern|senken)\b|\bverdoppel\w+",
        "fr": r"\b(?:économis\w+|gagn\w+|augment\w+|doubl\w+|rédui\w+)\b[^.!?]{0,50}\d|\bdoublez\b",
        "nl": r"\b(?:bespaar|bespaart|verdien|verhoog|verdubbel|verlaag)\b[^.!?]{0,50}\d|\bverdubbel\b",
        "et": r"\b(?:sääst\w+|teeni\w*|suurenda\w*|kahekordista\w*|vähenda\w*)\b[^.!?]{0,50}\d|\bkahekordista\w*|\btasub end ära\b",
    },
    "ai-claim": {
        "en": r"\b(?:ai|gpt|llm)[- ](?:powered|driven|native|based|agent|assistant)\w*|\bartificial intelligence\b|\bour ai\b|\b(?:replaces?|better than) (?:a |an |your )?(?:lawyer|accountant|doctor|human|employee|team)s?\b",
        "pl": r"\bsztuczn\w+ inteligencj\w+|\boparte?\w* (?:na|o) ai\b|\bnasze? ai\b|\bagent\w* ai\b|\bzastępuje (?:prawnika|księgow\w+|lekarza|pracownik\w+)",
        "de": r"\bki[- ](?:gestützt|basiert|agent|assistent|gesteuert)\w*|\bkünstliche\w* intelligenz\b|\bunsere ki\b|\bersetzt (?:den |die |ihren )?(?:anwalt|steuerberater|arzt|mitarbeiter)",
        "fr": r"\bintelligence artificielle\b|\b(?:propulsée?|basée?|assistée?)s? (?:par|sur) l['’]ia\b|\bnotre ia\b|\bagents? ia\b|\bremplace (?:votre |un )?(?:avocat|comptable|médecin|salarié)",
        "nl": r"\bai[- ](?:gedreven|gestuurd|agent|assistent)\w*|\bkunstmatige intelligentie\b|\bonze ai\b|\bvervangt (?:je |uw |een )?(?:advocaat|accountant|boekhouder|arts)",
        "et": r"\btehisintelle\w+|\btehisaru\w*|\bmeie (?:ai|ti)\b|\bai[- ](?:põhi|agent|assistent)\w*|\basendab (?:juristi|advokaati|raamatupidajat|arsti|töötajat)",
    },
    "environment": {
        "en": r"\b(?:eco[- ]?friendly|environmentally friendly|climate[- ]neutral|carbon[- ]neutral|net[- ]zero|sustainable|green (?:hosting|software|ai|energy)|planet[- ]friendly|co2[- ]neutral)\b",
        "pl": r"\bekologiczn\w+|\bneutraln\w+ (?:klimatycznie|dla klimatu)|\bprzyjazn\w+ (?:dla )?środowisk\w+|\bzrównoważon\w+|\bzeroemisyjn\w+",
        "de": r"\bumweltfreundlich\w*|\bklimaneutral\w*|\bco2[- ]neutral\w*|\bnachhaltig\w*|\bklimafreundlich\w*",
        "fr": r"\bécologiques?\b|\bneutres? en carbone\b|\bdurables?\b|\bresponsables? de l['’]environnement\b|\brespectueu\w+ de l['’]environnement\b",
        "nl": r"\bmilieuvriendelijk\w*|\bklimaatneutra\w+|\bco2[- ]neutra\w+|\bduurzam?\w*",
        "et": r"\bkeskkonnasõbralik\w*|\bkliimaneutraal\w*|\bsüsinikuneutraal\w*|\bjätkusuutlik\w*|\bökoloogili\w+|\bkestlik\w*",
    },
    "health": {
        "en": r"\b(?:cures?|heals?|treats?|diagnos\w+|clinically proven|relieves?|reduces? (?:anxiety|stress|pain|symptoms))\b",
        "pl": r"\blecz(?:y|enie|niczy\w*)\b|\bdiagnoz\w+|\bklinicznie (?:przebadan\w+|potwierdzon\w+)|\bredukuje (?:stres|ból|lęk)",
        "de": r"\bheilt\b|\bdiagnos\w+|\bklinisch (?:getestet|bewiesen)|\blindert\b|\breduziert (?:stress|schmerz\w*|angst)",
        "fr": r"\bguéri\w+|\bsoigne\w*|\bdiagnosti\w+|\bcliniquement (?:prouvé|testé)\w*|\bréduit (?:le stress|la douleur|l['’]anxiété)",
        "nl": r"\bgeneest\b|\bdiagnos\w+|\bklinisch bewezen\b|\bverlicht\b|\bvermindert (?:stress|pijn|angst)",
        "et": r"\bravib\b|\bdiagnoos\w+|\bkliiniliselt (?:tõestatud|testitud)|\bleevendab\b|\bvähendab (?:stressi|valu|ärevust)",
    },
    "comparison": {
        "en": r"\b(?:better|faster|cheaper|safer|easier|simpler) than\b|\bunlike (?!you)\w+|\balternative to\b|\bcompared (?:to|with)\b|\b\d+(?:[.,]\d+)?x (?:faster|cheaper|better|more)\b| vs\.? ",
        "pl": r"\b(?:lepsz\w+|szybs\w+|tańsz\w+|bezpieczniejsz\w+|prostsz\w+) (?:niż|od)\b|\bw przeciwieństwie do\b|\balternatyw\w+ dla\b|\bw porównaniu (?:z|do)\b",
        "de": r"\b(?:besser|schneller|günstiger|sicherer|einfacher) als\b|\bim gegensatz zu\b|\balternative zu\b|\bim vergleich (?:zu|mit)\b",
        "fr": r"\b(?:meilleure?|plus (?:rapide|simple|sûre?)|moins chère?)s? que\b|\bcontrairement à\b|\balternative à\b|\bpar rapport à\b",
        "nl": r"\b(?:beter|sneller|goedkoper|veiliger|makkelijker) dan\b|\bin tegenstelling tot\b|\balternatief voor\b|\bvergeleken met\b",
        "et": r"\b(?:parem|kiirem|odavam|turvalisem|lihtsam) kui\b|\berinevalt\b|\balternatiiv\w*|\bvõrreldes\b",
    },
    "scarcity": {
        "en": r"\bonly \d+ (?:\w+ ){0,3}(?:left|remaining|available|spots?|places?|seats?)\b|\blast chance\b|\b(?:today|this week) only\b|\blimited[- ]time\b|\boffer (?:ends|expires)\b|\bhurry\b|\bselling fast\b|\bbefore it'?s (?:too late|gone)\b",
        "pl": r"\bzostało? (?:tylko |już tylko )?\d+|\btylko \d+ (?:miejsc|sztuk|osób)|\btylko (?:dziś|dzisiaj|do północy)\b|\bostatnia szansa\b|\boferta (?:ograniczona|wygasa|kończy)|\bpośpiesz się\b",
        "de": r"\bnur (?:noch )?\d+ (?:\w+ )?(?:plätze|stück|verfügbar|übrig)|\bnur heute\b|\bletzte chance\b|\bangebot endet\b|\bbegrenzte zeit\b|\bjetzt zugreifen\b",
        "fr": r"\bplus que \d+|\bil (?:ne )?reste (?:que )?\d+|\bdernière chance\b|\baujourd['’]hui seulement\b|\boffre limitée\b|\bdépêchez-vous\b",
        "nl": r"\b(?:nog maar|slechts|nog) \d+ (?:\w+ )?(?:plekken|plaatsen|stuks|beschikbaar|over)|\balleen vandaag\b|\blaatste kans\b|\btijdelijk aanbod\b|\bop=op\b",
        "et": r"\b(?:ainult|vaid) \d+ (?:\w+ )?(?:kohta|tk|tükki)|\b(?:ainult|vaid) täna\b|\bviimane võimalus\b|\bpakkumi\w+ (?:kehtib|lõpeb)|\bkiirusta\w*",
    },
    "free": {
        "en": r"(?<!feel )(?<!risk-)(?<!risk )(?<!error-)\bfree\b(?! (?:text|field|to (?:ask|contact|write)|of (?:errors|bugs)|up|time))|\bno credit card\b",
        "pl": r"\bdarmow\w+|\bza darmo\b|\bbezpłatn\w+|\bgratis\b|\bbez karty\b",
        "de": r"\bkostenlos\w*|\bkostenfrei\w*|\bgratis\b|\bumsonst\b|\bunverbindlich\b",
        "fr": r"\bgratuit(?:e|s|es|ement)?\b|\bsans carte (?:bancaire|de crédit)\b",
        "nl": r"\bgratis\b|\bkosteloos\b|\bgeen creditcard\b",
        "et": r"\btasuta\b|\bilma krediitkaardita\b",
    },
    "price-reduction": {
        "en": r"\b\d{1,2} ?% (?:off|discount)\b|\bdiscount(?:ed)?\b|\bwas (?:€|£|\$)|\bblack friday\b|\bsave (?:(?:€|£|\$)\d|\d+ ?%)",
        "pl": r"\bobniżk\w+|\brabat\w*|\bpromocj\w+|\bprzecen\w+|\bblack friday\b|-\d{1,2} ?%",
        "de": r"\brabatt\w*|\breduziert(?:er|e|en)? preis\w*|\bstatt (?:€ ?)?\d|\bblack friday\b|-\d{1,2} ?%",
        "fr": r"\bremise\w*|\bréduction\w*|\bau lieu de \d|\bpromo(?:tion)?s?\b|-\d{1,2} ?%|\bblack friday\b",
        "nl": r"\bkorting\w*|\bafgeprijsd\w*|\bvan (?:€ ?)?\d[\d.,]* (?:€ )?voor\b|\bblack friday\b|-\d{1,2} ?%",
        "et": r"\ballahindlus\w*|\bsoodus\w+|\bsooduspakkumi\w+|\bblack friday\b|\bmust reede\b|-\d{1,2} ?%",
    },
    "roadmap": {
        "en": r"\bcoming soon\b|\blaunching (?:in|soon)\b|\bsoon you(?:'ll| will)\b|\bon our roadmap\b",
        "pl": r"\bwkrótce\b|\bjuż niebawem\b|\bw przygotowaniu\b",
        "de": r"\bdemnächst\b|\bin kürze\b|\bbald verfügbar\b",
        "fr": r"\bbientôt\b|\bprochainement\b",
        "nl": r"\bbinnenkort\b|\bkomt eraan\b",
        "et": r"\bpeagi\b|\bvarsti\b|\btulekul\b",
    },
}
UNIT = {
    "en": r"customers|users|companies|teams|businesses|clients|startups|downloads|countries|reviews|hours|minutes|members|people",
    "pl": r"klient\w*|użytkownik\w*|firm\w*|zespoł\w*|pobra\w*|kraj\w*|opini\w*|godzin\w*|minut\w*|osób",
    "de": r"kund\w+|nutzer\w*|unternehmen|teams|downloads|länder\w*|bewertungen|stunden|minuten|menschen",
    "fr": r"clients?|utilisateurs?|entreprises?|équipes?|téléchargements?|pays|avis|heures?|minutes?|personnes",
    "nl": r"klanten|gebruikers|bedrijven|teams|downloads|landen|beoordelingen|uur|uren|minuten|mensen",
    "et": r"klien\w+|kasuta\w+|ettevõt\w+|meeskon\w+|allalaadimis\w+|rii[gk]\w*|arvustus\w*|tun(?:d|di)|minuti\w*|inime\w+",
}
SOURCE = re.compile(
    r"\bsource\b|\baccording to\b|\bas of\b|\bmeasured\b|\bsurvey\b|\bbased on\b|\bźródło\b|\bwedług\b|\bstan na\b|\bna podstawie\b"
    r"|\bquelle\b|\blaut\b|\bstand:?\b|\bgemessen\b|\bselon\b|\bmesuré\w*|\bbron\b|\bvolgens\b|\bgemeten\b|\bper \d{1,2} \w+ 20\d\d|\ballikas\b|\bandmetel\b|\bseisuga\b|\bmõõdetud\b"
    r"|\b(?:19|20)\d\d\b", re.I)
RATING = re.compile(r"[★⭐]{2,}|\b[3-5][.,]\d ?(?:/|out of|von|na|sur|van(?: de)?) ?5\b|\b(?:5|five)[- ]stars?\b|\bfünf sterne\b|\b5 gwiazdek\b|\b5 étoiles\b", re.I)
RATING_SOURCE = re.compile(r"trustpilot|capterra|\bg2\b|google (?:reviews|maps)|opineo|trusted shops|avis[- ]vérifiés|kiyoh|app store|google play"
                           r"|how we (?:check|verify|collect) reviews|jak (?:weryfikujemy|sprawdzamy) opinie|wie wir bewertungen prüfen|bewertungen (?:werden|sind) (?:nicht )?geprüft"
                           r"|comment nous (?:vérifions|contrôlons) les avis|hoe wij (?:reviews|beoordelingen) controleren", re.I)
STAND_IN = re.compile(r"\bjohn doe\b|\bjane doe\b|\bjohn smith\b|\bjane smith\b|\bsarah johnson\b|\bemily johnson\b|\bmichael chen\b|\bsarah chen\b|\bjan(?:a)? kowalsk(?:i|a)\b|\banna (?:nowak|kowalska)\b"
                      r"|\bmax mustermann\b|\berika mustermann\b|\bmaria musterfrau\b|\bmusterfirma\b|\bjean dupont\b|\bmarie dupont\b|\bmarie dubois\b|\bjan (?:jansen|de vries|modaal)\b"
                      r"|\bacme(?: (?:inc|corp|co|gmbh))?\b|\byour company\b|\bcompany name\b", re.I)
PORTRAIT = re.compile(r"pravatar\.cc|randomuser\.me|thispersondoesnotexist|generated\.photos|uifaces|xsgames\.co/randomusers|placehold(?:er)?\.(?:co|com|it)|dicebear", re.I)
STOCK = re.compile(r"unsplash\.com|pexels\.com|shutterstock|istockphoto|gettyimages|freepik", re.I)
FILLER = re.compile(r"(?i:\blorem ipsum\b|\bdolor sit amet\b)|\[\[[^\]]+\]\]|\bTODO\b|\bTBD\b")
COUNTDOWN = re.compile(r"count[-_ ]?down|data-(?:deadline|end-?time|expires)|flipclock|flipdown|time-?left|(?:days|hours|minutes|seconds)-?remaining", re.I)
RESETS = re.compile(r"(?:date\.now\(\)|new date\(\)(?:\.gettime\(\))?)\s*\+\s*[\d(]", re.I)
POPUP = re.compile(r"(?:just|recently) (?:bought|purchased|signed up|subscribed|booked)|people are (?:viewing|looking at)|właśnie (?:kupił|zapisał)\w*|hat gerade (?:gekauft|gebucht)|vient d['’]acheter|heeft zojuist (?:gekocht|besteld)"
                   r"|useproof\.com|\bfomo\.com|provesrc\.com|nudgify\.com|fakeactivity|randomname", re.I)
STRUCK_CLASS = re.compile(r"line-through|strike|old-?price|price-?old|was-?price|regular-?price|compare-?at", re.I)
MONEY = re.compile(r"(?:€|£|\$|zł|PLN|EUR|USD|GBP|CHF)\s?\d|\d[\d.,\s]*(?:€|£|\$|zł|PLN|EUR|USD|GBP|CHF|kr)", re.I)
ITEM_CLASS = re.compile(r"(?:^|[\s_-])(?:testimonial|review|customer-?quote|quote|opinia|kundenstimme|temoignage)(?:$|[\s_-](?!s\b))", re.I)
GROUP_CLASS = re.compile(r"testimonials|reviews|quotes|-(?:grid|list|section|wrapper|container|slider|carousel)", re.I)
UP, LOW = "A-ZÀ-ÖØ-ÞĄĆĘŁŃÓŚŹŻŠŽÕÄÖÜ", "a-zà-öø-ÿąćęłńóśźżšžõäöüß"
FULL_NAME = re.compile(rf"\b[{UP}][{LOW}'’.-]+(?: (?:van|von|de|der|den|du|la|le|di|da))* (?:van |von |de |der |den |du |la |le )*[{UP}][{LOW}'’-]{{2,}}")
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
BLOCK = {"p", "div", "li", "ul", "ol", "section", "article", "header", "footer", "main", "aside", "nav", "h1", "h2", "h3", "h4", "h5",
         "h6", "td", "th", "tr", "table", "blockquote", "figure", "figcaption", "form", "button", "dt", "dd", "title", "option", "label", "cite", "br"}


class Page(HTMLParser):
    """Splits a page into text blocks, quotes, struck text, scripts and images, each with its line."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.blocks, self.items, self.struck, self.scripts, self.images, self.attributes = [], [], [], [], [], []
        self.lang, self.stack = "", []
        self.text, self.start, self.linked = [], 1, False
        self.item = None

    def flush(self):
        text = " ".join("".join(self.text).split())
        if text:
            block = {"text": text, "line": self.start, "link": self.linked}
            self.blocks.append(block)
            if self.item:
                self.item["parts"].append(text)
            elif self.items and "after" not in self.items[-1]:
                self.items[-1]["after"] = text if len(text) <= 90 else ""
        self.text, self.linked = [], False

    def handle_starttag(self, tag, attrs):
        values = {k: v or "" for k, v in attrs}
        line, name = self.getpos()[0], values.get("class") or values.get("classname") or ""
        if tag == "html":
            self.lang = values.get("lang", "")[:2].lower()
        if tag in BLOCK:
            self.flush()
        joined = " ".join(f"{k}={v}" for k, v in attrs if k not in ("href", "src", "d", "style"))
        self.attributes.append((line, joined))
        if tag == "img":
            self.images.append((line, values.get("src", "") + " " + values.get("srcset", ""), bool(self.item)))
        for field in ("alt", "aria-label", "content"):
            if values.get(field) and (field != "content" or values.get("name") == "description" or values.get("property") == "og:description"):
                self.blocks.append({"text": " ".join(values[field].split()), "line": line, "link": False})
        if tag == "script":
            self.scripts.append([line, values.get("type", ""), values.get("src", "")])
        if tag in VOID:
            return
        quote = tag == "blockquote" or bool(ITEM_CLASS.search(name) and not GROUP_CLASS.search(name))
        opens = None
        if self.item is None and (quote or tag == "figure"):
            self.item = opens = {"line": line, "parts": [], "sure": quote}
        elif self.item is not None and quote:
            self.item["sure"] = True
        self.stack.append({"tag": tag, "item": opens, "line": line, "from": len("".join(self.text)),
                           "struck": tag in ("s", "del", "strike") or bool(STRUCK_CLASS.search(name)) or "line-through" in values.get("style", "")})
        if tag == "a" and values.get("href", "").startswith(("http", "/", "#")):
            self.linked = True

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if not any(entry["tag"] == tag for entry in self.stack):
            return
        while self.stack:
            entry = self.stack.pop()
            if entry["struck"]:
                text = " ".join("".join(self.text)[entry["from"]:].split())
                if text:
                    self.struck.append((entry["line"], text))
            if entry["tag"] in BLOCK or entry["item"]:
                self.flush()
            if entry["item"]:
                item, self.item = self.item, None
                if item and item["sure"] and item["parts"]:
                    self.items.append(item)
            if entry["tag"] == tag:
                break

    def handle_data(self, data):
        if self.stack and self.stack[-1]["tag"] in ("script", "style", "noscript", "template"):
            if self.stack[-1]["tag"] == "script":
                self.scripts[-1].append(data)
            return
        if data.strip() and not "".join(self.text).strip():
            self.start = self.getpos()[0] + data[:len(data) - len(data.lstrip())].count("\n")
        self.text.append(data)

    def close(self):
        super().close()
        self.flush()
        if self.item and self.item["sure"] and self.item["parts"]:
            self.items.append(self.item)


def plain_page(text, suffix):
    """Markdown, text, CSV and JSON as blocks. '>' lines in Markdown are quotes."""
    page = Page()
    if suffix == ".json":
        for number, line in enumerate(text.splitlines(), 1):
            match = re.search(r':\s*"((?:[^"\\]|\\.)*)"', line)
            if match:
                page.blocks.append({"text": match.group(1).replace('\\"', '"').replace("\\n", " "), "line": number, "link": "http" in line})
        return page
    quote = None
    for number, line in enumerate(text.splitlines(), 1):
        clean = line.strip()
        if suffix in (".md", ".mdx") and clean.startswith(">"):
            clean = clean.lstrip("> ").strip()
            if quote is None:
                quote = {"line": number, "parts": []}
                page.items.append(quote)
            if clean:
                quote["parts"].append(clean)
        elif quote is not None:
            if clean:
                quote["after"] = clean if len(clean) <= 90 else ""
                quote = None
        for struck in re.findall(r"~~(.+?)~~", clean):
            page.struck.append((number, struck))
        if clean:
            page.blocks.append({"text": re.sub(r"\]\([^)]*\)|[*_#`~\[]", "", clean).strip(), "line": number, "link": "](" in clean or "http" in clean})
    page.items = [item for item in page.items if item["parts"]]
    return page


def sentences(text):
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+(?=[^a-z])", text) if part.strip()]


def rating_nodes(data):
    """Every AggregateRating or Review object in structured data."""
    if isinstance(data, list):
        for entry in data:
            yield from rating_nodes(entry)
    elif isinstance(data, dict):
        kind = data.get("@type")
        kinds = kind if isinstance(kind, list) else [kind]
        if "AggregateRating" in kinds:
            yield "AggregateRating: value %s, count %s" % (data.get("ratingValue", "?"), data.get("reviewCount", data.get("ratingCount", "not given")))
        if "Review" in kinds:
            yield "Review in structured data"
        for value in data.values():
            yield from rating_nodes(value)


def scan(name, text, suffix, forced):
    if suffix in PLAIN or suffix == ".json":
        page = plain_page(text, suffix)
    else:
        page = Page()
        page.feed(text)
        page.close()
    langs = [forced] if forced else [page.lang] if page.lang in LANGS else list(LANGS)
    if "en" not in langs:
        langs.append("en")
    found, seen = [], set()

    def add(kind, line, excerpt, note=""):
        excerpt = " ".join(excerpt.split())
        excerpt = excerpt if len(excerpt) <= 220 else excerpt[:217] + "..."
        if (kind, excerpt) in seen:
            return
        seen.add((kind, excerpt))
        found.append({"where": name, "line": line, "kind": kind, "text": excerpt, "check": (note + " " if note else "") + QUESTIONS[kind]})

    everything = " ".join(block["text"] for block in page.blocks)
    explained = bool(RATING_SOURCE.search(everything))
    units = "|".join(UNIT[lang] for lang in langs)
    number = re.compile(rf"\d[\d.,\s]*(?:%|\+|k\b|x\b|×|mln\b|million\w*|millionen)|\d[\d.,\s]*\+?\s?(?:\w+ )?(?:{units})\b", re.I)
    for block in page.blocks:
        sourced = block["link"] or bool(SOURCE.search(block["text"]))
        for sentence in sentences(block["text"]):
            for kind, patterns in WORDS.items():
                if any(re.search(patterns[lang], sentence, re.I) for lang in langs):
                    add(kind, block["line"], sentence)
            if number.search(sentence) and not sourced:
                add("number", block["line"], sentence)
            if RATING.search(sentence):
                add("rating", block["line"], sentence, "" if explained else "No review source or checking method seen on this page.")
            if STAND_IN.search(sentence):
                add("stand-in-name", block["line"], sentence)
            if FILLER.search(sentence):
                add("filler", block["line"], sentence)
            if POPUP.search(sentence):
                add("activity-popup", block["line"], sentence)
    for item in page.items:
        lines = [part for part in item["parts"] + [item.get("after") or ""] if part]
        short = [line for line in lines[1:] if len(line) <= 90] or re.findall(r"(?:[-–—~]|\")\s*([^-–—\"]{3,80})$", lines[0])
        if not any(FULL_NAME.search(line) for line in short):
            add("review", item["line"], " / ".join(lines), "No full name seen next to this quote.")
        elif not explained:
            add("review", item["line"], " / ".join(lines), "Name found; the page does not say where reviews come from or how they are checked.")
    for line, struck in page.struck:
        if MONEY.search(struck):
            add("price-reduction", line, "Crossed-out price: " + struck)
    for line, src, in_quote in page.images:
        if PORTRAIT.search(src) or (in_quote and STOCK.search(src)):
            add("stock-portrait", line, src)
    for entry in page.scripts:
        line, kind, src, code = entry[0], entry[1], entry[2], "".join(entry[3:])
        if "ld+json" in kind:
            try:
                for note in rating_nodes(json.loads(code)):
                    add("rating-data", line, note, "" if explained else "No review source or checking method seen on this page.")
            except ValueError:
                if "AggregateRating" in code:
                    add("rating-data", line, "AggregateRating in structured data that could not be parsed")
        elif COUNTDOWN.search(src + " " + code):
            match = COUNTDOWN.search(src + " " + code)
            reset = RESETS.search(code)
            add("countdown", line, "Script mentions '%s'" % match.group(0),
                "The end time is calculated from the moment of the visit, so it restarts for each visitor." if reset else "")
        if POPUP.search(src + " " + code):
            add("activity-popup", line, "Script mentions '%s'" % POPUP.search(src + " " + code).group(0))
    for line, joined in page.attributes:
        if COUNTDOWN.search(joined):
            add("countdown", line, "Element with '%s'" % COUNTDOWN.search(joined).group(0))
    return sorted(found, key=lambda entry: (entry["line"], entry["kind"]))


def collect(paths):
    for raw in paths:
        path = Path(raw)
        if path.is_file():
            yield path
        elif path.is_dir():
            for child in sorted(path.rglob("*")):
                if child.is_file() and not SKIP & set(child.relative_to(path).parts) and (
                        child.suffix.lower() in MARKUP | PLAIN
                        or (child.suffix.lower() == ".json" and re.search(r"locale|i18n|lang|messages|translations", str(child), re.I))):
                    yield child
        else:
            print(f"not found: {raw}", file=sys.stderr)


def fetch(url):
    if urlparse(url).scheme not in ("http", "https"):
        raise ValueError("only http and https addresses")
    request = urllib.request.Request(url, headers={"User-Agent": AGENT, "Accept": "text/html"}, method="GET")
    with urllib.request.urlopen(request, timeout=20) as answer:
        body = answer.read(MAX_BYTES)
        return body.decode(answer.headers.get_content_charset() or "utf-8", "replace")


def markdown(report):
    out = ["# Claims to check", "", "Scanned: %d file(s) or page(s). To check: %d." % (len(report["scanned"]), len(report["findings"])), "",
           "Each line means \"check this\". It is not a verdict on whether the claim is true or lawful.", ""]
    for name in report["scanned"]:
        rows = [entry for entry in report["findings"] if entry["where"] == name]
        if not rows:
            continue
        out += [f"## {name}", "", "| Line | Kind | Text | Check this |", "|---|---|---|---|"]
        out += ["| %d | %s | %s | %s |" % (r["line"], r["kind"], r["text"].replace("|", "\\|"), r["check"]) for r in rows]
        out.append("")
    if not report["scanned"]:
        out += ["Nothing was read, so nothing was checked.", ""]
    elif not report["findings"]:
        out += ["Nothing matched the patterns. Read the page yourself as well: the script cannot see images, video, PDFs or text loaded later.", ""]
    if report["not_read"]:
        out += ["Not read: " + "; ".join(report["not_read"]), ""]
    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("paths", nargs="*", help="files or folders to read")
    parser.add_argument("--url", action="append", default=[], help="your own public page; one GET request each")
    parser.add_argument("--lang", choices=LANGS, help="language of the text; default: the page's lang attribute, otherwise all")
    parser.add_argument("--kind", action="append", choices=sorted(QUESTIONS), help="show only this kind (repeatable)")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    args = parser.parse_args()
    if not args.paths and not args.url:
        parser.error("give a file, a folder or --url")
    report = {"scanned": [], "not_read": [], "findings": []}
    for path in collect(args.paths):
        try:
            if path.stat().st_size > MAX_BYTES:
                raise OSError("larger than 5 MB")
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError as error:
            report["not_read"].append(f"{path} ({error})")
            continue
        report["scanned"].append(str(path))
        report["findings"] += scan(str(path), text, path.suffix.lower(), args.lang)
    for url in args.url:
        try:
            text = fetch(url)
        except (urllib.error.URLError, OSError, ValueError) as error:
            report["not_read"].append(f"{url} ({error})")
            continue
        report["scanned"].append(url)
        report["findings"] += scan(url, text, ".html", args.lang)
    if args.kind:
        report["findings"] = [entry for entry in report["findings"] if entry["kind"] in args.kind]
    print(json.dumps(report, ensure_ascii=False, indent=2) if args.format == "json" else markdown(report))
    if not report["scanned"]:
        sys.exit(2)


if __name__ == "__main__":
    main()
