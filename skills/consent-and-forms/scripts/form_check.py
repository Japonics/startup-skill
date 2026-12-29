#!/usr/bin/env python3
"""Reads forms and reports consent and data-protection problems that can be seen in the markup.

Input: HTML, JSX, TSX, Vue, Svelte or Astro files, a folder with them, or the address of your own page.
With an address the script sends one GET request, follows redirects and reads the answer. It never
submits a form, never runs JavaScript and sends nothing it found anywhere.

What it reports (rule names in brackets):
  high    boxes ticked in advance [preticked], several purposes in one box [bundled], a marketing box that
          is required [required-marketing], pay history in a job application [field], unnamed partners [unnamed-partners], marketing consent hidden in
          a sentence [implied-marketing], forms sent over http [insecure]
  medium  "I accept the privacy policy" [accept-policy], consent without a purpose [vague-consent], no link to
          the privacy policy next to the form [no-privacy-link], personal data in the address [data-in-url],
          fields without a label [no-label], sensitive or unneeded required fields [field],
          order buttons that do not say "pay" [order-button]
  review  things a person has to judge: optional fields without a clear need, other companies that receive
          the form [third-party], embedded forms that cannot be read [embedded], missing word on how to
          stop [no-withdrawal], text the script cannot see [no-text]

It knows English, Polish, German, French, Dutch and Estonian. A clean result means "nothing found in the
markup". It is not proof that the form is lawful.

Examples:
  python3 scripts/form_check.py site/contact.html
  python3 scripts/form_check.py src/ --site example.eu --strings src/locales/en.json
  python3 scripts/form_check.py https://example.eu/demo --json
  python3 scripts/form_check.py src/ --fail-on high        exit code 1 if a high finding exists
"""
import argparse
import json
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

AGENT = "form-check/1.0 (read-only check by the site owner)"
MAX_BYTES = 4_000_000
SUFFIXES = {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".astro"}
CODE = {".jsx", ".tsx"}
SKIP_DIRS = {"node_modules", ".git", ".next", ".nuxt", ".svelte-kit", "dist", "build", "out", "coverage", "vendor", "__pycache__"}
SKIP_FILES = re.compile(r"\.(test|spec|stories)\.")
LEVELS = ["high", "medium", "review"]
VOID = {"input", "br", "hr", "img", "meta", "link", "area", "base", "col", "embed", "source", "track", "wbr"}


def rx(*parts):
    return re.compile("|".join(parts), re.I)


# --- words, in en pl de fr nl et ---------------------------------------------------------------------------

POLICY = rx(r"privacy (?:policy|notice|statement|terms)", r"data protection (?:policy|notice|declaration)",
            r"polity\w+ prywatno\w+", r"datenschutz(?:erkl\w+|bestimm\w+|hinweis\w*|richtlin\w+|information\w*)",
            r"(?:politique|charte|d[ée]claration) de (?:confidentialit\w+|protection des donn\w+)",
            r"privacy ?(?:beleid|verklaring|statement|policy)", r"privaatsus\w*", r"andmekaitsetingimus\w*",
            r"rodo\b.{0,20}klauzul\w+|klauzul\w+ (?:informacyjn\w+|rodo)")
PRIVACY_HREF = rx(r"privacy", r"prywatn", r"datenschutz", r"confidentialit", r"donnees-personnelles", r"privaatsus",
                  r"andmekaitse", r"\brodo\b", r"gdpr", r"data-protection")
TERMS = rx(r"\bterms\b(?! of (?:the )?(?:licen|art))", r"\bT&Cs?\b", r"regulamin\w*", r"warunk\w+ (?:korzystania|umowy|sprzeda\w+|us\w+)",
           r"\bAGB\b", r"gesch[äa]ftsbedingungen", r"nutzungsbedingungen", r"conditions g[ée]n[ée]rales", r"conditions d.utilisation",
           r"\bCG[UV]\b", r"voorwaarden", r"kasutustingimus\w*", r"m[üu][üu]gitingimus\w*", r"[üu]ldtingimus\w*")
MARKETING = rx(r"newsletter\w*", r"\bmarketing\w*", r"product (?:news|updates)", r"\b(?:special |exclusive )?offers\b", r"promotion\w*",
               r"commercial (?:information|communication\w*|messages?)", r"informacj\w+ handlow\w+", r"\bofert\w*", r"nowo[śs]ci\w*", r"promocj\w+",
               r"\bwerb(?:ung|e\w*)", r"\bangebote?n?\b", r"neuigkeiten", r"\boffres\b", r"prospection", r"\bactualit[ée]s\b", r"nieuwsbrief\w*",
               r"aanbiedingen", r"\breclame\b", r"uudiskir\w+", r"pakkumis\w+", r"\breklaam\w*", r"otseturustus\w*")
PARTNERS = rx(r"(?:our|selected|trusted|carefully chosen|marketing|business)(?: \w+){0,2} partners\b", r"third part(?:y|ies)",
              r"(?:nasz\w+|zaufan\w+|wybran\w+|swoich|jej|jego)(?: \w+)? partner\w+", r"podmiot\w+ trzeci\w+",
              r"(?:unsere\w*|ausgew[äa]hlte\w*|deren)(?: \w+)? partner\w*", r"\bdritte[nr]?\b", r"(?:nos|leurs|ses)(?: \w+)? partenaires", r"\bdes tiers\b",
              r"(?:onze|geselecteerde|haar)(?: \w+)? partners", r"\bderden\b", r"(?:meie|valitud)(?: \w+)? partner\w+", r"kolmanda\w* (?:osapool|isik)\w*")
CALLS = rx(r"\bby (?:tele)?phone\b", r"\bcall me\b", r"\bphone calls?\b", r"telefoniczn\w+", r"przez telefon", r"dzwoni\w+", r"\banrufen\b", r"telefonisch\w*",
           r"par t[ée]l[ée]phone", r"m.appeler", r"\bbellen\b", r"helista\w*", r"telefoni teel")
EMAILS = rx(r"\be-?mail\w*", r"\bcourriels?\b", r"e-posti\b", r"mailow\w+", r"drog[ąa] elektroniczn\w+")
TRAINING = rx(r"(?:train|improve|fine-?tune)\w*[^.]{0,40}\bmodels?\b", r"(?:uczeni|trenowani|ulepsz)\w+[^.]{0,40}model\w*", r"modell\w*[^.]{0,30}train\w*",
              r"entra[iî]n\w+[^.]{0,40}mod[èe]le\w*", r"model\w*[^.]{0,30}(?:trainen|treenimi\w+)")
DATA = rx(r"process\w*(?: of)? (?:my|your)(?: \w+)? data", r"przetwarzani\w+ (?:moich|twoich|podanych|swoich|danych)[^.]{0,20}dan\w*", r"przetwarzani\w+ danych osobow\w+",
          r"verarbeitung (?:meiner|ihrer|deiner)(?: \w+)? daten", r"traitement de (?:mes|vos) donn\w+", r"verwerk\w+ van (?:mijn|uw|je)(?: \w+)?gegevens",
          r"isikuandmete t[öo][öo]tlemis\w*", r"(?:storage|collection) (?:and \w+ )?of my(?: \w+)? data")
