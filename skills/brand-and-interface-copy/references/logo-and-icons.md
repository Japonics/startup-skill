# Logo, icons and who owns them

Load this in workflow steps 2 to 5.

## What is enough to launch

A logo has one job: to help someone recognise that it is you again. It takes its meaning from what the company does, so it is not worth a month or a large budget before there are customers. The cookbook's minimum:

1. The name set in a font, in a dark and a light version.
2. A square icon for the browser tab, profiles and the phone.
3. One main colour written as a code.
4. One file with the rules.

## Lessons from Susan Kare

Susan Kare designed the icons and fonts of the first Macintosh. In a talk for Y Combinator she describes decisions a small company can reuse. This is one designer's professional experience. Nobody has tested the advice in studies, the talk does not cover accessibility or small screens, and part of its advice was only on slides. Check each rule on your own mark with the tests below.

- **Meaning first.** She quotes Paul Rand's aim for a mark: meaningful and memorable. Form follows from that.
- **One or two details.** An icon keeps only what is needed to recognise it. Street signs work because they are simple. Her own printer icon carried paper-feed holes that added nothing, and she says a simpler one would have lasted longer.
- **No specific hardware.** A floppy disk for "save" aged with the disk. Draw an action or a plain object that will outlive the technology.
- **Limits help.** The first icons were 16 by 16 pixels in black and white. She treated the grid as a frame to work in. A mark that works under that limit works everywhere.
- **Pictures travel, words do not.** The first control panel used images instead of text so that one version served every language. For a European product in several languages, an icon without lettering saves a translation.
- **Abstract symbols need money.** She recalls Rand's warning: attaching a symbol that means nothing to a name takes a large budget to make it mean something. A company without that budget should look for the idea in the name itself.
- **Do not play with a mark nobody knows.** Recolouring a logo, repeating it as decoration and placing it on busy backgrounds is for brands everyone recognises.
- **Show several versions.** With one option the talk ends at "I like it" or "I don't". With three, people say what works.

## One day, start to finish

1. **Choose a font with an open licence.** The SIL Open Font License FAQ states that OFL fonts may be used in commercial design work and in logos with no further permission, that the artwork you make with the font is not covered by the licence, and that you keep the rights in your logo. Check that the font has the letters of every language you write in: ą ę ł ń ó ś ź ż, ä ö ü ß, é è ç œ, õ š ž.
2. **Set the name three ways.** Lower case, capitals, another weight. Adjust the spacing between letters by eye: defaults are often uneven.
3. **Add at most one detail.** A cut letter, a dot, two characters joined. If it does not help, keep the plain name.
4. **Make the icon.** The first letter or one simple shape on a solid square.
5. **Pick one colour.** Write its hex code down. Check it against white and against near-black, and check white and dark text on it.
6. **Export.** SVG for the site and print, PNG for profiles. File list below.
7. **Test** (next section), then fix.

## Tests

| Test | How | Passes when |
|---|---|---|
| Small size | the icon in a browser tab at 16 pixels | you can tell which mark it is |
| One colour | print on a black-and-white printer | nothing disappears |
| Dark background | phone preview in dark mode | the name is readable, the icon's edge is visible |
| A crowd | a screenshot with ten competitors' icons | yours stands out |
| Contrast | a contrast checker | a graphic that carries meaning has at least 3:1 against its background (WCAG 2.2, 1.4.11). Logos are exempt from the text contrast rule, but a mark people cannot see is still a bad mark |
| Memory | show the icon to five people for a moment, hide it, ask them to draw it | most drawings are recognisable |

## Files to ship

| File | Size | Used for |
|---|---|---|
| `logo.svg`, `logo-dark.svg` | vector | site header, documents, print |
| `logo-mono.svg` | vector, one colour | stamps, engraving, fax-grade print |
| `icon.svg` | vector, square | modern browsers' tab icon |
| `favicon.ico` | 32 by 32 | older browsers, some tools |
| `apple-touch-icon.png` | 180 by 180 | iPhone home screen |
| `icon-192.png`, `icon-512.png` | as named | web app manifest; 512 also for social profiles |
| `icon-maskable-512.png` | 512 by 512, mark inside a central safe zone | Android adaptive icons |
| `og-image.png` | wide image for link previews | chats and social posts |

The pixel sizes for the touch icon and manifest icons are a common convention, not one standard: confirm them in the guidelines of the platform you target. The manifest's `icons` entries take `src`, `sizes`, `type` and an optional `purpose` (`any`, `maskable`, `monochrome`), as MDN documents. App store icons have their own specifications from Apple and Google, which we did not open.

For search results Google asks for a square favicon, at least 8 by 8 pixels and preferably larger than 48 by 48, at a stable address that its crawlers can fetch, one per hostname. It can take days to weeks to appear and is not guaranteed.

`scripts/icon_kit.py` writes a starter `icon.svg`, `site.webmanifest`, the head lines and a contrast report.

## The rules file

Ten lines are enough, inside `brand-basics.md`: the font and its licence; the colour codes; the clear space around the mark; the smallest size; light and dark versions and when to use each; what not to do (stretch, recolour, add effects, place on photos).

## Who owns the mark

General information. Copyright and contract rules differ by country and none of the statements below was checked against national statutes for this skill: the contract wording belongs with a lawyer and `ip-and-open-source`.

| Who made it | What to assume | What to do |
|---|---|---|
| A founder | the founder owns it personally unless it was transferred | transfer or license it to the company in writing, like other founder IP |
| An employee, as part of the job | national law often gives the employer rights, with differences | check the employment contract |
| A freelancer or agency | the maker keeps the copyright by default; paying the invoice does not move it | a written contract that transfers the economic rights or grants an exclusive licence without time or territory limits, lists the uses, and allows changes. In some countries the wording has to follow statutory forms |
| A logo maker or template site | you get a licence, not ownership, and others may get the same mark | read the licence before filing it as a trade mark. The cookbook warns that the same mark may be sold to a hundred companies |
| An AI generator | whether copyright exists at all is uncertain. Courts look for a person's own creative choices in the result; a prompt and a selection may not be enough, and a first-instance court in Munich refused protection to three AI-made logos. `ip-and-open-source` says where to read the case law. The supplier's terms pass on only whatever rights exist | use AI for sketches; redraw the chosen mark by hand as vectors; keep sketches and decisions as a record; protect the sign as a trade mark, which does not depend on who drew it |

Whatever the route: fonts have licences too. System fonts and fonts from office packages are not automatically cleared for a logo. Ask the designer for a list of fonts and licences and whether AI was used.

## Hiring a designer

A good designer asks about customers and places of use before drawing. Look in the portfolio for marks that work small. Fill `assets/designer-brief.md`. The essentials from the cookbook: three directions, two rounds of changes; SVG and PDF, a one-colour version, a dark-background version, a square icon; rights transferred to the company on payment with a list of uses and permission to modify; fonts and licences listed; AI use declared.

## Mistakes

- Paying for a logo before the name passed its checks.
- A mark that needs colour or size to be recognised.
- Thin lines and small text inside the icon.
- A symbol that looks like a competitor's. Look at the figurative marks of companies in your field in TMview, not only at words.
- Changing the mark every quarter. The founder tires of it long before customers have learned it.
