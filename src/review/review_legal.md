# Legal review: coptic-church (d-bridge-it.github.io/coptic-church/)

Date: 21.12.2026. Scope: German/EU web law, copyright, data protection. This is a technical/legal plausibility check and does not replace advice from a lawyer.

## 1. Third-party requests / GDPR (fixed)

**Finding (before):** The page loaded Google Fonts from `fonts.googleapis.com`/`fonts.gstatic.com` and three images directly from `upload.wikimedia.org` / `thumb.wikimedia.org`. Each page view therefore sent the visitor's IP address to Google and to the Wikimedia Foundation (USA) with no legal basis and no information.
- LG München I, judgment of 20.01.2022, 3 O 17493/20: passing the dynamic IP address to Google through remotely loaded Google Fonts without consent violates the general right of personality and Art. 6(1) GDPR. The court awarded €100 in damages and an injunction (§§ 823, 1004 BGB analogously). The same reasoning applies to hotlinked Wikimedia images.

**Changes:**
- Fonts are now self-hosted in `assets/fonts/`: 15 woff2 files and `fonts.css` with `@font-face`. Subsets: Lato 300/400/700/900 (latin, latin-ext); Source Sans 3 300–800 (variable font: latin, latin-ext, cyrillic, cyrillic-ext); Noto Naskh Arabic 400–700 (variable font: arabic, latin, latin-ext). The files are the unmodified files that Google Fonts serves, and the `unicode-range` values are kept, so the page looks the same.
- Licence: SIL Open Font License 1.1 for all three fonts (Lato © Łukasz Dziedzic, RFN "Lato"; Source Sans 3 © Adobe, RFN "Source"; Noto Naskh Arabic © The Noto Project Authors). The OFL allows redistribution and embedding as long as the licence text goes with the files. That is done in `assets/fonts/OFL.txt`, which has all three texts from github.com/google/fonts. The Reserved Font Name clause only covers *modified* versions, and these files are not modified, so it does not apply.
- Images are now stored locally in `assets/img/`:
  - `anba-damian-wittwulf.jpg`: original, 366×477
  - `damian-cwindusks.jpg`: original, 217×283
  - `kloster-brenkhausen-1600.jpg`: scaled from the 1920 px Commons thumbnail to 1600×590
- `tpl.html` now uses relative paths. A grep of the rebuilt `index.html` found no `src`, `url()`, `@import` or `<link>` that points to an external host. The only remaining wikimedia URLs are `<a href>` links in the attributions; they load nothing until the visitor clicks them.
- A browser test of the file showed the local fonts loading (Lato; Noto Naskh Arabic in AR), the images loading, and the resource list containing no external entries.

## 2. Photo copyright (fixed)

Checked against the Commons API (extmetadata) on 21.12.2026:

| File | Author | Licence | Date | Use |
|---|---|---|---|---|
| File:Anba_Damian,_Bischof_der_Koptischen_Kirche_in_Deutschland.jpg | Wittwulf (own work) | CC BY-SA 3.0 | – | Bio portrait, unchanged |
| File:Damian_10cm.jpg | Cwindusks (own work) | CC BY-SA 3.0 | 2008-10-02 | Bio photo, unchanged |
| File:Höxter_-_2017-04-17_-_Kloster_Brenkhausen_(23).jpg | Tsungam (own work) | CC BY-SA 4.0 | 2017-04-17 | Header background: scaled, CSS crop, opacity 0.32 and a gradient |

The licences require the author name, licence name **with a link to the licence**, a source link, and a note of any changes: CC BY-SA 4.0 § 3(a)(1); CC BY-SA 3.0 § 4(c). Before the fix, the licence links and the note of changes were missing.

**Changes:** Each caption now has the author (linked to the Commons user page where one exists; Cwindusks has none, so that name is plain text), a Commons source link and the licence linked to its deed (de). The header image also has a note in 4 languages: "Ausschnitt, verkleinert und aufgehellt / cropped, scaled down and lightened". The `rel="noopener"` attribute was added to these links.

Using the images inside the page is a collection, not an adaptation of the images, so ShareAlike does **not** apply to the site text. The two portraits have not been edited.

## 3. Impressum (§ 5 DDG / § 18 MStV) and privacy notice (Art. 13 GDPR)