ACCEPT = rx(r"\baccept\w*", r"\bagree\w*", r"\bconsent\w*", r"akceptuj\w*", r"zgadzam", r"zgadzasz", r"wyra[żz]a\w* zgod\w*", r"akzeptier\w*",
            r"\bstimme\w*\b", r"\bzustimm\w*", r"einverstanden", r"willige\w*", r"\bconsens\w*", r"\bconsent(?:ez|e)\b", r"akkoord", r"\bstem\b[^.]{0,20}\bin\b",
            r"\btoestemming", r"n[õo]ustu\w*", r"annan n[õo]usoleku")
READ = rx(r"\b(?:have )?read\b", r"zapozna\w+", r"przeczyta\w+", r"\bgelesen\b", r"zur kenntnis", r"\bpris connaissance\b", r"\bavoir lu\b", r"\bai lu\b", r"\bgelezen\b",
          r"\btutvunud\b", r"\blugenud\b")
OPT_OUT = rx(r"\b(?:do not|don.t|no longer) (?:want|wish|send|contact)", r"\bnie (?:chc[ęe]|[żz]ycz[ęe]|wyra[żz]am)", r"\bm[öo]chte (?:keine|nicht)", r"\bkeine\b[^.]{0,40}\berhalten",
             r"\bnicht m[öo]cht\w*", r"\bne (?:souhait\w+|veux) (?:pas|plus)", r"\b(?:wil|wens) (?:geen|niet)", r"\bdat niet wilt?\b", r"\bei soovi\b")
STOP = rx(r"unsubscrib\w*", r"withdraw\w*", r"\bopt[- ]out", r"\bat any time\b", r"zrezygnowa\w*", r"rezygn\w+", r"wycofa\w*", r"wypisa\w*", r"\bcofn[ąa]\w*",
          r"abmeld\w*", r"widerruf\w*", r"jederzeit", r"d[ée]sinscri\w*", r"d[ée]sabonn\w*", r"retirer", r"afmelden", r"intrekken", r"loobuda", r"tagasi v[õo]tta")
SENSITIVE_TEXT = rx(r"allerg\w*", r"\bhealth\b", r"zdrow\w+", r"gesundheit\w*", r"sant[ée]\b", r"gezondheid\w*", r"tervis\w*", r"this information", r"t[ęe] informacj\w+")
REMEMBER = rx(r"remember me", r"stay signed", r"keep me (?:signed|logged)", r"zapami[ęe]taj", r"nie wylogowuj", r"angemeldet bleiben", r"rester connect\w+", r"se souvenir",
              r"ingelogd blijven", r"onthoud mij", r"j[äa]ta mind meelde")
ALSO = rx(r"\b(?:and|or|as well as|oraz|i|lub|und|oder|sowie|et|ou|en|of|ja|v[õo]i)\b(?: \w+){0,2}$")  # "from us AND our partners"
PRICE = rx(r"(?:€|£|\$|z[łl]\b|\beur\b|\bpln\b)\s?\d", r"\d[\d., ]*\s?(?:€|£|z[łl]\b|\beur\b|\bpln\b)")
PAY = rx(r"\bpay\b", r"\bbuy\b", r"\bpurchase\b", r"obligation to pay", r"zap[łl]a\w*", r"p[łl]ac[ęe]", r"kup(?:uj[ęe]|)\b", r"zahlungspflichtig", r"kostenpflichtig", r"\bkaufen\b",
         r"\bzahlen\b", r"\bpayer\b", r"\bpaiement\b", r"\bacheter\b", r"\bbetal\w*", r"\bkopen\b", r"\bmaks\w*", r"\bosta\b")
REQUIRED_WORD = rx(r"\((?:required|wymagan\w+|obowi[ąa]zkow\w+|erforderlich|pflichtfeld|obligatoire|verplicht|kohustuslik)\)")
IMPLIED = rx(r"\bby (?:\w+ ){0,4}?(?:submitting|sending|signing|clicking|continuing|registering|using|joining|subscribing)\b", r"(?:przesy[łl]aj[ąa]c|wysy[łl]aj[ąa]c|klikaj[ąa]c|rejestruj[ąa]c|zak[łl]adaj[ąa]c|kontynuuj[ąa]c)",
             r"\bmit (?:dem|der|ihrer|deiner|einem) (?:\w+ ){0,3}?(?:absenden|klick\w*|anmeldung|registrierung|nutzung)", r"\bindem sie\b", r"\ben (?:cliquant|soumettant|envoyant|vous inscrivant|continuant)",
             r"\bdoor (?:\w+ ){0,5}?(?:verzenden|klikken|registreren|verder|te \w+)", r"(?:saates|registreerudes|vajutades|j[äa]tkates)")

