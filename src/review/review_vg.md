# Review: chapters v and g, plus the Metropolitan's biography (tpl.html)

`check.py vg` reports 0 problems after the fixes. All 50 items were checked in all four languages: facts, numbers and dates are the same in ar, ru, de and en. The only digit differences are German ordinal numerals such as "13." or "5.", which the other languages write out as words.

## 1. Changes made in v.json and g.json

| id | What was wrong | What it is now | Source |
|---|---|---|---|
| v01 | The first sentence (the quiz answer) stated the Theban Legion story as historical fact, although the story is tradition. | Every language now begins with "According to tradition" (nach der Überlieferung / согласно преданию / بحسب التقليد). | https://en.wikipedia.org/wiki/Theban_Legion |
| v02 | "Almost all died" does not match the account of Eucherius: two decimations, then the whole legion is killed. | "According to this account": two decimations, then the whole legion is put to death (all 4 languages). | https://en.wikipedia.org/wiki/Theban_Legion |
| g11 | "Early 1990s" was too vague and partly wrong. The monastery's own chronicle dates the first Coptic contact with Höxter (Dr. Hannas, Essen) to **19 Nov 1990**. | "around 1990" / "um 1990" / «около 1990 года» / «نحو عام 1990م» | https://koptisches-kloster-brenkhausen.de/geschichte-des-klosters/ |
| g16 | "The monastery **shows** a Bible collection …": the Bible exhibition is currently closed for renovation, with reopening planned for 2027. | "houses" / "beherbergt" / «хранятся», plus the sentence "The Bible exhibition is currently closed for renovation" (all 4 languages). | https://koptisches-kloster-brenkhausen.de/bibelausstellung/ (per notes_g) |
| g17 | "More than ten years as a physician in Germany" does not fit: he worked there from 1981 and decided to become a monk in 1991. | "about ten years" / "rund zehn Jahre" / «около десяти лет» / «نحو عشر سنوات» | https://koptisches-kloster-brenkhausen.de/metropolit/ |
| g21 | "In 2025" was imprecise. The consecration date is now verified. | "on 1 June 2025" (Anba Dioscorus/Deuscoros, ordained with 7 other bishops in St Mark's Cathedral, Abbasiya, as bishop of Southern Germany and head of St Antony's monastery, Kröffelbach) | https://www.youm7.com/7006933 ; https://kopten.de/en/church.html |

### Checked and confirmed (no change)
- **g08–g10, g12–g14**: confirmed by the monastery chronicle and by de.wikipedia "Kloster Brenkhausen":
  - Cistercian nuns c. 1240/1245 under Abbot Hermann of Corvey
  - Benedictine nuns from Corvey in 1601
  - three Baroque wings 1710–1746
  - secularisation 1803; cloister used as cattle shed, Gothic wing as distillery
  - NRW takes over in 1970
  - Landtag approval 10 Dec 1993, contract 22 Dec 1993, price 1 DM
  - first liturgy 29 Jan 1994; celebrants Fr Michael, Fr Damian and Abuna Bigol
  - consecration by Tawadros II on 22 Dec 2013, a Sunday (evangelisch.de)
  - St. Johannes Baptist is the Catholic parish church
- **g13**: the evangelisch.de report of 22 Dec 2013 names Bishop Gerhard Feige (Catholic) and OKR Ulrich Möller (Protestant).
- **g16**: the same report confirms the Schmidt-Riedig permanent exhibition opened for the 20th anniversary.
- **g17–g19, g24**: match the official biography (koptisches-kloster-brenkhausen.de/metropolit):
  - 6 Nov 1992, St Bishoy monastery
  - Ain Shams University 1979
  - 1981 US military hospital in Stuttgart; 1982–88 Ludwigsburg; senior physician in Mühlacker from 1988
  - 11 June 1995 in St Mark's Cathedral, General Bishop
  - 1997–2007 deputy chairman of the Ecumenical Council of Berlin-Brandenburg
- **g20**: the monastery chronicle says "two dioceses for Germany founded, February 2013" and "bishops Damian and Michael enthroned, June 2013". This supports "established in 2013".
- **g22/g23**: date confirmed: Sunday, 23 Nov 2025, at the close of the 17-centuries-of-Nicaea celebrations (Sada El-Balad). The other four:
  - Five metropolitans serving in Egypt, Sudan, England, Italy and Germany: matches.
  - Anba Youannes of Assiut was elected Secretary of the Holy Synod in June 2025 (youm7 7012674).
  - The Governor of Assiut and the German ambassador were present (Dostor, El-Watan).