**Impressum duty:**
- § 5 DDG covers "geschäftsmäßige, in der Regel gegen Entgelt angebotene digitale Dienste". The site is published under the brand "D-Bridge". The owner's page https://d-bridge.eu/impressum belongs to **D-Bridge e. V.** (VR 7983, AG Dortmund), with Oleksandr Kovalchuk as chair and the person responsible under § 18(2) MStV.
- Courts generally treat the public web presence of an association as "geschäftsmäßig".
- Even if § 5 DDG did not apply, § 18(1) MStV requires name and address for any telemedia service that is not purely private or family-related. A public learning site does not meet that exception.
- **Result: an Impressum is required.**

**Change:** The footer now links to https://d-bridge.eu/impressum in all 4 languages ("Impressum" / "Legal notice (Impressum)" / "Выходные данные (Impressum)" / "بيانات الناشر (Impressum)"). Under BGH, 20.07.2006 – I ZR 228/03 (Anbieterkennzeichnung im Internet), a link that is easy to recognise and reaches the Impressum in at most two clicks is enough, including on another domain. No personal data was invented or copied into the site.

**Privacy notice:**
- The policy at d-bridge.eu/datenschutz covers different hosting (Spirit-House/Hostinger Frankfurt, Umami, TYPO3 cookie). It does **not** describe this site, so linking to it would give visitors wrong information.
- **Change:** A short, site-specific privacy notice was added as a collapsible `<details id="privacy">` in the footer, in all 4 languages. It opens through the "Datenschutz" link and covers:
  - **Controller:** a reference to the provider named in the Impressum.
  - **GitHub Pages hosting:** GitHub's documentation says the visitor's IP address "is logged and stored for security purposes" (docs.github.com, "What is GitHub Pages"). Legal basis given: Art. 6(1)(f) GDPR. The notice says a transfer to the USA is possible and links to the GitHub Privacy Statement.
  - No cookies, no tracking, no third-party requests.
  - localStorage.
  - External links.
  - Data subject rights (Art. 15–21 and Art. 77 GDPR).

**localStorage (`cq_lang`, `cq_seen`, `cq_best`):** § 25(1) TDDDG covers any storage on the user's device, including localStorage. The exemption in § 25(2) no. 2 TDDDG applies when the storage is strictly necessary for a service the user has explicitly requested. Here that means the language the user picked and the learning progress / best score the user created themselves. The data stays on the device and is never sent anywhere. The DSK guidance (OH Digitale Dienste) names language preference as an example of strictly necessary storage. **Result: no consent and no banner needed.** The privacy notice states this.

## 4. Other risks

- **Names of the Church, the monastery and the Metropolitan:**
  - Using them to describe the topic is permitted.
  - There is a risk under § 12 BGB (name right) and an impression of endorsement only if the site looks official.
  - The old footer text "Entwurf zur Durchsicht durch die Kirche" could suggest the Church is involved.
  - **Change:** A clear disclaimer in 4 languages was added to the footer. It says the site is private and unofficial, is not a publication of the Coptic Orthodox Church, the Brenkhausen monastery or Metropolitan Anba Damian, and was not created, reviewed or authorised by them. It also says the Church's own teaching is authoritative.
  - No other wording claiming official status was found. The word "monophysite" does not appear.
- **Photo of the Metropolitan:**
  - He is a public figure (bishop/metropolitan). The use is informational, in a biography.
  - Legal basis: § 23(1) no. 1 KUG (images from the sphere of contemporary history), together with Art. 85 GDPR / Art. 6(1)(f) GDPR.
  - § 23(2) KUG (legitimate interests of the person shown) is not affected: these are neutral portraits.
  - Risk: low.
- **Brand / design imitation of koptisches-kloster-brenkhausen.de:**
  - Colours, layout and freely licensed fonts are not protected as such.
  - No logo or text was copied, and the cross SVG is the site's own drawing.
  - The Coptic cross is a traditional religious symbol in the public domain.
  - Passing off (§ 4 no. 3 UWG) would require commercial activity and a risk of confusion about origin. The disclaimer rules that out.
  - Risk: low.
- **Links to sources** (Wikipedia, monastery site, Bistum Eichstätt, katholisch.de): these are plain hyperlinks and are allowed.