FIELDS = [  # order matters: the first match wins
    ("national identity number", rx(r"\bpesel\b", r"\bssn\b", r"social.?security", r"national.?id", r"\bbsn\b", r"burgerservice", r"isikukood", r"personalausweis",
                                    r"steuer.?id\b", r"num[ée]ro de s[ée]cu\w*", r"numer dowodu", r"passport", r"paszport", r"id.?card")),
    ("religion or belief", rx(r"religi", r"wyznani", r"konfession", r"\bgeloof\b", r"\busk\b")),
    ("health", rx(r"\bhealth", r"medical", r"allerg", r"disabilit", r"disease", r"zdrow", r"chorob", r"niepe[łl]nospr", r"gesundheit", r"krankheit", r"\bsant[ée]\b", r"maladie",
                  r"gezondheid", r"tervis", r"pregnan")),
    ("marital status or children", rx(r"marital", r"stan.?cywilny", r"familienstand", r"[ée]tat civil", r"burgerlijke staat", r"perekonnaseis")),
    ("nationality", rx(r"nationalit", r"citizenship", r"obywatelstw", r"staatsangeh", r"kodakondsus")),
    ("gender or title", rx(r"\bgender\b", r"\bsex\b", r"\bp[łl]e[ćc]\b", r"geschlecht", r"\banrede\b", r"\bcivilit[ée]\b", r"\bgeslacht\b", r"\bsugu\b", r"salutation")),
    ("date of birth", rx(r"birth", r"\bdob\b", r"\bbday\b", r"urodzeni", r"urodzin", r"geburt", r"naissance", r"geboorte", r"s[üu]nni")),
    ("salary", rx(r"salary", r"\bpay.?history", r"(?:current|present|previous|last|past|expected|desired).?(?:pay|wage|compensation|remuneration)\b", r"wynagrodzeni", r"zarobk",
                  r"gehalt", r"salaire", r"r[ée]mun[ée]ration", r"\bsalaris", r"\bpalk", r"\bpalga", r"t[öo][öo]tasu")),
    ("password", rx(r"password", r"has[łl]o\b", r"passwort", r"mot.de.passe", r"wachtwoord", r"parool")),
    ("email", rx(r"e-?mail", r"courriel", r"e-?post")),
    ("phone", rx(r"phone", r"\btel\b", r"mobile", r"telefon", r"t[ée]l[ée]phone", r"kom[óo]rk", r"handy", r"whatsapp")),
    ("company size", rx(r"(?:company|team|firm\w*).?size", r"employees", r"headcount", r"pracownik[óo]w", r"mitarbeiter", r"effectif", r"werknemers", r"t[öo][öo]tajate")),
    ("budget", rx(r"budget", r"bud[żz]et", r"revenue", r"turnover", r"eelarve")),
    ("tax number", rx(r"\bvat\b", r"\bnip\b", r"ust.?id", r"tax.?(?:id|number)", r"siren|siret", r"\bbtw\b", r"\bkmkr\b")),
    ("company", rx(r"company", r"organi[sz]ation", r"\bfirm", r"unternehmen", r"soci[ée]t[ée]", r"entreprise", r"bedrijf", r"ettev[õo]te")),
    ("job title", rx(r"job.?title", r"\bposition\b", r"stanowisk", r"funktion", r"\bfonction\b", r"\bfunctie\b", r"\bamet\b")),
    ("photo", rx(r"photo", r"avatar", r"zdj[ęe]ci", r"\bfoto\b", r"lichtbild")),
    ("postal address", rx(r"address", r"\bstreet", r"post.?code", r"\bzip\b", r"\badres\b", r"\bulica\b", r"stra[ßs]", r"\badresse\b", r"code.postal", r"\baadress")),
    ("name", rx(r"\bname\b", r"first.?name", r"last.?name", r"full.?name", r"surname", r"\bimi[ęe]", r"nazwisk", r"vorname", r"nachname", r"pr[ée]nom", r"\bnom\b", r"\bnaam\b", r"achternaam", r"\bnimi\b")),
    ("message", rx(r"message", r"comment", r"question", r"wiadomo[śs][ćc]", r"nachricht", r"bericht", r"s[õo]num")),
]
PAY_PAST = rx(r"\b(?:current|present|previous|last|past|earlier|former|existing)", r"history", r"\bobecn", r"poprzedn", r"dotychczas", r"ostatni", r"\baktuell", r"derzeitig", r"\bjetzig",
              r"bisherig", r"vorherig", r"fr[üu]her", r"\bletzt", r"actuel", r"pr[ée]c[ée]dent", r"derni[èe]r", r"ant[ée]rieur", r"huidig", r"\bvorig", r"laatst", r"eerder",
              r"praegu", r"eelmi", r"\bsenise", r"\bsenine", r"viima")
PAY_WANTED = rx(r"expect", r"desired", r"oczekiwa", r"vorstellung", r"wunsch", r"erwart", r"pr[ée]tention", r"souhait", r"attend", r"gewenst", r"verwacht", r"soovi", r"ootus", r"oodatav")
PERSONAL = {name for name, _ in FIELDS} - {"company size", "budget", "company", "message", "tax number", "password"} | {"message", "file"}
SENSITIVE = {"national identity number", "religion or belief", "health", "marital status or children", "nationality", "gender or title"}
NOT_NEEDED = {
    "newsletter": {"phone", "company", "company size", "budget", "job title", "postal address", "date of birth", "photo", "salary", "tax number"},
    "waitlist": {"phone", "company size", "budget", "job title", "postal address", "date of birth", "photo", "salary", "tax number"},
    "contact": {"phone", "company size", "budget", "postal address", "date of birth", "photo", "salary", "tax number"},
    "demo": {"phone", "company size", "budget", "job title", "postal address", "date of birth", "photo", "salary", "tax number"},
    "sign-up": {"phone", "company size", "budget", "job title", "postal address", "date of birth", "photo", "salary"},
    "checkout": {"phone", "company size", "budget", "job title", "date of birth", "photo", "salary"},
    "event": {"phone", "company size", "budget", "postal address", "date of birth", "photo", "salary", "tax number"},
    "job application": {"postal address", "date of birth", "photo"},
    "unknown": {"date of birth", "photo"},
}
PURPOSES = [
    ("search", rx(r"\bsearch\b", r"szukaj", r"wyszuk", r"\bsuche?\b", r"recherche", r"zoeken", r"\botsi")),
    ("preferences", rx(r"unsubscrib", r"preference", r"wypisz", r"abmelden", r"d[ée]sinscri", r"afmelden", r"withdraw", r"cancel")),
    ("password reset", rx(r"(?:reset|forgot|recover)\w*.?password", r"password.?(?:reset|recovery)", r"(?:reset|przypom)\w* has[łl]", r"passwort (?:vergessen|zur)", r"mot de passe oubli")),
    ("login", rx(r"\blog.?in\b", r"\bsign.?in\b", r"zaloguj", r"logowani", r"einloggen", r"se connecter", r"\binloggen\b", r"logi sisse")),
    ("checkout", rx(r"check.?out", r"\border\b", r"\bcart\b", r"\bpayment\b", r"zam[óo]wieni", r"koszyk", r"\bkasse\b", r"bestell", r"\bcommande", r"\bpanier\b", r"\btellimus")),
    ("job application", rx(r"\bjobs?\b", r"\bcareers?\b", r"recruit", r"applicant", r"rekrutac", r"aplikuj", r"kandydat", r"bewerb", r"candidature", r"sollicit", r"kandideeri")),
    ("event", rx(r"\bevents?\b", r"webinar", r"workshop", r"wydarzeni", r"veranstaltung", r"[ée]v[ée]nement", r"evenement", r"\b[üu]ritus")),
    ("waitlist", rx(r"wait.?(?:ing.?)?list", r"early.?access", r"lista oczekuj", r"warteliste", r"liste d.attente", r"wachtlijst", r"ootenimekir")),
    ("newsletter", rx(r"newsletter", r"subscribe", r"zapisz (?:mnie|si[ęe])", r"nieuwsbrief", r"uudiskiri")),
    ("demo", rx(r"\bdemo\b", r"\bquote\b", r"prezentacj", r"\bwycen", r"\bangebot anfordern", r"\bdevis\b", r"offerte", r"esitlus")),
    ("contact", rx(r"contact", r"kontakt", r"get in touch", r"\bmessage\b", r"wiadomo", r"nachricht", r"[ée]crivez")),
    ("sign-up", rx(r"sign.?up", r"register", r"registration", r"create.{0,8}account", r"rejestr", r"za[łl][óo][żz] konto", r"registrier", r"konto erstellen", r"cr[ée]er.{0,8}compte", r"inscription",
                   r"account aanmaken", r"registreeru", r"loo konto")),
]
EMBEDDED = rx(r"typeform\.com", r"hsforms\.(?:net|com)", r"hubspot", r"tally\.so", r"jotform", r"docs\.google\.com/forms", r"list-manage\.com", r"mailchimp", r"calendly\.com",
              r"forms\.office\.com", r"airtable\.com/embed", r"getresponse", r"mailerlite", r"brevo|sendinblue|sibforms", r"fillout\.com", r"formstack", r"cognitoforms", r"convertkit|\bkit\.com")


