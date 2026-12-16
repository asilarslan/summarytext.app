# Content for summarytext.app (content/home_<lang>.py → HOME, content/pages_<lang>.py → PAGES)

App: **Text Summary** — iOS only (App Store id6737719503, iPhone + iPad, iOS 17.5+), app UI in English.
Facts you may use (store listing + real screenshots only):
- Paste or type text in the "Text Summary" screen (live character counter; buttons "Copy", "Paste", "Clear"), tap
  "Summarize text".
- "Summary Result" shows three parts: "Summary" (a short paragraph), "Highlight" (the single most important point) and
  "Keywords" (a few key terms). Buttons under the result: share, read aloud (speaker icon), copy.
- "Summary Records" tab keeps your past summaries with date, so you can open them again. "Settings" tab.
- AI-powered. Works for articles, reports, study material, any long text. Ideal for students and professionals.
- Premium: weekly subscription that unlocks all Premium features. Free download.
DO NOT claim: ratings, user counts, accuracy %, prices, Android/Mac/web app, PDF/file/photo/URL/YouTube import, OCR,
offline use, specific summary lengths or modes, number of supported languages, translation. The site's own browser tools
(below) are separate from the app — say so honestly (the web tool picks key sentences; the app writes a new AI summary).
Writing advice is general knowledge; be accurate. AI summaries can miss nuance — tell readers to check important facts,
numbers and quotes against the original, and to follow their school's rules on AI and citation.

## home_<lang>.py — HOME dict with EXACTLY these keys
name, locale, badge (en English en_US en-us; de Deutsch de_DE de-de; es Español es_ES es-es; fr Français fr_FR fr-fr;
tr Türkçe tr_TR tr-tr; pt Português pt_BR pt-br; it Italiano it_IT it-it; ja 日本語 ja_JP ja-jp),
hubs {k1, k2, k3, t1, t2} (paths below), title (<=65), desc (140-160),
nav {k1 "What to summarize", k2 "Who it's for", k3 "Guides", t1 "Free summarizer", get "Get the app"},
eyebrow, h1, sub, compat (e.g. "Free on iPhone & iPad · iOS 17.5+ · Premium weekly plan"; non-English adds localized
" · app in English"), qr ("Scan to get the app"),
ex_h2, ex_lead, ex = [(6, "Education essay"), (2, "Lorem Ipsum history"), (3, "Summary Records")] — screenshot number +
short caption (localize caption), k1_h2, k1_lead, k2_h2, k2_lead, k3_h2, tools_h2, t1_h2, t1_p, t1_btn, t2_h2, t2_p,
t2_btn, how_h2, steps (3 tuples (title, text)), features_h2, features (6 tuples: Summary, Highlight, Keywords, read aloud
& share, Summary Records, fast & simple), shots_alt (3 strings for screenshots 6, 2, 3: a result for an education essay
with Summary/Highlight/Keywords; a result for the Lorem Ipsum text; the Summary Records list),
faq_h2, faq (6-8 tuples), cta_h2, cta_p, footer_app, footer_k1, footer_more, footer_legal, privacy, support,
copyright ("Text Summary"), sticky ("Summarize with the app"), home, related, updated, inline_cta, back,
example ("Real screen from the Text Summary app"),
hub {k1, k2, k3 → (title, desc, h1, intro)},
t1 (free online summarizer, extractive, runs in the browser, nothing uploaded) {title, desc, h1, intro, placeholder,
  sample (a ~250-word neutral sample text about a general topic, e.g. why sleep matters, written fresh — no quotes),
  sample_btn ("Try a sample text"), length ("Summary length"), short ("Short"), medium ("Medium"), long ("Long"),
  btn ("Summarize"), clear ("Clear"), copy ("Copy"), copied ("Copied"), result ("Key sentences"), keywords ("Keywords"),
  stats ("{n} of {total} sentences · {pct}% of the original"), empty ("Paste at least 3 sentences."),
  note (one sentence: this tool picks the most important existing sentences; the app writes a new AI summary with a
  Highlight and Keywords), body (400-550 words: how extractive summarizing works, when it is enough, when you want an AI
  rewrite, tips), faq (4)},