## 5. Accessibility (notes only, not changed)

- `lang` and `dir` are set dynamically for each language (`rtl` for AR), which works. The static HTML still contains `lang="de"`.
- The images now have alt text in all 4 languages (`data-ta`). The decorative SVGs use `aria-hidden`.
- Suggestions:
  - The quiz close button has `aria-label="×"`; a meaningful label ("Schließen"/"Close") would be better.
  - The language buttons should get `lang="…"` and `aria-pressed`.
  - Check the colour contrast of the footer text (#cfc6a8 on #363223 is borderline for 13 px text).
  - Respecting `prefers-reduced-motion` is already in place, which is good.

## Changed files
- `src/tpl.html`:
  - `<head>`: font link replaced with local `assets/fonts/fonts.css`
  - hero CSS: background image now local
  - bio images: now local, with alt text and full attribution
  - footer: disclaimer, attribution, Impressum/privacy links, privacy text
  - CSS: footer styles
  - JS: `data-ta`/`data-th` in `applyTexts()`, `#privLink` opens the privacy section
  - UI strings added: `alt1`, `alt2`, `heroMod`, `fontNote`, `disc`, `imp`, `priv`, `privText`
- New: `assets/fonts/*.woff2` (15 files), `assets/fonts/fonts.css`, `assets/fonts/OFL.txt`, `assets/img/*.jpg` (3 files).
- The biography text, the Q&A content and «© 2026 Oleksandr Kovalchuk · D-Bridge» are unchanged.
- **Deployment note:** the `assets/` folder must be uploaded to the repo together with `index.html`.

## Still to do (owner)

1. **Confirm who the provider is.** Is the site run by D-Bridge e. V. (then the Impressum link is correct), or is it Oleksandr Kovalchuk's private project?
   - If private, he needs his own Impressum with his full name, a postal address where legal documents can be served (no P.O. box), and a fast means of electronic contact (e-mail). Then change the link target in `tpl.html` (footer `href="https://d-bridge.eu/impressum"`, appears once, plus the `IMP` link inside `privText`).
2. **Optional:** add one sentence to the d-bridge.eu Impressum saying it also covers the pages at `d-bridge-it.github.io`.
3. **US transfer:** check on https://www.dataprivacyframework.gov/list that "GitHub, Inc." is still actively certified. If it is, the following sentence can be added to the privacy notice: "Die Übermittlung erfolgt auf Grundlage des Angemessenheitsbeschlusses zum EU-US Data Privacy Framework (Art. 45 DSGVO)." The current text only says that a transfer is possible.
4. **If the Church gives approval later:** change the disclaimer only with a written confirmation from the Church, and name the reviewing body exactly.
5. **Do not add** analytics, embedded maps or videos, or external fonts or scripts without updating the privacy notice and getting consent (§ 25(1) TDDDG).

## Sources
- LG München I, judgment of 20.01.2022, 3 O 17493/20 (Google Fonts)
- BGH, 20.07.2006, I ZR 228/03 (Anbieterkennzeichnung im Internet)
- § 5 DDG; § 18 MStV; § 25 TDDDG (https://www.gesetze-im-internet.de/ttdsg/__25.html); §§ 22, 23 KUG; Art. 6, 13, 45, 85 GDPR
- DSK, Orientierungshilfe Digitale Dienste: https://datenschutzkonferenz-online.de/media/oh/OH_Digitale_Dienste.pdf
- GitHub Pages docs (IP logging): https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages
- GitHub General Privacy Statement: https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement
- Microsoft list of DPF-covered entities (includes GitHub): https://www.microsoft.com/en-us/privacy/microsoft-data-privacy-framework-covered-entities
- Commons file pages and API extmetadata for the 3 images (links in `tpl.html`)
- CC BY-SA 3.0 / 4.0 legal code: https://creativecommons.org/licenses/by-sa/3.0/legalcode, https://creativecommons.org/licenses/by-sa/4.0/legalcode
- OFL 1.1 texts: https://github.com/google/fonts/tree/main/ofl (lato, sourcesans3, notonaskharabic)
- Owner pages: https://d-bridge.eu/impressum, https://d-bridge.eu/datenschutz