# --- reading the markup ------------------------------------------------------------------------------------

def blank(match):
    return re.sub(r"[^\n]", " ", match.group(0))


def balanced(text, start):
    """Index just after the brace that closes text[start] == '{'. Quotes inside are respected."""
    depth, i, quote = 0, start, None
    while i < len(text):
        char = text[i]
        if quote:
            if char == "\\":
                i += 1
            elif char == quote:
                quote = None
        elif char in "\"'`":
            # an apostrophe in plain JSX text inside braces is rare; a quote must close on the same line or be a template
            if char == "`" or text.find(char, i + 1, (text.find("\n", i) + 1) or len(text)) != -1:
                quote = char
        elif char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
            if depth == 0:
                return i + 1
        i += 1
    return len(text)


class Value(str):
    """An attribute value. dynamic is True when it is an expression and not a plain text."""
    dynamic = False


def value(raw, dynamic=False):
    text = raw.strip()
    if dynamic:
        literal = re.fullmatch(r"([\"'`])(.*)\1", text, re.S)
        if literal and "${" not in text:
            text, dynamic = literal.group(2), False
    result = Value(text)
    result.dynamic = dynamic
    return result


def read_tag(text, start):
    """(name, attributes, self-closing, end) for the tag at start, or None if it is not a tag."""
    head = re.compile(r"<(/?)([A-Za-z][\w.:-]*)").match(text, start)
    if not head:
        return None
    i, attrs = head.end(), {}
    pattern = re.compile(r"[^\s=/>{}\"']+")
    while i < len(text):
        char = text[i]
        if char == ">":
            return head.group(1) + head.group(2), attrs, text[i - 1] == "/", i + 1
        if char == "{":
            end = balanced(text, i)
            attrs["..."] = Value((attrs.get("...", "") + " " + text[i + 1:end - 1]).strip())
            i = end
            continue
        found = pattern.match(text, i)
        if not found:
            i += 1
            continue
        key, i = found.group(0), found.end()
        gap = re.compile(r"\s*=\s*").match(text, i)
        if not gap:
            attrs[key.lower()] = Value("")
            continue
        i = gap.end()
        if i >= len(text):
            return None
        if text[i] in "\"'":
            end = text.find(text[i], i + 1)
            if end == -1:
                return None
            raw, i = text[i + 1:end], end + 1
            attrs[key.lower()] = value(raw, key.startswith((":", "v-", "@", "#")))
        elif text[i] == "{":
            end = balanced(text, i)
            attrs[key.lower()], i = value(text[i + 1:end - 1], True), end
        else:
            bare = re.compile(r"[^\s>]*").match(text, i)
            attrs[key.lower()], i = Value(bare.group(0)), bare.end()
    return None


class Node:
    def __init__(self, kind, name, attrs, text, line, position):
        self.kind, self.name, self.attrs, self.text, self.line, self.position = kind, name, attrs, text, line, position
        self.end = None

    def get(self, *names):
        for name in names:
            for key in (name, ":" + name, "v-bind:" + name):
                if key in self.attrs:
                    return self.attrs[key]
        return None


class Page:
    def __init__(self, source, suffix, strings):
        self.source, self.strings, self.hidden_text = source, strings, 0
        self.code = source if suffix in CODE else "\n".join(re.findall(r"<script\b[^>]*>(.*?)</script>", source, re.S | re.I))
        if suffix == ".astro":
            self.code += source.split("---", 2)[1] if source.startswith("---") else ""
        text = re.sub(r"<!--.*?-->", blank, source, flags=re.S)
        text = re.sub(r"\{\s*/\*.*?\*/\s*\}", blank, text, flags=re.S)
        if suffix not in CODE:
            text = re.sub(r"(<(script|style)\b[^>]*>)(.*?)(</\2>)", lambda m: m.group(1) + blank(re.match(r"(?s).*", m.group(3))) + m.group(4), text, flags=re.S | re.I)
        self.nodes = []
        self.parse(text)

    def readable(self, raw):
        """Text of a node: expressions become their literal strings or the entry of the strings file."""
        def expression(match):
            inner = match.group(0).strip("{} \n\t")
            key = re.search(r"\b(?:\$?t|i18n\.t|translate)\(\s*[\"'`]([^\"'`]+)[\"'`]", inner)
            if key:
                if key.group(1) in self.strings:
                    return " " + self.strings[key.group(1)] + " "
                self.hidden_text += 1
                return " "
            return " " + " ".join(m[1] for m in re.findall(r"([\"'`])((?:(?!\1).)*\s(?:(?!\1).)*)\1", inner)) + " "
        text = re.sub(r"\{\{.*?\}\}|\{[^{}]*\}", expression, raw, flags=re.S)
        entities = {"&nbsp;": " ", "&amp;": "&", "&#39;": "'", "&apos;": "'", "&rsquo;": "'", "&quot;": '"', "&euro;": "€"}
        for entity, char in entities.items():
            text = text.replace(entity, char)
        return re.sub(r"\s+", " ", text).strip()

    def parse(self, text):
        i, line, last = 0, 1, 0
        while i < len(text):
            start = text.find("<", i)
            if start == -1:
                start = len(text)
            tag = read_tag(text, start) if start < len(text) else None
            while start < len(text) and not tag:
                start = text.find("<", start + 1)
                if start == -1:
                    start = len(text)
                    break
                tag = read_tag(text, start)
            if start > i:
                line += text.count("\n", last, i)
                last = i
                self.nodes.append(Node("text", "", {}, text[i:start], line, i))
            if not tag:
                break
            line += text.count("\n", last, start)
            last = start
            name, attrs, closed, end = tag
            kind = "close" if name.startswith("/") else "single" if closed or name.lower() in VOID else "open"
            self.nodes.append(Node(kind, name.lstrip("/"), attrs, "", line, start))
            i = end
        waiting = []
        for index, node in enumerate(self.nodes):
            if node.kind == "open":
                waiting.append((node.name, index))
            elif node.kind == "close":
                for back in range(len(waiting) - 1, -1, -1):
                    if waiting[back][0] == node.name:
                        self.nodes[waiting[back][1]].end = index
                        del waiting[back:]
                        break
        for index, node in enumerate(self.nodes):
            if node.kind == "single":
                node.end = index
            elif node.kind == "open" and node.end is None:
                node.end = index

    def text(self, first, last):
        return re.sub(r"\s+", " ", " ".join(self.readable(n.text) for n in self.nodes[first:last + 1] if n.kind == "text")).strip()

    def attribute(self, node, *names):
        """A text attribute as people see it, translated where possible."""
        found = node.get(*names)
        if found is None:
            return ""
        return self.readable("{" + found + "}") if found.dynamic else str(found)

    def starts_true(self, name):
        """'state' if the variable starts as true, 'object' if a key of that name is true, else ''."""
        parts = re.findall(r"[A-Za-z_$][\w$]*", name or "")
        if not parts:
            return ""
        first, last = re.escape(parts[0]), re.escape(parts[-1])
        if len(parts) == 1:
            generic = r"(?:<[^>()]*>)?"
            if re.search(rf"\[\s*{first}\s*,[^\]]*\]\s*=\s*(?:React\.)?useState{generic}\(\s*true\s*\)", self.code):
                return "state"
            if re.search(rf"\b(?:let|const|var)\s+{first}\b[^=\n;]*=\s*(?:ref{generic}\(\s*|\$state{generic}\(\s*)?true\b", self.code):
                return "state"
        if re.search(rf"[\"']?\b{last}\b[\"']?\s*:\s*true\b", self.code):
            return "object"
        return ""