- **g25**: confirmed by the monastery's ZUE page. The barracks belongs to the Coptic Church, the Church made its grounds available, and the refugee church is in the former boiler house (Kesselhaus), 2015.
- **v03–v25**: Synaxarium dates checked:
  - Moses the Black: 24 Paona
  - Mercurius: 25 Hatour
  - Peter I: 29 Hatour
  - Julius of Aqfahs: 22 Tout
  - Victor son of Romanus: 27 Baramouda
  - Sidhom Bishay: 17 Baramhat = 25 March 1844 (19th-century offset)

  Other facts checked: Saint-Maurice abbey 515 under Sigismund; Abraam of Fayoum canonised 1964; Habib Girgis canonised 20 June 2013. No errors found. No "monophysite" wording anywhere.

## 2. Metropolitan biography in tpl.html (`const BIO`): fact-check (tpl.html not edited)

### Problems found
1. **"1993 priestly ordination … in the same year he came to Germany"** (all 4 languages). This is wrong or misleading:
   - He had lived in Germany as a physician since 1981, and as a layman, Dr. Refaat Fahmi, he represented the Copts in the 1991 Brenkhausen talks (monastery chronicle).
   - The official monastery biography says he was **sent back to Germany in 1992**, after his monastic consecration on 6 Nov 1992, as priest and pastor for the Coptic youth.
   - "Priestly ordination 1993" and "came 1993" come only from de.wikipedia. The official page gives no year for the priestly ordination.
   - In katholisch.de (27 Dec 2025) he says himself that he came "more than 40 years ago".
   - **Resolution:** follow the official biography: 1992, "sent back". Drop the year of the priestly ordination.
2. **"23.11.2025: Germany became a Coptic metropolis"**. Sources differ:
   - The official monastery site writes "**Metropolit von Norddeutschland**" and "for the first time the Church appoints a Metropolitan for service in Germany".
   - de.wikipedia and Damian himself in katholisch.de speak of a "Metropolie" in Germany.
   - But the Diocese of Southern Germany (Anba Deuscoros, a bishop) is not under him, so "Germany became a metropolis" suggests too much.
   - **Resolution:** "elevated to Metropolitan: the first Coptic Metropolitan in Germany (Metropolitan of Northern Germany)". m24 already uses exactly this wording, so it is consistent.
3. **Role line "First Metropolitan of the Coptic Orthodox Church in Germany"** could be read as "Metropolitan of all Germany". Proposed: "Metropolitan of Northern Germany · first Coptic Orthodox Metropolitan in Germany".
4. **"June 1995"** can be made more precise: **11 June 1995, St Mark's Cathedral, Cairo** (official biography).
5. **RU "хиротония во генерального епископа"** is grammatically odd. Proposed: «хиротонисан в генерального епископа для Германии».
6. **"16.06.2013 / 29.06.2013"** come only from de.wikipedia. The monastery confirms only "June 2013, enthronement". Not contradicted, so they can stay, but they are on the list to confirm (section 4).
7. **Not a problem:** birth on 15 Mar 1955 in Cairo, birth name, studies 1979, career dates and 22 Dec 1993 all match the official page. The kicker "Since November 2025" is fine.

### Proposed replacement for `BIO` (copy as is)

