import csv, json, re, sys, pathlib

P = pathlib.Path("files/Telangana_LC_Finder.html")
h = P.read_text(encoding="utf-8")
orig = h

# ---------- 1. build CALLS from the log ----------
LABEL2KEY = {
    "Wrong number or wrong office": "wrong",
    "Office could not confirm the committee": "unconfirmed",
    "Rang, no answer": "noanswer",
    "Reached — the office confirmed the committee": "answered",
}
rows = list(csv.DictReader(open("files/POSH-Pulse_Contact_Test_Log.csv", encoding="utf-8-sig")))
calls = {}
for r in rows:
    d = r["District"].strip()
    k = LABEL2KEY[r["Outcome label"].strip()]
    if calls.get(d) == "answered":
        continue
    calls[d] = k
print("districts with a call:", len(calls))

# ---------- 2. CALLS constant + helper ----------
if "const CALLS =" not in h:
    anchor = 'const REACHED = ["answered", "email reply"];'
    assert h.count(anchor) == 1
    payload = "const CALL_DATE = \"1.12.2026\";\n/* What each published number did when it was telephoned, 1 December 2026.\n   Taken from POSH-Pulse_Contact_Test_Log.csv; one entry per district. */\nconst CALLS = " + json.dumps(calls, ensure_ascii=False) + ";"
    h = h.replace(anchor, anchor + "\n" + payload)

    helper = '''
function officialCall(d) {
  const c = CALLS[d.district];
  if (!c) return '<span class="pending">' + t("call.none") + '</span>';
  const cls = c === "answered" ? "verified" : "pending";
  return '<span class="' + cls + '">' + CALL_DATE + ' &middot; ' + t("call." + c) + '</span>';
}
'''
    a2 = "function card(d) {"
    assert h.count(a2) == 1
    h = h.replace(a2, helper.strip("\n") + "\n\n" + a2)
else:
    print("CALLS already present")

# ---------- 3. card row ----------
old = """        '<dt>' + t("card.checked") + '</dt><dd>' + (vd ? '<span class="verified">' + vd + '</span>' : la ? la + ' <span class="pending">' + t("log.outcome") + ': ' + t("out." + (log.filter(function (e) { return e.district === d.district && e.date === la; })[0] || {}).outcome) + '</span>' : '25.11.2026 <span class="pending">' + t("card.notcalled") + '</span>') + '</dd>' +"""
new = """        '<dt>' + t("card.checked") + '</dt><dd>' + officialCall(d) + (vd ? ' <span class="verified">&middot; ' + t("card.reached").replace("{d}", vd) + '</span>' : '') + '</dd>' +"""
assert h.count(old) == 1, h.count(old)
h = h.replace(old, new)

# ---------- 4. i18n: call outcomes + stat pill ----------
def add_after(src, needle, extra):
    assert src.count(needle) == 1, (needle[:40], src.count(needle))
    return src.replace(needle, needle + extra)

h = add_after(h, '"card.notcalled": "— published, not telephoned",',
    ' "call.none": "not called yet", "call.wrong": "no connection, or the office said POSH is not its desk", "call.unconfirmed": "the office had never heard of the committee", "call.noanswer": "rang, nobody picked up", "call.answered": "the office confirmed the committee exists",')
h = add_after(h, '"card.notcalled": "— ప్రచురితం, ఫోన్ చేసి పరీక్షించినది కాదు",',
    ' "call.none": "ఇంకా కాల్ చేయలేదు", "call.wrong": "కనెక్షన్ కాలేదు, లేదా ఇది తమ విభాగం కాదని కార్యాలయం చెప్పింది", "call.unconfirmed": "కార్యాలయానికి కమిటీ గురించి తెలియదు", "call.noanswer": "రింగ్ అయింది, ఎవరూ ఎత్తలేదు", "call.answered": "కమిటీ ఉన్నట్టు కార్యాలయం నిర్ధారించింది",')
h = add_after(h, '"card.notcalled": "— प्रकाशित, फ़ोन से जाँचा नहीं",',
    ' "call.none": "अभी कॉल नहीं किया", "call.wrong": "कनेक्शन नहीं हुआ, या दफ़्तर ने कहा यह उनका विभाग नहीं है", "call.unconfirmed": "दफ़्तर को समिति की जानकारी नहीं थी", "call.noanswer": "घंटी बजी, किसी ने नहीं उठाया", "call.answered": "दफ़्तर ने समिति होने की पुष्टि की",')