class Control:
    def __init__(self, page, index, labels):
        self.page, self.index, self.node = page, index, page.nodes[index]
        node, lower = self.node, self.node.name.lower()
        self.type = (node.get("type") or "").lower()
        if "checkbox" in lower or lower.endswith(("switch", "toggle")) or (node.get("role") or "") in ("checkbox", "switch"):
            self.type = "checkbox"
        self.component = node.name[:1].isupper()
        self.label, self.how = self.find_label(labels)
        needed = node.get("required", "aria-required", "isrequired")
        self.required = needed is not None and needed.lower() not in ("false", "{false}") or bool(REQUIRED_WORD.search(self.label))

    def find_label(self, labels):
        page, node = self.page, self.node
        direct = page.attribute(node, "aria-label")
        if direct:
            return direct, "aria-label"
        own = page.attribute(node, "label")
        if own:
            return own, "label"
        ident = node.get("id")
        for first in labels:
            label = page.nodes[first]
            target = label.get("for", "htmlfor")
            if ident and target and target == ident:
                return page.text(first, label.end), "label"
            if first < self.index <= label.end:
                return page.text(first, label.end), "label"
        named = node.get("aria-labelledby")
        if named and not named.dynamic:
            texts = [page.text(i, n.end) for i, n in enumerate(page.nodes) if n.attrs.get("id") in named.split()]
            return " ".join(texts), "aria-labelledby"
        if self.component and node.kind == "open" and node.end > self.index:
            inner = page.text(self.index, node.end)
            if inner:
                return inner, "label"
        return "", ""

    def nearby(self, last):
        """Text after a box that has no label, up to the next control."""
        words = []
        for node in self.page.nodes[self.index + 1:last + 1]:
            if node.kind != "close" and (is_control(node) or is_submit(node)):
                break
            if node.kind == "text":
                words.append(self.page.readable(node.text))
        return " ".join(" ".join(words).split())[:300]

    def ticked(self):
        """(how, certain) if the box starts ticked."""
        for key in ("checked", "defaultchecked", "aria-checked", "defaultselected", "default-checked", "initialchecked", "bind:checked", "v-model", "modelvalue"):
            found = self.node.get(key)
            if found is None:
                continue
            if key in ("bind:checked", "v-model") or found.dynamic and found.lower() not in ("true", "false", "!0"):
                state = self.page.starts_true(found)
                if state:
                    return f"starts as true in the code ({found[:40]})", state == "state"
                continue
            if found.lower() in ("", "checked", "true", "!0"):
                return f"has {key}", True
        registered = re.search(r"register\(\s*[\"'`]([\w.]+)", self.node.attrs.get("...", ""))
        name = registered.group(1) if registered else ""
        if name and self.page.starts_true(name) == "object":
            return f"starts as true in the code ({name})", False
        return None

    def category(self):
        if self.type == "file":
            return "file"
        names = " ".join(str(self.node.get(k) or "") for k in ("name", "id", "autocomplete"))
        spaced = re.sub(r"([a-z])([A-Z])", r"\1 \2", names)
        spaced = re.sub(r"[_\-.\[\]]+", " ", spaced)
        kind = {"email": "email", "tel": "phone", "password": "password"}.get(self.type)
        if kind:
            return kind
        for text in (spaced, self.label, self.page.attribute(self.node, "placeholder")):
            for name, pattern in FIELDS:
                if text and pattern.search(text):
                    return name
        return ""


def is_control(node):
    if node.kind == "close":
        return False
    lower = node.name.lower()
    if lower in ("input", "textarea", "select"):
        return True
    return node.name[:1].isupper() and bool(re.search(r"(Input|TextField|Checkbox|Switch|Toggle|Select|Textarea|TextArea)$", node.name.split(".")[-1]))


def is_link(node):
    return node.kind != "close" and node.name.lower() in ("a", "link", "nuxtlink", "nuxt-link", "router-link", "routerlink", "navlink")


# --- the checks --------------------------------------------------------------------------------------------

class Report:
    def __init__(self, where):
        self.where, self.forms, self.notes = where, [], []

    def add_form(self, purpose, line, fields):
        form = {"purpose": purpose, "line": line, "fields": fields, "findings": []}
        self.forms.append(form)
        return form


def short(text, limit=130):
    text = " ".join(text.split())
    return text if len(text) <= limit else text[:limit - 3].rstrip() + "..."


def sentences(text):
    return [part for part in re.split(r"(?<=[.!?])\s+", text) if part]


def together(text, *patterns):
    """True if one sentence of the text matches every pattern."""
    return any(all(p.search(s) for p in patterns) for s in sentences(text))


def purpose_of(page, first, last, controls, name_hint):
    form = page.nodes[first]
    names = " ".join(str(form.get(k) or "") for k in ("id", "name", "class", "classname", "action", "aria-label", "data-form"))
    names = re.sub(r"[_\-/.]+", " ", re.sub(r"([a-z])([A-Z])", r"\1 \2", names))
    buttons = " ".join(button_text(page, i) for i in range(first, last + 1) if is_submit(page.nodes[i]))
    legends = " ".join(page.text(i, n.end) for i, n in enumerate(page.nodes[first:last + 1], first)
                       if n.kind == "open" and n.name.lower() in ("h1", "h2", "h3", "h4", "legend"))
    for text in (names, buttons, legends, name_hint):
        for purpose, pattern in PURPOSES:
            if text and pattern.search(text):
                return purpose
    kinds = {c.category() for c in controls if c.type not in ("checkbox", "radio", "hidden", "submit", "button")}
    if "password" in kinds:
        return "login" if len(kinds) <= 2 and not any(c.type == "checkbox" and TERMS.search(c.label) for c in controls) else "sign-up"
    if kinds == {"email"}:
        return "newsletter"
    return "unknown"