t2 (word & character counter + reading time) {title, desc, h1, intro, placeholder, words, chars, chars_ns ("Characters
  (no spaces)"), sentences, paragraphs, reading ("Reading time"), speaking ("Speaking time"), minutes ("min"),
  seconds ("sec"), note (one sentence: reading ~238 words/min, speaking ~150 words/min, averages), body (350-450 words:
  typical lengths — tweet 280 chars, meta description ~155 chars, abstract 150-250 words, essay summaries ~10-25% of the
  original; reading speed averages), faq (3)},
disclaimer (summaries are aids; check facts against the original; follow academic integrity rules), not_found (title, text).

## pages_<lang>.py
dict(key="article", kind="k1", lang="en", path="/summarize/article/", emoji="📰",
     title, desc, h1, intro (2 sentences),
     body="""HTML 500-700 words: <h2>, <h3>, <p>, <ul>/<ol>/<li>, <b>; optional <ol class="checks">,
             <div class="table-scroll"><table>…</table></div> and one <div class="example"><b>Example</b><p>…</p></div>
             (a short invented sample passage + its 1-2 sentence summary; original wording, no real copyrighted text).
             Practical how-to, structure, what to keep/cut, length, common mistakes. Mention the app 1-2 times naturally
             (paste → Summary, Highlight, Keywords).""",
     faq=[3-4 tuples], related=[3 valid keys])

Keys (all 26, this order; emoji in brackets):
k1 what to summarize: article 📰, research-paper 🔬, book-chapter 📖, essay ✍️, news-story 🗞️, email 📧,
   meeting-notes 🗒️, report 📊, lecture-notes 🎓, terms-and-conditions 📜 (general reading tips, not legal advice)
k2 who it's for: students 🎒, researchers 🧪, professionals 💼, writers 🖋️, teachers 🍎, language-learners 🌍
k3 guides: how-to-write-a-summary 🧭, summary-vs-paraphrase 🔁, how-long-should-a-summary-be 📏,
   extractive-vs-abstractive 🤖, how-to-find-keywords 🔑, how-to-write-an-abstract 🧾, tldr-meaning 💬,
   note-taking-methods 📝, check-ai-summaries ✅, summarize-without-plagiarism 🛡️

Paths: EN hubs /summarize/ /who-its-for/ /guides/ tools /summarizer/ /word-counter/
 DE /de/zusammenfassen/ /de/fuer-wen/ /de/ratgeber/ /de/text-zusammenfassen/ /de/woerter-zaehlen/
 ES /es/resumir/ /es/para-quien/ /es/guias/ /es/resumidor-de-textos/ /es/contador-de-palabras/
 FR /fr/resumer/ /fr/pour-qui/ /fr/guides/ /fr/resumer-un-texte/ /fr/compteur-de-mots/
 TR /tr/ozetle/ /tr/kimler-icin/ /tr/rehber/ /tr/metin-ozetleme/ /tr/kelime-sayaci/
 PT /pt/resumir/ /pt/para-quem/ /pt/guias/ /pt/resumir-texto/ /pt/contador-de-palavras/
 IT /it/riassumere/ /it/per-chi/ /it/guide/ /it/riassunto-testo/ /it/conta-parole/
 JA /ja/summarize/ /ja/who/ /ja/guides/ /ja/summarizer/ /ja/word-counter/
 pages: <hub><localized-ascii-slug>/
Lengths: title <= 65 (ja <= 35), desc 140-160 (ja 60-110).
Verify: python3 -c "import sys;sys.path.insert(0,'/Users/asilarslan/summarytext');from content.home_XX import HOME;from content.pages_XX import PAGES;print(len(PAGES))"