for old_pill, new_pill in [
    ('"pill.checked": "Official numbers checked 25 Nov 2026"',
     '"pill.checked": "33 calls &middot; 32 of 33 districts &middot; 1 December 2026"'),
    ('"pill.checked": "అధికారిక నంబర్లు 25 నవంబర్ 2026న తనిఖీ"',
     '"pill.checked": "33 కాల్స్ &middot; 33లో 32 జిల్లాలు &middot; 1 డిసెంబర్ 2026"'),
    ('"pill.checked": "सरकारी नंबर 25 नवंबर 2026 को जाँचे गए"',
     '"pill.checked": "33 कॉल &middot; 33 में से 32 ज़िले &middot; 1 दिसंबर 2026"'),
]:
    assert h.count(old_pill) == 1, old_pill[:30]
    h = h.replace(old_pill, new_pill)

# ---------- 5. CSS ----------
if ".starthere{" not in h:
    css_anchor = "  @media (max-width:720px){ .tested{padding:0 16px} .logbox .row{grid-template-columns:1fr} }"
    assert h.count(css_anchor) == 1
    css = css_anchor + """

  /* ---------- start here: the routes that work ---------- */
  .starthere{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);
    box-shadow:var(--shadow-sm);padding:22px 26px;margin:0 0 22px}
  .starthere h2{font-family:var(--serif);font-size:1.32rem;margin:2px 0 12px;letter-spacing:-.015em}
  .starthere ol{margin:0;padding-left:22px}
  .starthere li{margin:0 0 11px;font-size:.94rem;line-height:1.6;color:var(--ink2)}
  .starthere li b{color:var(--ink)}
  .starthere li:last-child{margin-bottom:0}
  .starthere .gnote{margin:14px 0 0}
  @media (max-width:720px){ .starthere{padding:18px 16px} }"""
    h = h.replace(css_anchor, css)