def is_submit(node):
    if node.kind == "close":
        return False
    lower = node.name.lower()
    kind = (node.get("type") or "").lower()
    return lower == "input" and kind in ("submit", "image") or (lower == "button" or node.name.endswith("Button")) and kind not in ("button", "reset")


def button_text(page, index):
    node = page.nodes[index]
    if node.name.lower() == "input":
        return page.attribute(node, "value", "alt")
    return page.text(index, node.end) or page.attribute(node, "aria-label", "label", "children")


def check_form(page, report, first, last, real, options, name_hint):
    nodes = page.nodes
    labels = [i for i in range(len(nodes)) if nodes[i].kind == "open" and nodes[i].name.lower().endswith("label")]
    controls = [Control(page, i, labels) for i in range(first, last + 1) if is_control(nodes[i])]
    visible = [c for c in controls if c.type not in ("hidden", "submit", "button", "image", "reset")]
    if not visible and not real:
        return
    purpose = purpose_of(page, first, last, controls, name_hint)
    fields = [(c, c.category()) for c in visible if c.type not in ("checkbox", "radio")]
    kinds = [kind for _, kind in fields if kind]
    personal = [kind for kind in kinds if kind in PERSONAL]
    boxes = [c for c in visible if c.type in ("checkbox", "radio")]
    if not real and not personal and not any(ACCEPT.search(c.label) or MARKETING.search(c.label) for c in boxes):
        return
    form = report.add_form(purpose, nodes[first].line if real else (visible[0].node.line if visible else 1), kinds)

    def add(level, rule, line, seen, fix):
        form["findings"].append({"level": level, "rule": rule, "line": line, "seen": seen, "fix": fix})

    whole = page.text(first, last)
    box_ranges = []

    for box in boxes:
        text = box.label or box.nearby(last)
        line = box.node.line
        for index in labels:
            label = nodes[index]
            if index < box.index <= label.end or (box.node.get("id") and label.get("for", "htmlfor") == box.node.get("id")):
                box_ranges.append((index, label.end))
        if box.type == "checkbox" and not text:
            add("review", "no-text", line, "a checkbox whose text the script cannot see", "Read the text on the page, or pass the translations with --strings.")
        marketing, partners = bool(MARKETING.search(text)), bool(PARTNERS.search(text))
        training, calls = bool(TRAINING.search(text)), bool(CALLS.search(text) and (marketing or ACCEPT.search(text)))
        out = bool(OPT_OUT.search(text))
        policy = together(text, ACCEPT, POLICY) or together(text, READ, POLICY)
        terms = bool(TERMS.search(text)) and (bool(ACCEPT.search(text)) or bool(READ.search(text)))
        data = together(text, ACCEPT, DATA)
        sensitive = bool(SENSITIVE_TEXT.search(text))
        extra = [name for name, on in (("marketing", marketing), ("partners", partners), ("AI training", training), ("calls", calls and not marketing)) if on]

        state = box.ticked()
        if state:
            how, certain = state
            if REMEMBER.search(text):
                add("review", "preticked", line, f"\"{short(text, 60)}\" {how}", "Leave it empty: the person decides to stay signed in.")
            elif out:
                add("review", "preticked", line, f"an objection box {how}: \"{short(text)}\"", "Better empty, or a clear yes box. A ticked \"no\" confuses people.")
            elif extra or policy or terms or data or ACCEPT.search(text):
                if box.type == "checkbox" or extra:
                    add("high" if certain else "medium", "preticked", line, f"{how}: \"{short(text)}\"",
                        "Start empty. A box ticked in advance is not consent (GDPR recital 32, CJEU C-673/17).")
            elif PRICE.search(text) and box.type == "checkbox":
                add("high", "preticked", line, f"a paid extra {how}: \"{short(text)}\"", "Start empty. Paid extras need an express yes (Directive 2011/83/EU Art. 22).")
            elif box.type == "checkbox":
                add("review", "preticked", line, f"a box {how}: \"{short(text)}\"", "If it concerns data, messages or money, start empty.")

        if extra and (terms or policy or data) and not out:
            joined = [n for n, on in (("terms", terms), ("privacy policy", policy), ("data processing", data)) if on] + extra
            add("high", "bundled", line, f"one box for {', '.join(joined)}: \"{short(text)}\"", "One purpose, one box. Terms may be required, the rest may not. Delete the acceptance of the policy.")
        elif len(extra) > 1 and not out and (extra != ["marketing", "partners"] or ALSO.search(text[:PARTNERS.search(text).start()].rstrip())):
            add("high", "bundled", line, f"one box for {', '.join(extra)}: \"{short(text)}\"", "Separate box for each purpose.")
        elif terms and policy:
            add("medium", "accept-policy", line, f"terms and privacy policy accepted together: \"{short(text)}\"",
                "Box for the terms only. Next to it, a plain link to the policy: people are informed, they do not accept (GDPR Art. 13).")
        elif policy and not extra:
            add("medium", "accept-policy", line, f"\"{short(text)}\"", "Delete the box. Put a short notice with a link to the policy beside the form.")
        elif data and not extra and not sensitive:
            add("medium", "vague-consent", line, f"\"{short(text)}\"",
                "Name the purpose. If the data is needed for what the person asked for, no consent is needed: delete the box.")
        if marketing and calls and EMAILS.search(text) and not out:
            add("review", "bundled", line, f"email and phone in one box: \"{short(text)}\"", "A choice for each channel: the rules for calls differ by country.")
        if partners and not out:
            add("high", "unnamed-partners", line, f"\"{short(text)}\"", "Name each company, or do not pass the data on.")
        if box.required and extra and not out and box.type == "checkbox":
            add("high", "required-marketing", line, f"required: \"{short(text)}\"", "Make it optional. Consent under pressure is not free (GDPR Art. 7(4)).")
        if marketing and not out and not terms and purpose != "preferences" and box.type == "checkbox" and not STOP.search(whole):
            add("review", "no-withdrawal", line, f"\"{short(text)}\"", "Say how to stop: \"I can unsubscribe at any time\" (GDPR Art. 7(3)).")

    # sentences outside the boxes
    outside = " ".join(page.readable(n.text) for i, n in enumerate(nodes[first:last + 1], first)
                       if n.kind == "text" and not any(a <= i <= b for a, b in box_ranges))
    outside = re.sub(r"\s+", " ", outside)
    for sentence in sentences(outside):
        if IMPLIED.search(sentence) and ACCEPT.search(sentence):
            if MARKETING.search(sentence) and purpose not in ("newsletter", "waitlist"):
                add("high", "implied-marketing", form["line"], f"\"{short(sentence)}\"", "Own box, empty, optional. Sending a form is not consent to something else.")
            elif POLICY.search(sentence) or DATA.search(sentence):
                add("medium", "accept-policy", form["line"], f"\"{short(sentence)}\"", "Inform instead: \"How we use your data: privacy policy\". Accepting terms may stay in its own sentence or box.")

    # privacy link
    silent = purpose in ("login", "search", "preferences", "password reset")
    if personal and not silent:
        start, end = nodes[first].position, nodes[last].position
        linked = any(is_link(n) and (not real or start - 800 <= n.position <= end + 800)
                     and (PRIVACY_HREF.search(str(n.get("href", "to") or "")) or POLICY.search(page.text(i, n.end))) for i, n in enumerate(nodes))
        if not linked:
            mentioned = POLICY.search(whole)
            add("medium", "no-privacy-link", form["line"], "the policy is mentioned but not linked" if mentioned else f"collects {', '.join(sorted(set(personal)))}, no link to a privacy policy next to it",
                "Two or three sentences beside the button (who, what for, how long) and a link to the policy (GDPR Art. 13).")

    # fields
    for control, kind in fields:
        line = control.node.line
        if kind in SENSITIVE:
            level = "medium" if control.required else "review"
            add(level, "field", line, f"asks for {kind}{' (required)' if control.required else ''}", "Usually not needed and often protected. Delete it, or write down why and check references/special-cases.md.")
        elif kind == "salary" and purpose == "job application":
            words = " ".join([re.sub(r"[_\-.]+", " ", re.sub(r"([a-z])([A-Z])", r"\1 \2", str(control.node.get("name") or "") + " " + str(control.node.get("id") or ""))),
                              control.label, page.attribute(control.node, "placeholder")])
            past, wanted = bool(PAY_PAST.search(words)), bool(PAY_WANTED.search(words))
            if past and not wanted:
                add("high", "field", line, "asks an applicant for current or earlier pay",
                    "Delete it. An employer may not ask applicants about their pay history (Directive (EU) 2023/970 Art. 5(2), through national law; Poland: Labour Code Art. 22(1) § 1(6)). Ask what pay they expect, if you need it.")
            elif past == wanted:
                add("review", "field", line, "asks an applicant about pay, and the script cannot tell whether it means the past or the expected pay",
                    "Say \"expected pay\" and nothing else. A question about current or earlier pay has to go (Directive (EU) 2023/970 Art. 5(2)).")
        elif kind in NOT_NEEDED.get(purpose, ()):
            add("medium" if control.required else "review", "field", line, f"asks for {kind} in a {purpose} form{' (required)' if control.required else ''}",
                "Test: without this field, can we still do what the person asked? If yes, delete it or make it optional with a reason.")
        if not control.label and not (control.node.get("title")):
            holder = control.node.get("placeholder")
            what = kind or control.node.get("name") or control.type or control.node.name
            if control.component:
                add("review", "no-label", line, f"no label found for the component {control.node.name} ({what})", "Check the rendered page: visible label bound to the field.")
            else:
                add("medium", "no-label", line, f"field '{short(str(what), 40)}' has {'only a placeholder' if holder else 'no label'}", "Add a visible <label for=\"...\">.")
    for box in boxes:
        if not box.label and box.nearby(last):
            add("medium" if not box.component else "review", "no-label", box.node.line, f"box text is not bound to the box: \"{short(box.nearby(last), 80)}\"", "Put the text in a <label for=\"...\">.")

    # where the data goes
    targets = [(nodes[first], nodes[first].get("action"))] if real else []
    targets += [(n, n.get("formaction")) for n in nodes[first:last + 1] if n.kind != "close" and n.get("formaction")]
    script_driven = any(key in nodes[first].attrs for key in ("onsubmit", "@submit", "@submit.prevent", "v-on:submit", "on:submit", "on:submit|preventdefault"))
    for node, action in targets:
        address = str(action or "")
        if action is not None and action.dynamic:
            continue
        parts = urlsplit(address)
        host = (parts.hostname or "").lower()
        local = host in ("localhost", "127.0.0.1", "::1")
        if parts.scheme == "http" and not local or not host and options.page_scheme == "http" and personal:
            add("high", "insecure", node.line, f"sent over http{' to ' + host if host else ''}", "Use https. The data travels readable otherwise.")
        if parts.scheme == "mailto":
            add("medium", "data-in-url", node.line, "the form opens the visitor's mail program", "Post to your own server: there is no notice, no log and often no delivery.")
        if host and not local and not own_host(host, options.site):
            known = f"not {options.site}" if options.site else "give --site to tell your own host apart"
            add("review", "third-party", node.line, f"posts to {host} ({known})", "This company receives the data: name it in the policy, sign a processing agreement (data-map-and-vendors).")
        if real and node is nodes[first] and personal and not script_driven and parts.scheme != "mailto" and (node.get("method") or "get").lower() == "get":
            level = "medium" if node.get("method") or action else "review"
            add(level, "data-in-url", node.line, "sent with GET: personal data ends up in the address, in logs and in analytics" if level == "medium" else "no method and no address: if no script takes over, the data ends up in the address",
                "Use method=\"post\".")

    # order button
    if purpose == "checkout":
        buttons = [(i, button_text(page, i)) for i in range(first, last + 1) if is_submit(nodes[i])]
        if buttons:
            index, text = buttons[-1]
            if not text:
                add("review", "order-button", nodes[index].line, "the script cannot see the text of the order button", "It has to say that the order obliges to pay.")
            elif not PAY.search(text):
                add("medium", "order-button", nodes[index].line, f"order button says \"{short(text, 60)}\"",
                    "If this click makes a consumer pay, now or later, the button says so: \"Order with obligation to pay\" or \"Pay now\" (Directive 2011/83/EU Art. 8(2)).")