```js
const BIO={
 name:{de:"Metropolit Anba Damian",en:"Metropolitan Anba Damian",ru:"Митрополит Анба Дамиан",ar:"نيافة المطران الأنبا دميان"},
 role:{de:"Metropolit von Norddeutschland · erster koptisch-orthodoxer Metropolit in Deutschland · Kloster Brenkhausen, Höxter",en:"Metropolitan of Northern Germany · first Coptic Orthodox Metropolitan in Germany · Brenkhausen Monastery, Höxter",ru:"Митрополит Северной Германии · первый коптский православный митрополит в Германии · монастырь Бренкхаузен, Хёкстер",ar:"مطران شمال ألمانيا · أول مطران قبطي أرثوذكسي في ألمانيا · دير برينكهاوزن، هوكستر"},
 text:{
 de:`<p>Geboren am 15. März 1955 in Kairo als Refaat Ramzi Mikhail Fahmi, wuchs er in einer koptisch-orthodoxen Familie auf. Nach dem Medizinstudium an der Ain-Schams-Universität in Kairo (1979) arbeitete er in Deutschland als Arzt: ab 1981 in Stuttgart, 1982–1988 Facharztausbildung in Radiologie, Strahlentherapie und Nuklearmedizin in Ludwigsburg, danach Oberarzt für Radiologie in Mühlacker.</p><ul><li><b>6.11.1992</b> Mönchsweihe im Kloster des heiligen Bischoy (Wadi El-Natrun) durch Papst Schenuda III.; danach sandte ihn der Papst als Priester und Seelsorger für die koptische Jugend nach Deutschland zurück.</li><li><b>22.12.1993</b> übernahm er die Klosterruine in Höxter-Brenkhausen und baute sie zum Kloster der Heiligen Jungfrau Maria und des Heiligen Mauritius wieder auf.</li><li><b>11.06.1995</b> Weihe zum Generalbischof für Deutschland durch Papst Schenuda III. in der Markuskathedrale in Kairo.</li><li><b>16.06.2013</b> erhob ihn Papst Tawadros II. zum Bischof der Diözese Norddeutschland (Inthronisation in Höxter am 29.06.2013).</li><li><b>23.11.2025</b> erhob ihn Papst Tawadros II. in der Markuskathedrale in Kairo zum Metropoliten – er ist der erste koptische Metropolit in Deutschland.</li></ul><p>Er ist seit Jahrzehnten in der Ökumene engagiert und eine bekannte Stimme der Christen des Orients in Deutschland.</p>`,
 en:`<p>Born on 15 March 1955 in Cairo as Refaat Ramzi Mikhail Fahmi, he grew up in a Coptic Orthodox family. After studying medicine at Ain Shams University in Cairo (1979) he worked as a physician in Germany: from 1981 in Stuttgart, 1982–1988 specialist training in radiology, radiotherapy and nuclear medicine in Ludwigsburg, then senior physician in radiology in Mühlacker.</p><ul><li><b>6 Nov 1992</b> monastic consecration at the Monastery of Saint Bishoy (Wadi El-Natrun) by Pope Shenouda III; the Pope then sent him back to Germany as a priest and pastor for the Coptic youth.</li><li><b>22 Dec 1993</b> he took over the monastery ruin in Höxter-Brenkhausen and rebuilt it as the Monastery of the Holy Virgin Mary and St Maurice.</li><li><b>11 June 1995</b> consecrated General Bishop for Germany by Pope Shenouda III in St Mark's Cathedral, Cairo.</li><li><b>16 June 2013</b> Pope Tawadros II made him Bishop of the Diocese of Northern Germany (enthroned in Höxter on 29 June 2013).</li><li><b>23 Nov 2025</b> Pope Tawadros II elevated him to Metropolitan in St Mark's Cathedral, Cairo – the first Coptic Metropolitan in Germany.</li></ul><p>For decades he has been active in ecumenical dialogue and is a well-known voice of Eastern Christians in Germany.</p>`,
 ru:`<p>Родился 15 марта 1955 года в Каире (мирское имя — Рифаат Рамзи Михаил Фахми) в коптской православной семье. Окончил медицинский факультет университета Айн-Шамс в Каире (1979) и работал врачом в Германии: с 1981 года в Штутгарте, в 1982–1988 годах проходил специализацию по радиологии, лучевой терапии и ядерной медицине в Людвигсбурге, затем был старшим врачом-радиологом в Мюлаккере.</p><ul><li><b>6.11.1992</b> — монашеский постриг в монастыре святого Бишоя (Вади-эн-Натрун) от Папы Шенуды III; затем Папа направил его обратно в Германию священником и пастырем коптской молодёжи.</li><li><b>22.12.1993</b> принял руины монастыря в Хёкстер-Бренкхаузене и восстановил его как монастырь Пресвятой Девы Марии и святого Маврикия.</li><li><b>11.06.1995</b> — хиротонисан Папой Шенудой III в генерального епископа для Германии в соборе святого Марка в Каире.</li><li><b>16.06.2013</b> Папа Тавадрос II поставил его епископом епархии Северной Германии (интронизация в Хёкстере 29.06.2013).</li><li><b>23.11.2025</b> Папа Тавадрос II возвёл его в сан митрополита в соборе святого Марка в Каире — он первый коптский митрополит в Германии.</li></ul><p>Десятилетиями участвует в экуменическом диалоге и известен в Германии как голос христиан Востока.</p>`,
 ar:`<p>وُلد في القاهرة في 15 مارس 1955 باسم رفعت رمزي ميخائيل فهمي، ونشأ في أسرة قبطية أرثوذكسية. بعد دراسة الطب في جامعة عين شمس بالقاهرة (1979) عمل طبيبًا في ألمانيا: منذ 1981 في شتوتغارت، ثم تخصص في الأشعة والعلاج الإشعاعي والطب النووي في لودفيغسبورغ (1982–1988)، ثم عمل كبير أطباء الأشعة في موهلاكر.</p><ul><li><b>6 نوفمبر 1992</b> رُسم راهبًا في دير القديس الأنبا بيشوي بوادي النطرون بيد قداسة البابا شنوده الثالث، ثم أرسله قداسته إلى ألمانيا من جديد كاهنًا وراعيًا للشباب القبطي.</li><li><b>22 ديسمبر 1993</b> تسلّم أطلال الدير في برينكهاوزن بمدينة هوكستر وأعاد بناءه ديرًا للسيدة العذراء مريم والقديس موريس.</li><li><b>11 يونيو 1995</b> سامه قداسة البابا شنوده الثالث أسقفًا عامًا لألمانيا في الكاتدرائية المرقسية بالقاهرة.</li><li><b>16 يونيو 2013</b> جعله قداسة البابا تواضروس الثاني أسقفًا لإيبارشية شمال ألمانيا (وجرى تجليسه في هوكستر في 29 يونيو 2013).</li><li><b>23 نوفمبر 2025</b> رقّاه قداسة البابا تواضروس الثاني إلى رتبة مطران في الكاتدرائية المرقسية بالقاهرة، فصار أول مطران قبطي في ألمانيا.</li></ul><p>يعمل منذ عقود في الحوار المسكوني، وهو صوت معروف لمسيحيي الشرق في ألمانيا.</p>`}
};
```