# ---------- 6. start-here section ----------
EN = """  <section class="starthere" id="starthere">
    <p class="gkicker en">If you need help now</p>
    <p class="gkicker te">మీకు ఇప్పుడే సహాయం కావాలంటే</p>
    <p class="gkicker hi">अगर आपको अभी मदद चाहिए</p>
    <h2 class="en">Start here &mdash; the routes that work when the phone does not</h2>
    <h2 class="te">ఇక్కడ నుంచి మొదలుపెట్టండి &mdash; ఫోన్ కలవనప్పుడు పనిచేసే మార్గాలు</h2>
    <h2 class="hi">यहाँ से शुरू करें &mdash; जब फ़ोन न लगे तो काम आने वाले रास्ते</h2>
    <div class="en"><ol>
      <li><b>Helpline 181</b> &mdash; the Telangana Women Helpline. 24 hours, free, and it does not depend on any number on this page.</li>
      <li><b>Your district's DLSA</b> (District Legal Services Authority) &mdash; free legal aid and a lawyer for anyone who cannot pay.</li>
      <li><b>Write, do not only call.</b> Every district card carries the Collector's <code>@telangana.gov.in</code> address. An email keeps a date and a copy; a phone call does not.</li>
      <li><b>Ask at the Collectorate for the WCD&amp;SC wing.</b> The Local Committee is serviced from the District Welfare Officer's office, not from the general enquiry desk. In Rangareddy the officer told us to come to Room 6, the WCD wing, and said there is no number to connect to it.</li>
      <li><b>No answer at all?</b> File an RTI request with the Collectorate's Public Information Officer for the Local Committee's contact details. The department must reply within 30 days.</li>
    </ol>
    <p class="gnote">This is not a complaint line. It records what each district published, and what happened when those published numbers were telephoned on 1 December 2026.</p></div>
    <div class="te"><ol>
      <li><b>హెల్ప్‌లైన్ 181</b> &mdash; తెలంగాణ మహిళా హెల్ప్‌లైన్. 24 గంటలు, ఉచితం; ఈ పేజీలోని ఏ నంబర్‌పైనా ఆధారపడదు.</li>
      <li><b>మీ జిల్లా DLSA</b> (జిల్లా న్యాయ సేవల ప్రాధికార సంస్థ) &mdash; చెల్లించలేని వారికి ఉచిత న్యాయ సహాయం, న్యాయవాది.</li>
      <li><b>ఫోన్ మాత్రమే కాదు, రాయండి.</b> ప్రతి జిల్లా కార్డులో కలెక్టర్ <code>@telangana.gov.in</code> చిరునామా ఉంటుంది. ఇమెయిల్‌లో తేదీ, నకలు ఉంటాయి; ఫోన్ కాల్‌లో ఉండవు.</li>
      <li><b>కలెక్టరేట్‌లో WCD&amp;SC విభాగాన్ని అడగండి.</b> స్థానిక కమిటీ పని జిల్లా సంక్షేమ అధికారి (DWO) కార్యాలయం నుంచి జరుగుతుంది, సాధారణ సమాచార డెస్క్ నుంచి కాదు. రంగారెడ్డిలో అధికారి మమ్మల్ని రూమ్ నం. 6, WCD విభాగానికి రమ్మన్నారు; దానికి కనెక్ట్ అయ్యే నంబర్ లేదని కూడా చెప్పారు.</li>
      <li><b>ఏ జవాబూ లేదా?</b> స్థానిక కమిటీ సంప్రదింపు వివరాల కోసం కలెక్టరేట్ ప్రజా సమాచార అధికారికి RTI దరఖాస్తు ఇవ్వండి. 30 రోజుల్లోగా జవాబు ఇవ్వాలి.</li>
    </ol>
    <p class="gnote">ఇది ఫిర్యాదు లైన్ కాదు. ప్రతి జిల్లా ప్రచురించినది, మరియు 1 డిసెంబర్ 2026న ఆ నంబర్లకు ఫోన్ చేసినప్పుడు జరిగినది &mdash; అంతే.</p></div>
    <div class="hi"><ol>
      <li><b>हेल्पलाइन 181</b> &mdash; तेलंगाना महिला हेल्पलाइन। 24 घंटे, मुफ़्त, और यह इस पेज के किसी नंबर पर निर्भर नहीं है।</li>
      <li><b>आपके ज़िले का DLSA</b> (ज़िला विधिक सेवा प्राधिकरण) &mdash; जो फ़ीस नहीं दे सकते उनके लिए मुफ़्त कानूनी सहायता और वकील।</li>
      <li><b>सिर्फ़ फ़ोन नहीं, लिखें भी।</b> हर ज़िले के कार्ड पर कलेक्टर का <code>@telangana.gov.in</code> पता है। ईमेल में तारीख़ और प्रति रहती है; फ़ोन कॉल में नहीं।</li>
      <li><b>कलेक्ट्रेट में WCD&amp;SC शाखा के लिए पूछें।</b> स्थानीय समिति का काम ज़िला कल्याण अधिकारी (DWO) के दफ़्तर से चलता है, आम पूछताछ डेस्क से नहीं। रंगारेड्डी में अधिकारी ने हमें कमरा नं. 6, WCD शाखा आने को कहा, और कहा कि उससे जोड़ने का कोई नंबर नहीं है।</li>
      <li><b>कोई जवाब नहीं?</b> स्थानीय समिति के संपर्क विवरण के लिए कलेक्ट्रेट के लोक सूचना अधिकारी को RTI आवेदन दें। 30 दिन में जवाब देना ज़रूरी है।</li>
    </ol>
    <p class="gnote">यह शिकायत लाइन नहीं है। यह दर्ज है कि हर ज़िले ने क्या प्रकाशित किया, और 1 दिसंबर 2026 को उन नंबरों पर फ़ोन करने पर क्या हुआ।</p></div>
  </section>

"""
if 'id="starthere"' not in h:
    anchor = "  <main id=\"list\"></main>"
    assert h.count(anchor) == 1
    h = h.replace(anchor, EN + anchor)