def own_host(host, site):
    return bool(site) and (host == site or host.endswith("." + site))


def check_page(source, suffix, where, options):
    page, report = Page(source, suffix, options.strings_map), Report(where)
    hint = re.sub(r"([a-z])([A-Z])", r"\1 \2", re.sub(r"[_\-.]+", " ", Path(urlsplit(where).path).stem)) if where else ""
    covered = []
    for index, node in enumerate(page.nodes):
        if node.kind == "open" and node.name.lower() == "form" and node.end > index:
            covered.append((index, node.end))
            check_form(page, report, index, node.end, True, options, hint)
    loose = [i for i, n in enumerate(page.nodes) if is_control(n) and not any(a <= i <= b for a, b in covered)]
    if loose:
        check_form(page, report, loose[0], len(page.nodes) - 1 if not covered else loose[-1], False, options, hint)
    seen = set()
    for node in page.nodes:
        if node.kind == "close" or node.name.lower() not in ("iframe", "script"):
            continue
        address = str(node.get("src", "data-src") or "")
        host = urlsplit(address if "//" in address else "").hostname
        if host and EMBEDDED.search(address) and host not in seen:
            seen.add(host)
            report.notes.append({"level": "review", "rule": "embedded", "line": node.line, "seen": f"a form or booking tool from {host}, which this script cannot read",
                                 "fix": "Open it, check its boxes, fields and notice by hand. The company receives the data."})
    for address in sorted(set(re.findall(r"(?:fetch|axios(?:\.post)?|\$fetch|ky\.post)\(\s*[\"'`](https?://[^\"'`\s$]+)", page.code))):
        host = (urlsplit(address).hostname or "").lower()
        if (report.forms or covered) and host not in ("localhost", "127.0.0.1") and not own_host(host, options.site):
            report.notes.append({"level": "high" if address.startswith("http:") else "review", "rule": "insecure" if address.startswith("http:") else "third-party",
                                 "line": page.source[:page.source.find(address)].count("\n") + 1, "seen": f"code sends a request to {host}",
                                 "fix": "If form data goes there, name the company in the policy and sign a processing agreement."})
    if page.hidden_text:
        report.notes.append({"level": "review", "rule": "no-text", "line": 1, "seen": f"{page.hidden_text} texts come from a translation file",
                             "fix": "Run again with --strings <file.json> for each language, or check the rendered page."})
    return report