### Photo captions and attributions (all checked on Commons)
| Image | Author | Licence | Verdict |
|---|---|---|---|
| Anba_Damian,_Bischof_der_Koptischen_Kirche_in_Deutschland.jpg | Wittwulf ("own work"), uploaded 2010 | CC BY-SA 3.0 (or GFDL; uploader's choice) | Caption correct |
| Damian_10cm.jpg | Cwindusks, 2 Oct 2008 | multi-licence, CC BY-SA 3.0 is one option | Caption correct; low resolution (217×283) |
| Höxter_-_2017-04-17_-_Kloster_Brenkhausen_(23).jpg (hero) | Tsungam, 17 Apr 2017 | CC BY-SA 4.0 | Caption correct; URL works (HTTP 200) |

Recommendations (optional, not errors):
- Both portraits date from 2008–2010 and show him as General Bishop. A note "(2008)" / "(um 2010)" would avoid the impression that they are current.
- Link "CC BY-SA 3.0/4.0" to the licence pages (creativecommons.org/licenses/by-sa/3.0/ and /4.0/), as the CC licences require a licence reference (URI). The current captions name the licence but do not link it.
- The best option is to ask Anba Damian or the monastery for a current official photo and permission to use it.

## 3. The named conflicts: resolution
- **1992 vs 1993 (coming to Germany):** official monastery biography: sent (back) in **1992**. He had lived there since 1981 anyway. The BIO should say 1992, "sent back" (see proposal above). g17 already says "sent him back" without a year, which is consistent.
- **"Germany became a metropolis" vs "Metropolit von Norddeutschland":** use "first Coptic Metropolitan in Germany" plus "Metropolitan of Northern Germany" (proposal above). g22, g23 and m24 already avoid the "metropolis" formula and agree with the proposed BIO.
- **g vs m24 vs BIO:** g17, g18, g19, g22 and m24 agree with the official biography: 1995 General Bishop, 2013 Northern Germany, 23 Nov 2025 Metropolitan, St Mark's Cathedral. The only deviations were in the BIO (1993 arrival, "June 1995" without the day, "Germany became a metropolis"), and the proposal above fixes them.

## 4. Open points only the Church can confirm (to ask Anba Damian)
1. **Priestly ordination:** In which year, and where, were you ordained priest: 1992 or 1993? (de.wikipedia says 1993; the official site gives no year.)
2. **Official title since 23 Nov 2025:** "Metropolit von Norddeutschland" or "Metropolit der Koptisch-Orthodoxen Kirche in Deutschland"? Is the Diocese of Southern Germany part of a "Metropolie"?
3. **2013 dates:** Appointment on 16 June 2013 and enthronement in Höxter on 29 June 2013: correct?
4. **St Maurice (g15):** Why was the monastery dedicated to St Maurice? The answer gives the bridge Egypt–Germany through the Theban Legion as the reason; this is our interpretation.
5. **g11:** Is the story of the TV report, Dr Samir Hanna and Fr Michael's words "a house of prayer should remain a house of prayer" correct? (Single source: the 2007 dissertation.)
6. **g04/g05:** Kröffelbach opened at Pentecost 1980, and the 1990 Kröffelbach church is "the first church in Coptic style in Europe": correct?
7. **Name forms:** Should the bishop of Southern Germany be written "Deuscoros" (as kopten.de does) or "Dioscorus" in English? In Russian, «Диоскор»?
8. **v03, v20:** Coptic commemoration days of St Maurice (25 Tout?) and St Catherine: these are not in the standard Synaxarium, so they were left out.