# ---------- 7. tested panel: replace first-calls narrative ----------
NEW = {
"en": """<p><span class="tag">Calls &middot; 1 December 2026</span></p>
        <p><strong>32 of the 33 Collectorates were telephoned on 1 December 2026, and the result sits on every district card.</strong> In 22 districts the line did not connect, or the office said the POSH committee was not its desk. In six the phone was answered but nobody there had heard of the Local Committee. Four rang unanswered. In one &mdash; Bhadradri Kothagudem &mdash; a second call confirmed that the committee exists. Rajanna Sircilla was not called.</p>
        <p>That is why every number here is labelled <em>published</em>: it is the number the district itself published, and telephoning it is the only way to learn what it does. This page does not claim that these numbers reach a Local Committee.</p>
        <p><strong>What is not tested:</strong> this page has not been opened on a phone or sent to a real printer, and the addresses have not been visited. A contact test you record yourself stays in your own browser and is shown as your entry, not as ours.</p>
      """,
"te": """<p><span class="tag">కాల్స్ &middot; 1 డిసెంబర్ 2026</span></p>
        <p><strong>1 డిసెంబర్ 2026న 33 కలెక్టరేట్లలో 32కు ఫోన్ చేశాం; ఫలితం ప్రతి జిల్లా కార్డులో ఉంది.</strong> 22 జిల్లాల్లో లైన్ కలవలేదు, లేదా ఇది తమ విభాగం కాదని కార్యాలయం చెప్పింది. ఆరు జిల్లాల్లో ఫోన్ ఎత్తారు కానీ స్థానిక కమిటీ గురించి వారికి తెలియదు. నాలుగు చోట్ల రింగ్ అయింది, ఎవరూ ఎత్తలేదు. ఒక జిల్లాలో &mdash; భద్రాద్రి కొత్తగూడెం &mdash; రెండో కాల్‌లో కమిటీ ఉన్నట్టు నిర్ధారణ అయింది. రాజన్న సిరిసిల్లకు కాల్ చేయలేదు.</p>
        <p>అందుకే ఇక్కడ ప్రతి నంబర్ <em>ప్రచురితం</em> అని ఉంది: అది జిల్లా తనే ప్రచురించిన నంబర్; దానికి ఫోన్ చేస్తేనే అది ఏమి చేస్తుందో తెలుస్తుంది. ఈ నంబర్లు స్థానిక కమిటీకి చేరుతాయని ఈ పేజీ చెప్పదు.</p>
        <p><strong>పరీక్షించనిది:</strong> ఈ పేజీని ఇంకా ఫోన్‌లో తెరిచి చూడలేదు, నిజమైన ప్రింటర్‌కు పంపలేదు, చిరునామాలకు వెళ్లి చూడలేదు. మీరు స్వయంగా నమోదు చేసే సంప్రదింపు పరీక్ష మీ బ్రౌజర్‌లోనే ఉంటుంది, మా నమోదుగా కాదు.</p>
      """,
"hi": """<p><span class="tag">कॉल &middot; 1 दिसंबर 2026</span></p>
        <p><strong>1 दिसंबर 2026 को 33 कलेक्ट्रेट में से 32 को फ़ोन किया गया, और नतीजा हर ज़िले के कार्ड पर है।</strong> 22 ज़िलों में लाइन नहीं जुड़ी, या दफ़्तर ने कहा कि POSH समिति उनका विभाग नहीं है। छह ज़िलों में फ़ोन उठा, पर वहाँ किसी को स्थानीय समिति की जानकारी नहीं थी। चार जगह घंटी बजी, कोई नहीं उठा। एक ज़िले में &mdash; भद्राद्री कोठागुडेम &mdash; दूसरी कॉल पर समिति होने की पुष्टि हुई। राजन्ना सिरसिल्ला को कॉल नहीं किया गया।</p>
        <p>इसीलिए यहाँ हर नंबर <em>प्रकाशित</em> लिखा है: यह वही नंबर है जो ज़िले ने ख़ुद प्रकाशित किया, और फ़ोन करने पर ही पता चलता है कि वह क्या करता है। यह पेज यह दावा नहीं करता कि ये नंबर स्थानीय समिति तक पहुँचाते हैं।</p>
        <p><strong>जो नहीं जाँचा गया:</strong> यह पेज अभी किसी फ़ोन पर नहीं खोला गया, किसी असली प्रिंटर पर नहीं भेजा गया, और पतों पर जाकर नहीं देखा गया। आप जो संपर्क जाँच ख़ुद दर्ज करते हैं वह आपके ब्राउज़र में रहती है, हमारी नहीं बनती।</p>
      """,
}
START = {
    "en": '<p><span class="tag">First calls &middot; 1 December 2026</span></p>',
    "te": '<p><span class="tag">మొదటి కాల్స్ &middot; 1 డిసెంబర్ 2026</span></p>',
    "hi": '<p><span class="tag">पहली कॉल &middot; 1 दिसंबर 2026</span></p>',
}
if "Calls &middot; 1 December 2026" not in h:
    for lang in ("en", "te", "hi"):
        i = h.find(START[lang])
        assert i > 0, lang
        j = h.find("</div>", i)
        assert j > i, lang
        h = h[:i] + NEW[lang] + h[j:]
else:
    print("tested panel already updated")

# ---------- 8. footer sentence ----------
old_f = "These are published numbers, not tested ones.</p>"
new_f = "All 33 were telephoned on 1 December 2026; what each one did is on its district card.</p>"
if old_f in h:
    h = h.replace(old_f, new_f)

P.write_text(h, encoding="utf-8")
print("bytes before/after:", len(orig), len(h))