# --- input and output --------------------------------------------------------------------------------------

def flatten(data, prefix=""):
    result = {}
    for key, item in data.items():
        name = f"{prefix}{key}"
        if isinstance(item, dict):
            result.update(flatten(item, name + "."))
        elif isinstance(item, str):
            result[name] = item
    return result


def clean_address(address):
    parts = urlsplit(address)
    host = (parts.hostname or "") + (f":{parts.port}" if parts.port else "")
    return urlunsplit((parts.scheme, host, parts.path, "", ""))


def fetch(address):
    request = urllib.request.Request(address, headers={"User-Agent": AGENT, "Accept": "text/html"}, method="GET")
    with urllib.request.urlopen(request, timeout=20) as answer:
        kind = answer.headers.get_content_type()
        if kind not in ("text/html", "application/xhtml+xml"):
            raise ValueError(f"the address returns {kind}, not a web page")
        raw = answer.read(MAX_BYTES)
        return raw.decode(answer.headers.get_content_charset() or "utf-8", "replace"), answer.geturl()


def files_in(target):
    path = Path(target)
    if path.is_file():
        return [path]
    if not path.is_dir():
        raise ValueError(f"not found: {target}")
    return [p for p in sorted(path.rglob("*")) if p.is_file() and p.suffix.lower() in SUFFIXES and not SKIP_FILES.search(p.name)
            and not SKIP_DIRS & set(p.relative_to(path).parts[:-1])]


def arguments():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("target", nargs="+", help="file, folder, or http(s) address of your own page")
    parser.add_argument("--site", default="", help="your own domain, for example example.eu, so that other hosts are recognised")
    parser.add_argument("--strings", action="append", default=[], metavar="FILE", help="JSON file with translations, for t('key') texts; can be repeated, later files win")
    parser.add_argument("--json", action="store_true", help="print JSON")
    parser.add_argument("--fail-on", choices=LEVELS, help="exit code 1 if there is a finding of this level or higher")
    return parser.parse_args()


def main():
    options = arguments()
    options.site = re.sub(r"^www\.", "", (urlsplit(options.site).hostname if "//" in options.site else options.site).lower().strip("/"))
    given_site, reports, problems = options.site, [], []
    options.strings_map = {}
    try:
        for name in options.strings:
            options.strings_map.update(flatten(json.loads(Path(name).read_text(encoding="utf-8"))))
    except (OSError, ValueError, AttributeError) as error:
        print(f"Cannot read the strings file: {error}", file=sys.stderr)
        return 2
    for target in options.target:
        options.site, options.page_scheme = given_site, ""
        try:
            if re.match(r"https?://", target, re.I):
                source, final = fetch(target)
                options.site = given_site or re.sub(r"^www\.", "", urlsplit(final).hostname or "")
                local = urlsplit(final).hostname in ("localhost", "127.0.0.1", "::1")
                options.page_scheme = "" if local else urlsplit(final).scheme
                report = check_page(source, ".html", clean_address(final), options)
                if clean_address(final) != clean_address(target):
                    report.notes.append({"level": "review", "rule": "redirect", "line": 1, "seen": f"{clean_address(target)} leads to {clean_address(final)}", "fix": "Make sure this is the page you meant."})
                if not report.forms and not report.notes:
                    report.notes.append({"level": "review", "rule": "no-text", "line": 1, "seen": "no form in the HTML the server sends",
                                         "fix": "If the page shows a form, JavaScript builds it: check the source files, or save the finished page from the browser and check that file."})
                reports.append(report)
            elif "://" in target:
                raise ValueError("only http and https addresses are read")
            else:
                found = files_in(target)
                if not found:
                    raise ValueError(f"no HTML, JSX, TSX, Vue, Svelte or Astro files in {target}")
                for path in found:
                    reports.append(check_page(path.read_bytes()[:MAX_BYTES].decode("utf-8", "replace"), path.suffix.lower(), str(path), options))
        except (OSError, ValueError, urllib.error.URLError) as error:
            problems.append(f"{clean_address(target) if '://' in target else target}: {error}")
    counts = {level: 0 for level in LEVELS}
    for report in reports:
        for finding in [f for form in report.forms for f in form["findings"]] + report.notes:
            counts[finding["level"]] += 1
    if options.json:
        print(json.dumps({"counts": counts, "pages": [{"where": r.where, "forms": r.forms, "notes": r.notes} for r in reports if r.forms or r.notes],
                          "read": len(reports), "errors": problems}, indent=2, ensure_ascii=False))
    else:
        for report in reports:
            if not report.forms and not report.notes:
                continue
            print(f"\n{report.where}")
            for form in report.forms:
                print(f"  form at line {form['line']}: looks like {form['purpose']}; fields: {', '.join(form['fields']) or 'none recognised'}")
                for finding in sorted(form["findings"], key=lambda f: (LEVELS.index(f["level"]), f["line"])):
                    print(f"    {finding['level'].upper():6} [{finding['rule']}] line {finding['line']}: {finding['seen']}\n           Fix: {finding['fix']}")
                if not form["findings"]:
                    print("    nothing found")
            for note in report.notes:
                print(f"    {note['level'].upper():6} [{note['rule']}] line {note['line']}: {note['seen']}\n           Fix: {note['fix']}")
        forms = sum(len(r.forms) for r in reports)
        print(f"\nRead: {len(reports)} page(s), {forms} form(s). Findings: {counts['high']} high, {counts['medium']} medium, {counts['review']} to review.")
        print("The script reads markup. It does not see what the server stores, what scripts add later, or whether a purpose is true. "
              "Nothing found is not proof that the form is lawful.")
    for problem in problems:
        print(f"Not read: {problem}", file=sys.stderr)
    if problems and not reports:
        return 2
    if options.fail_on and any(counts[level] for level in LEVELS[:LEVELS.index(options.fail_on) + 1]):
        return 1
    return 2 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
