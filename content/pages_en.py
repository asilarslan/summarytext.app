# -*- coding: utf-8 -*-
"""English content pages for summarytext.app (26 pages: k1, k2, k3)."""

PAGES = []

# ---------------------------------------------------------------- k1: what to summarize
PAGES += [
dict(key="article", kind="k1", lang="en", path="/summarize/article/", emoji="\U0001F4F0",
     title="How to Summarize an Article: Step-by-Step Guide",
     desc="Learn how to summarize an article in five steps: find the thesis, map the key points, cut examples and write a short, accurate summary in your own words.",
     h1="How to summarize an article",
     intro="A good article summary tells someone what the piece argues and why, in a fraction of the words. Here is a reliable method that works for magazine features, blog posts, opinion pieces and online explainers.",
     body="""<h2>Start by reading for the big picture</h2>
<p>Read the article once from start to finish without taking notes. Your only goal on the first pass is to answer one question: <b>what is the author trying to tell me?</b> Headlines and subheadings help, but they are written to attract clicks, so do not assume the headline is the thesis. Look for the sentence, usually in the first few paragraphs or the conclusion, where the writer states the main point directly.</p>
<h2>A five-step method</h2>
<ol class="checks">
<li><b>Identify the thesis.</b> Write it down in one sentence, in your own words.</li>
<li><b>Map the supporting points.</b> For each section or group of paragraphs, note the single idea it adds. Most articles have three to five.</li>
<li><b>Separate claims from evidence.</b> Statistics, quotes and stories support a point; the point itself is what belongs in your summary.</li>
<li><b>Note the conclusion.</b> Does the author recommend something, predict something or leave an open question?</li>
<li><b>Write and trim.</b> Combine the thesis, the supporting points and the conclusion into a paragraph, then cut every word that does not add meaning.</li>
</ol>
<h2>What to keep and what to cut</h2>
<div class="table-scroll"><table>
<tr><th>Keep</th><th>Cut</th></tr>
<tr><td>The main argument or finding</td><td>Anecdotes and opening hooks</td></tr>
<tr><td>Key reasons and the most important evidence</td><td>Repeated examples making the same point</td></tr>
<tr><td>The author's conclusion or recommendation</td><td>Long quotes and background you already know</td></tr>
<tr><td>Who wrote it and where, if you will cite it</td><td>Your own opinion (unless you are writing a response)</td></tr>
</table></div>
<h2>How long should an article summary be?</h2>
<p>For most purposes, aim for <b>roughly 10-25% of the original</b>. A 1,500-word feature might become a 150-300 word summary, while a quick note for yourself can be two or three sentences. If an assignment gives a word limit, that always wins. Use a <a href="/word-counter/">word counter</a> to compare your draft with the source.</p>
<div class="example"><b>Example</b><p><i>Original (excerpt):</i> "Cities across the region are replacing asphalt schoolyards with trees, grass and small gardens. Teachers report that pupils are calmer after break, and local councils say the green spaces soak up heavy rain that used to flood nearby streets. The projects cost more at first, but supporters argue they pay off through lower maintenance and fewer flood repairs."</p><p><i>Summary:</i> Some cities are turning paved schoolyards into green spaces, which appears to calm pupils and reduce street flooding; despite higher upfront costs, supporters expect long-term savings.</p></div>
<h2>Common mistakes</h2>
<ul>
<li><b>Summarizing paragraph by paragraph.</b> You end up with a shortened copy, not a summary. Group ideas instead.</li>
<li><b>Mixing in your opinion.</b> Words like "convincingly" or "wrongly" belong in a critique, not a summary.</li>
<li><b>Copying phrases.</b> If you keep the author's exact wording, put it in quotation marks and cite it.</li>
<li><b>Dropping the conclusion.</b> Readers want to know where the argument ends up.</li>
<li><b>Getting numbers wrong.</b> Double-check every statistic you keep against the article.</li>
</ul>
<h2>Using an app for a first draft</h2>
<p>If you have a stack of articles to get through, paste each one into Text Summary on your iPhone or iPad. You get a short Summary, a Highlight with the single most important point and a few Keywords, which makes it easy to decide which articles deserve a close read. Treat the result as a starting point: compare it with the article, fix anything that misses nuance and write your final version in your own words if you will hand it in.</p>""",
     faq=[
        ("How many sentences should an article summary have?", "For a short article, three to five sentences usually cover the thesis, the main supporting points and the conclusion. Longer pieces may need a full paragraph or two."),
        ("Should I include the author's name?", "Yes if the summary will be shared or graded. A typical opening is: In \"Title\" (Publication, year), Author argues that..."),
        ("Can I use quotes in a summary?", "Sparingly. A summary should mostly be in your own words; if one phrase is essential, quote it exactly and cite it."),
        ("What is the difference between summarizing and reviewing an article?", "A summary reports what the article says neutrally. A review or critique also evaluates how well it says it."),
     ],
     related=["how-to-write-a-summary", "news-story", "how-long-should-a-summary-be"]),

dict(key="research-paper", kind="k1", lang="en", path="/summarize/research-paper/", emoji="\U0001F52C",
     title="How to Summarize a Research Paper (Without Missing Results)",
     desc="How to summarize a research paper or journal article: read in the right order, capture question, method, results and limits, and write a clear summary.",
     h1="How to summarize a research paper",
     intro="Research papers follow a predictable structure, which makes them easier to summarize once you know where to look. The trick is to capture the question, the method, the main result and its limits without drowning in detail.",
     body="""<h2>Read in a smarter order</h2>
<p>You do not have to read a paper from the first line to the last. For summarizing, this order saves time:</p>
<ol>
<li><b>Title and abstract</b> - the authors' own summary. Useful, but written to present the work in its best light.</li>
<li><b>Introduction, last paragraph</b> - where the research question or hypothesis is usually stated.</li>
<li><b>Figures and tables</b> - the core results often live here.</li>
<li><b>Discussion and conclusion</b> - what the authors think the results mean, and the limitations they admit.</li>
<li><b>Methods</b> - read enough to know the design, sample and measures.</li>
</ol>
<h2>The five things every paper summary needs</h2>
<ol class="checks">
<li><b>Question:</b> what problem does the study address, and why does it matter?</li>
<li><b>Method:</b> what kind of study is it (experiment, survey, cohort, review, model), with whom or what, and how large?</li>
<li><b>Main results:</b> the key findings, with the most important numbers if you need them.</li>
<li><b>Interpretation:</b> what the authors conclude from those results.</li>
<li><b>Limitations:</b> sample size, design weaknesses or open questions that affect how far you can trust or generalize the findings.</li>
</ol>
<h2>Keep results and claims apart</h2>
<p>A common mistake is to repeat the authors' strongest claim as if it were the result. "The intervention improved test scores by a small but significant margin in one school district" is a result. "The intervention transforms learning" is an interpretation. A careful summary reports both and makes clear which is which. Watch especially for causal language: a correlational study cannot show that one thing causes another, even if the discussion hints at it.</p>
<div class="example"><b>Example</b><p><i>Original (invented abstract excerpt):</i> "We surveyed 412 first-year university students about their sleep and their grades over one semester. Students who reported sleeping fewer than six hours on weeknights had lower average grades than those sleeping seven hours or more, even after accounting for course load. Because the data are self-reported and observational, we cannot determine whether short sleep causes lower grades."</p><p><i>Summary:</i> In a one-semester survey of 412 first-year students, shorter weeknight sleep was linked to lower grades, though the self-reported, observational design cannot show cause and effect.</p></div>
<h2>Length and format</h2>
<p>For a literature review or annotated bibliography, a paper summary is often <b>100-200 words</b>. For your own notes, a structured format works well: one line each for question, method, results, conclusion and limits, plus the full citation. If you need to write a formal abstract for your own work, see <a href="/guides/how-to-write-an-abstract/">how to write an abstract</a>.</p>
<h2>Mistakes to avoid</h2>
<ul>
<li>Copying the abstract and calling it a summary - it is the authors' framing, not yours.</li>
<li>Leaving out the sample or setting, which tells readers how widely the findings apply.</li>
<li>Rounding or misreporting numbers. Copy figures straight from the tables.</li>
<li>Ignoring the limitations section.</li>
</ul>
<h2>Where an AI summary helps</h2>
<p>When you are screening dozens of papers, pasting the abstract and discussion into Text Summary gives you a quick Summary, a Highlight and Keywords for each one, which can help you sort the relevant from the irrelevant. For anything you will cite, go back to the paper itself: AI summaries can blur the difference between results and speculation, and they can get numbers wrong.</p>""",
     faq=[
        ("Can I just use the abstract as my summary?", "No. The abstract is the authors' own words and framing. Reusing it without quotation marks is plagiarism, and it rarely stresses limitations."),
        ("Should I include statistics in a paper summary?", "Include the one or two numbers that carry the main finding, such as sample size and effect, and copy them exactly from the paper."),
        ("How do I summarize a paper I don't fully understand?", "Focus on the question, design and conclusion in plain language, look up key terms, and note what you are unsure about instead of guessing."),
     ],
     related=["how-to-write-an-abstract", "researchers", "check-ai-summaries"]),

dict(key="book-chapter", kind="k1", lang="en", path="/summarize/book-chapter/", emoji="\U0001F4D6",
     title="How to Summarize a Book Chapter: Fiction and Non-Fiction",
     desc="How to summarize a book chapter for class or study: what to track in fiction and non-fiction, how long to make it, and a simple template you can reuse.",
     h1="How to summarize a book chapter",
     intro="Chapter summaries turn a long book into something you can review in minutes. The approach differs for novels and non-fiction, but both come down to capturing what changes and why it matters.",
     body="""<h2>Before you start</h2>
<p>Know why you are summarizing. A chapter summary for exam revision needs key terms and arguments; one for a book club needs plot and character; one for a teacher may need both plus evidence from the text. Skim the chapter title, headings and the first and last paragraphs before you read closely - they often frame the whole chapter.</p>
<h2>Summarizing fiction</h2>
<p>For a novel or story, focus on <b>what happens and what changes</b>:</p>
<ul>
<li><b>Events:</b> the two to four plot points that move the story forward. Skip scenes that only set mood.</li>
<li><b>Characters:</b> who is involved, and how their situation, relationships or understanding shift.</li>
<li><b>Setting:</b> only if it changes or matters to the events.</li>
<li><b>Conflict and turning point:</b> what problem is raised or resolved?</li>
<li><b>Themes or motifs:</b> one line on ideas the chapter develops, if your class needs analysis.</li>
</ul>
<p>Write in the present tense ("Mara discovers the letter"), which is the convention for discussing literature in English.</p>
<h2>Summarizing non-fiction</h2>
<p>For textbooks, history, science or business books, focus on <b>the argument</b>:</p>
<ul>
<li>The chapter's main claim or purpose.</li>
<li>The key concepts and how the author defines them.</li>
<li>The main supporting evidence or examples - one or two, not all.</li>
<li>How the chapter connects to the previous one and sets up the next.</li>
</ul>
<h2>A reusable template</h2>
<ol class="checks">
<li><b>Chapter and pages:</b> number, title, page range.</li>
<li><b>Main point:</b> one sentence.</li>
<li><b>Key events or ideas:</b> three to five bullet points.</li>
<li><b>Important terms, names or quotes:</b> with page numbers.</li>
<li><b>Why it matters:</b> one sentence linking it to the whole book.</li>
</ol>
<div class="example"><b>Example</b><p><i>Original (invented passage):</i> "Tomas had promised himself he would not go back to the harbor. But when the storm warning came over the radio and his sister did not answer her phone, he took the old truck and drove through the rain, past the closed bakery and the empty school, until he saw her boat still tied at the end of the pier."</p><p><i>Summary:</i> Despite his promise, Tomas returns to the harbor during a storm to find his sister, whose boat is still at the pier.</p></div>
<h2>How long should it be?</h2>
<p>A chapter summary for study notes is usually <b>150-300 words</b>, or about half a page. If you are summarizing a whole book chapter by chapter, keep each one short so the full set stays readable. See <a href="/guides/how-long-should-a-summary-be/">how long should a summary be</a> for more rules of thumb.</p>
<h2>Common mistakes</h2>
<ul>
<li>Retelling every scene in order instead of choosing the important ones.</li>
<li>Forgetting page numbers, which you will need for essays.</li>
<li>Confusing what a character believes with what the author argues.</li>
<li>Writing analysis when the task asks only for a summary, or the reverse.</li>
</ul>
<h2>Using an app</h2>
<p>If you have typed notes or a digital copy of a chapter you are allowed to use, you can paste it into Text Summary to get a quick Summary, a Highlight and Keywords for revision. Check the result against the book - AI summaries of fiction can miss irony, subtext and who said what - and keep your own notes for anything you will hand in.</p>""",
     faq=[
        ("Should a chapter summary include quotes?", "Usually no more than one short, important quote with a page number. The rest should be in your own words."),
        ("What tense do I use for a fiction summary?", "Present tense is the standard in English when describing what happens in a literary work."),
        ("How do I summarize a very long chapter?", "Break it into sections, write one sentence per section, then combine and trim those sentences into a paragraph."),
     ],
     related=["students", "lecture-notes", "how-to-write-a-summary"]),

dict(key="essay", kind="k1", lang="en", path="/summarize/essay/", emoji="\u270D\uFE0F",
     title="How to Summarize an Essay: Thesis, Arguments, Conclusion",
     desc="How to summarize an essay clearly: identify the thesis, follow each argument, cut the examples and write a neutral summary with the right length and tone.",
     h1="How to summarize an essay",
     intro="Essays are built around a thesis and a chain of arguments, which gives your summary a ready-made skeleton. Your job is to show that skeleton clearly and neutrally in far fewer words.",
     body="""<h2>Find the thesis first</h2>
<p>The thesis is the essay's central claim. In student and academic essays it usually appears at the end of the introduction; in longer or more literary essays it may build slowly and only become explicit near the end. Ask yourself: <b>if the author could say only one sentence, what would it be?</b> Write that sentence in your own words before you do anything else.</p>
<h2>Trace the line of argument</h2>
<p>Most essays move through a series of points, each supporting the thesis. Topic sentences at the start of paragraphs are the best guide. Note each main reason in a few words, and notice how the author handles <b>counterarguments</b> - a good summary mentions if the essay addresses an opposing view and how it responds.</p>
<h2>Step by step</h2>
<ol class="checks">
<li>Read the whole essay once without notes.</li>
<li>Underline the thesis and the topic sentence of each body paragraph.</li>
<li>Write each main point in your own words, one line each.</li>
<li>Note the conclusion: does it restate, extend or qualify the thesis?</li>
<li>Draft a paragraph: author and title, thesis, main points, conclusion.</li>
<li>Cut examples, rhetorical questions and repeated points.</li>
<li>Reread the essay once more to check you have not changed its meaning.</li>
</ol>
<h2>Keep the tone neutral</h2>
<p>A summary reports; it does not judge. Use reporting verbs that describe what the author does accurately: <i>argues, claims, suggests, explains, questions, concludes</i>. Avoid evaluative words such as <i>brilliantly</i> or <i>fails to</i> unless the assignment asks for a response or critique. Attribute ideas regularly ("the author contends...") so readers never confuse the essay's views with yours.</p>
<div class="example"><b>Example</b><p><i>Original (invented excerpt):</i> "Homework is often defended as a way to build discipline. Yet for younger pupils, long assignments can crowd out reading for pleasure, play and family time, all of which also teach self-control. Schools should therefore keep homework for primary pupils short and focused, and save longer independent projects for older students."</p><p><i>Summary:</i> The author argues that primary schools should limit homework to short, focused tasks, because long assignments take time from activities that also build discipline, and reserve bigger projects for older students.</p></div>
<h2>Length</h2>
<p>A summary of a standard essay is often <b>one paragraph of 100-250 words</b>, or about 10-25% of the original. A one-sentence summary is useful too: it forces you to state the thesis and its main reason precisely. For more detail see <a href="/guides/how-long-should-a-summary-be/">how long a summary should be</a>.</p>
<h2>Mistakes to avoid</h2>
<ul>
<li>Starting with background instead of the thesis.</li>
<li>Listing every example the author gives.</li>
<li>Copying sentences with a few words changed - that is still too close to the source. See <a href="/guides/summarize-without-plagiarism/">summarizing without plagiarism</a>.</li>
<li>Adding your own counterarguments.</li>
</ul>
<h2>Try it with the app</h2>
<p>The education essay on our home page is a real example: Text Summary turned it into a Summary paragraph, a one-line Highlight and a few Keywords. That kind of result is a useful check on your own reading - if the app's Highlight differs from the thesis you identified, reread the essay to see why. For graded work, write your own summary and follow your school's rules on AI tools.</p>""",
     faq=[
        ("Where is the thesis in an essay?", "Most often at the end of the introduction, but sometimes in the conclusion or spread across the opening. Look for the claim every paragraph supports."),
        ("Can a summary include my opinion?", "Not in a pure summary. If the assignment is a summary-response, keep the summary neutral and put your opinion in a separate section."),
        ("What verbs should I use in an essay summary?", "Neutral reporting verbs such as argues, explains, suggests, maintains, acknowledges and concludes."),
     ],
     related=["how-to-write-a-summary", "summary-vs-paraphrase", "students"]),

dict(key="news-story", kind="k1", lang="en", path="/summarize/news-story/", emoji="\U0001F5DE\uFE0F",
     title="How to Summarize a News Story: The 5 Ws Method",
     desc="How to summarize a news story in two or three sentences using the 5 Ws and the inverted pyramid, and how to keep facts, sources and numbers accurate.",
     h1="How to summarize a news story",
     intro="News stories are written so that the most important facts come first, which makes them the easiest texts to summarize. The challenge is staying accurate and separating what happened from what people say about it.",
     body="""<h2>Use the inverted pyramid to your advantage</h2>
<p>Most news reports follow the <b>inverted pyramid</b>: the essential facts in the first paragraph or two, then supporting details, quotes and background in descending order of importance. That means the lead paragraph often contains most of your summary already. Read it closely, then scan the rest for anything that changes or qualifies it.</p>
<h2>Answer the 5 Ws and 1 H</h2>
<div class="table-scroll"><table>
<tr><th>Question</th><th>What to look for</th></tr>
<tr><td><b>Who</b></td><td>The people, organizations or places involved</td></tr>
<tr><td><b>What</b></td><td>The event, decision or finding</td></tr>
<tr><td><b>When</b></td><td>The date or time frame</td></tr>
<tr><td><b>Where</b></td><td>The location</td></tr>
<tr><td><b>Why</b></td><td>The cause or reason given - and who gives it</td></tr>
<tr><td><b>How</b></td><td>How it happened or how it will work</td></tr>
</table></div>
<p>Not every story answers all six. If the "why" is unknown or disputed, say so rather than filling the gap.</p>
<h2>Facts versus attributed claims</h2>
<p>Good journalism attributes claims: "police said", "according to the ministry", "critics argue". Keep that attribution in your summary. Writing "the policy will cut costs" when the article says "the government says the policy will cut costs" turns a claim into a fact. This is the single most common error in news summaries, both human and AI-written.</p>
<div class="example"><b>Example</b><p><i>Original (invented report):</i> "The town council voted 7-2 on Tuesday to close Main Street to cars on Saturdays from June to September. Council members said the change would help local shops and make the center safer for pedestrians. Some business owners opposed the plan, warning that customers who drive in from nearby villages may stay away."</p><p><i>Summary:</i> On Tuesday the town council voted 7-2 to make Main Street car-free on summer Saturdays, saying it will help shops and pedestrians, though some business owners fear losing customers who drive in.</p></div>
<h2>How long?</h2>
<p>A news summary is usually <b>one to three sentences</b> - often under 60 words. For a briefing that covers several stories, one sentence each with a link to the source is the norm. For a longer feature or analysis piece, use the <a href="/summarize/article/">article summary</a> method instead.</p>
<h2>Checklist before you share</h2>
<ol class="checks">
<li>Numbers, dates and names match the article exactly.</li>
<li>Claims are attributed to whoever made them.</li>
<li>Both sides are mentioned if the story reports a dispute.</li>
<li>You note the source and date - news changes quickly.</li>
<li>The headline's framing has not replaced what the story actually reports.</li>
</ol>
<h2>Common mistakes</h2>
<ul>
<li>Summarizing the headline instead of the story.</li>
<li>Dropping qualifiers like "preliminary", "estimated" or "alleged".</li>
<li>Mixing in information from other stories you have read.</li>
</ul>
<h2>Summarizing several stories at once</h2>
<p>If you follow a developing story or prepare a daily briefing, summarize each report separately first, then combine them. Note what is new in each update, which earlier details have been corrected, and where different outlets disagree. Order the briefing by importance to your reader rather than by publication time, and keep a link and date for every item so anyone can check the original reporting.</p>
<h2>Using an app</h2>
<p>When you want to catch up on long reports quickly, paste the text into Text Summary to get a Summary, a Highlight and Keywords, and listen to it with the read-aloud button while you do something else. Before you pass anything on, check names, numbers and attributions against the original story.</p>""",
     faq=[
        ("What is the lead of a news story?", "The opening sentence or paragraph, which normally contains the most important facts: who, what, when and where."),
        ("How short can a news summary be?", "One sentence is often enough for a straightforward report, as long as it answers who, what and when accurately."),
        ("Should I include quotes from the article?", "Usually paraphrase them with attribution. Quote directly only if the exact wording is itself newsworthy."),
     ],
     related=["article", "tldr-meaning", "check-ai-summaries"]),
]

PAGES += [
dict(key="email", kind="k1", lang="en", path="/summarize/email/", emoji="\U0001F4E7",
     title="How to Summarize an Email or Long Email Thread",
     desc="How to summarize a long email or a messy email thread: pull out decisions, action items, owners and deadlines, and write a short recap people will read.",
     h1="How to summarize an email or email thread",
     intro="Long emails and reply-all threads hide the few things that matter: what was decided, what you need to do and by when. A good email summary surfaces exactly those, in a format someone can read in ten seconds.",
     body="""<h2>What readers want from an email summary</h2>
<p>Whether you are catching up on a thread yourself or forwarding it to a colleague who was not copied in, the questions are almost always the same:</p>
<ul>
<li><b>What is this about?</b> One line of context.</li>
<li><b>What was decided?</b> Agreements, approvals, rejections.</li>
<li><b>What is still open?</b> Questions nobody has answered yet.</li>
<li><b>Who has to do what, and by when?</b> Action items with owners and deadlines.</li>
</ul>
<h2>How to summarize a long thread</h2>
<ol class="checks">
<li><b>Read from the oldest message forward.</b> Threads display newest first, but decisions build over time.</li>
<li><b>Mark changes of position.</b> If the deadline moved from Friday to Monday, only the latest value matters - but note that it changed.</li>
<li><b>Collect action items</b> as you go, with the name of the person who agreed to each.</li>
<li><b>Ignore pleasantries,</b> signatures, repeated quoted text and "thanks!" replies.</li>
<li><b>Write the recap</b> using the structure below.</li>
</ol>
<h2>A recap format that works</h2>
<div class="table-scroll"><table>
<tr><th>Section</th><th>Content</th></tr>
<tr><td>Context</td><td>One sentence: the topic and why it matters now</td></tr>
<tr><td>Decisions</td><td>Bullet list of what has been agreed</td></tr>
<tr><td>Action items</td><td>Task - owner - deadline</td></tr>
<tr><td>Open questions</td><td>What still needs an answer, and from whom</td></tr>
</table></div>
<p>Put the most important item first. If you are summarizing for a manager, lead with any decision they need to make.</p>
<div class="example"><b>Example</b><p><i>Original (invented thread, condensed):</i> "Can we move the client workshop to the 14th? / The 14th works for me but the room is booked, could we do it online? / Online is fine, I'll send a new invite. / Please also share the updated slides by Thursday so legal can review them."</p><p><i>Summary:</i> The client workshop moves online on the 14th; Sam sends the new invite, and the updated slides are due Thursday for legal review.</p></div>
<h2>Writing a summary at the top of your own email</h2>
<p>If you write long emails, help your readers by starting with a two-line summary, sometimes labeled <b>TL;DR</b> or "Summary". State the request or conclusion first, then the detail below. See <a href="/guides/tldr-meaning/">what TL;DR means and how to use it</a>.</p>
<h2>Common mistakes</h2>
<ul>
<li>Reporting an early decision that was later reversed.</li>
<li>Action items without a named owner - they tend not to happen.</li>
<li>Including confidential details when forwarding a summary to a wider group.</li>
<li>Making it as long as the thread.</li>
</ul>
<h2>A note on privacy</h2>
<p>Before you paste work emails into any online tool or AI app, check your organization's policy on sharing internal or customer information. Remove names, addresses and sensitive details where you can.</p>
<h2>Summarizing for someone new to the thread</h2>
<p>When you forward a long thread to a colleague who was not copied in, do not just write "see below". Add three or four lines above the forwarded messages: why you are bringing them in, what has been decided so far, and exactly what you need from them. That small summary often saves them reading forty messages and avoids reopening decisions the group has already made.</p>
<h2>Using an app</h2>
<p>For long newsletters or messages you are allowed to process, paste the text into Text Summary on your iPhone or iPad to get a Summary, a Highlight and Keywords, then copy the result into your reply or notes. Always check names, dates and commitments against the original email before you act on them.</p>""",
     faq=[
        ("How long should an email summary be?", "Short enough to read without scrolling - usually two to six lines or a handful of bullet points."),
        ("What should come first in an email recap?", "The decision or request that matters most to the reader, followed by action items with owners and deadlines."),
        ("Is it safe to paste work emails into an AI tool?", "It depends on your employer's rules. Check the policy first and remove personal or confidential information."),
     ],
     related=["meeting-notes", "professionals", "tldr-meaning"]),

dict(key="meeting-notes", kind="k1", lang="en", path="/summarize/meeting-notes/", emoji="\U0001F5D2\uFE0F",
     title="How to Summarize Meeting Notes (With Template)",
     desc="Turn messy meeting notes into a clear summary: decisions, action items, owners, deadlines and open questions, with a simple template you can copy each time.",
     h1="How to summarize meeting notes",
     intro="Meeting notes are usually a jumble of half-sentences, side discussions and decisions buried in the middle. A good meeting summary turns that into a short record that tells everyone what was agreed and what happens next.",
     body="""<h2>The purpose of a meeting summary</h2>
<p>Nobody needs a transcript. People who attended want confirmation of what they agreed to; people who missed it want to know what changed and whether they have new tasks. Your summary should be readable in under a minute and send everyone back to work with no ambiguity.</p>
<h2>A template you can reuse</h2>
<ol class="checks">
<li><b>Meeting:</b> name, date, attendees.</li>
<li><b>Purpose:</b> one sentence on why you met.</li>
<li><b>Key decisions:</b> each in one clear sentence.</li>
<li><b>Action items:</b> task, owner, deadline.</li>
<li><b>Open questions / parking lot:</b> topics raised but not resolved.</li>
<li><b>Next meeting:</b> date and agenda items carried over.</li>
</ol>
<h2>How to turn raw notes into a summary</h2>
<p><b>Do it soon.</b> Write the summary within a few hours, while you still remember what the shorthand means.</p>
<p><b>Sort, do not retell.</b> Go through the notes with three highlighter colors in mind: decisions, actions and open questions. Everything else - how the discussion went, who said what first - can usually be dropped.</p>
<p><b>Make decisions explicit.</b> Meetings often end with a vague consensus. Write it as a concrete statement ("We will launch the pilot with two teams in March") so anyone who disagrees can say so now.</p>
<p><b>Every action has one owner.</b> "Marketing to look into it" is not an action item. "Priya drafts the brief by 10 May" is.</p>
<div class="example"><b>Example</b><p><i>Original notes (invented):</i> "budget - Q3 overspend on travel, approx 12% / agreed: freeze non-client travel till Sept / Leo to update policy doc / Ana asks re conference in Aug - not decided / next check-in 2 wks"</p><p><i>Summary:</i> Non-client travel is frozen until September after a roughly 12% Q3 overspend; Leo updates the travel policy, and the August conference request remains open for the check-in in two weeks.</p></div>
<h2>Length and format</h2>
<p>Most meeting summaries fit on <b>half a page</b>. Bullets are better than paragraphs here, because readers scan for their own name. Bold the owners' names in action items. Send the summary to all attendees and anyone affected by the decisions.</p>
<h2>Common mistakes</h2>
<ul>
<li>Recording discussion in detail but leaving decisions implicit.</li>
<li>Assigning tasks to groups instead of people.</li>
<li>Forgetting deadlines, or writing "ASAP".</li>
<li>Including sensitive remarks that were meant to stay in the room.</li>
<li>Sending it days later, when no one remembers the context.</li>
</ul>
<h2>Summarizing transcripts</h2>
<p>If your meeting tool produces a transcript, the same rules apply, only with more noise. Search for phrases like "we agreed", "let's", "can you", "by Friday" and "next step" to find decisions and actions quickly. Check your organization's rules before you put transcripts into any external service.</p>
<h2>Using an app</h2>
<p>If you type your notes on your phone or have a transcript you are allowed to use, you can paste it into Text Summary to get a quick Summary, a Highlight with the main outcome and a few Keywords. Then add the action items and owners yourself - those need human judgment and should be confirmed with the people involved. Your past results stay in Summary Records, dated, which makes it easy to look back at earlier meetings.</p>""",
     faq=[
        ("What is the difference between meeting minutes and a meeting summary?", "Minutes are a formal record, sometimes required by rules, and can include motions and votes. A summary is a shorter, informal recap focused on decisions and actions."),
        ("Who should write the meeting summary?", "Ideally someone named before the meeting starts, so they can take notes with the summary in mind."),
        ("Should I list everyone who spoke?", "Usually not. List attendees once, and name people only where they own an action or made a decision."),
     ],
     related=["email", "report", "professionals"]),

dict(key="report", kind="k1", lang="en", path="/summarize/report/", emoji="\U0001F4CA",
     title="How to Summarize a Report and Write an Executive Summary",
     desc="How to summarize a business or technical report and write an executive summary: findings first, key numbers, recommendations, and what decision makers need.",
     h1="How to summarize a report",
     intro="Reports are written for readers who do not have time to read them. Whether you are summarizing someone else's report or writing the executive summary for your own, the goal is the same: give decision makers the findings and recommendations first.",
     body="""<h2>Two situations</h2>
<p><b>Summarizing a report you received</b> - for example, an industry study or a consultant's analysis - means extracting what matters for your team. <b>Writing an executive summary for your own report</b> means producing a stand-alone overview that someone could act on without reading the rest. The techniques overlap, but the second must be complete on its own.</p>
<h2>Find the core quickly</h2>
<ol>
<li><b>Read the existing summary, conclusion and recommendations</b> first - they show where the report is heading.</li>
<li><b>Check the purpose and scope</b> in the introduction: what question does the report answer, for whom, and over what period?</li>
<li><b>Scan headings, charts and tables</b> for the key results.</li>
<li><b>Read the methodology briefly</b> so you know how much weight the findings can bear.</li>
</ol>
<h2>What an executive summary contains</h2>
<ol class="checks">
<li><b>Purpose:</b> the question or problem the report addresses.</li>
<li><b>Key findings:</b> three to five, each in one sentence, with the most important numbers.</li>
<li><b>Conclusions:</b> what the findings mean.</li>
<li><b>Recommendations:</b> what should be done, by whom, and what it would take.</li>
<li><b>Risks or limitations:</b> anything that could change the conclusion.</li>
</ol>
<p>Lead with the answer. Decision makers want to know the bottom line in the first paragraph, not after the background.</p>
<h2>Length</h2>
<p>An executive summary is commonly <b>one page or less</b>, and often roughly 5-10% of the full report. A summary of an external report for your own team can be even shorter: a paragraph and a few bullet points with page references.</p>
<div class="example"><b>Example</b><p><i>Original (invented report excerpt):</i> "Customer support tickets rose 34% year on year, driven mainly by billing questions after the new invoice format launched in March. Average first response time grew from 4 to 9 hours. A pilot in which billing FAQs were linked directly from invoices reduced billing tickets by about a fifth over six weeks."</p><p><i>Summary:</i> Support tickets rose 34%, mostly billing questions after the March invoice change, and response times more than doubled; linking FAQs from invoices cut billing tickets by about a fifth in a six-week pilot, so a full rollout is worth considering.</p></div>
<h2>Presenting numbers</h2>
<ul>
<li>Copy figures exactly and keep their units and time periods.</li>
<li>Round consistently, and say "about" when you round.</li>
<li>Prefer one meaningful comparison ("doubled", "up 34% on last year") over a list of raw numbers.</li>
<li>Keep the report's caveats: estimates, small samples and projections should be labeled as such.</li>
</ul>
<h2>Common mistakes</h2>
<ul>
<li>Writing an introduction instead of a summary - background is not a finding.</li>
<li>Adding information that is not in the report.</li>
<li>Burying the recommendation at the end.</li>
<li>Using jargon the intended reader will not know.</li>
</ul>
<h2>Summarizing a report for your own team</h2>
<p>When the report comes from outside, add one line on relevance: what it means for your team's plans or decisions. Include the publisher, date and page references so colleagues can check the details themselves.</p>
<h2>Using an app for a first pass</h2>
<p>For long reports you are allowed to share with a tool, pasting sections into Text Summary gives you a quick Summary, a Highlight and Keywords for each part, which helps you see the overall shape before you write. Use it as a draft only: check every number against the report, and add the recommendations and context your readers need yourself.</p>""",
     faq=[
        ("Is an executive summary the same as an introduction?", "No. An introduction sets up the report; an executive summary condenses all of it, including findings and recommendations."),
        ("When should I write the executive summary?", "Last, after the report is finished, so it reflects the final findings."),
        ("Should an executive summary include charts?", "Usually not, but one simple key figure can help if the summary is longer than a page."),
     ],
     related=["professionals", "meeting-notes", "how-long-should-a-summary-be"]),

dict(key="lecture-notes", kind="k1", lang="en", path="/summarize/lecture-notes/", emoji="\U0001F393",
     title="How to Summarize Lecture Notes for Effective Revision",
     desc="How to summarize lecture notes into revision-ready summaries: when to do it, what to keep, how to add questions and keywords, and how to review effectively.",
     h1="How to summarize lecture notes",
     intro="Raw lecture notes are rarely useful a month later. Summarizing them soon after class turns scattered points into a compact set of ideas you can actually revise from.",
     body="""<h2>Why summarizing your notes works</h2>
<p>Rewriting notes in condensed form makes you decide what matters and how ideas connect. That effort is the point: it is a form of active processing that tends to make material stick better than simply rereading highlighted pages. A summary also gives you a short document to review before exams, instead of fifty pages of notes.</p>
<h2>When to summarize</h2>
<p>Ideally <b>within 24 hours</b> of the lecture, while you can still fill gaps from memory. A short summary after each class is far easier than summarizing a whole term the week before an exam.</p>
<h2>Step by step</h2>
<ol class="checks">
<li><b>Fill gaps first.</b> Complete half-written points using the slides, the textbook or a classmate's notes.</li>
<li><b>Find the lecture's main question.</b> What was today's topic trying to explain? Write it at the top.</li>
<li><b>Group points under three to five headings.</b> Lectures wander; your summary should not.</li>
<li><b>Keep definitions, key examples and formulas</b> exactly - these are what exams test.</li>
<li><b>Cut</b> repetition, jokes, admin announcements and anything you already know well.</li>
<li><b>Add questions.</b> Turn each heading into a question you could answer from memory.</li>
<li><b>List keywords</b> at the bottom for quick review.</li>
</ol>
<h2>Formats that work well</h2>
<div class="table-scroll"><table>
<tr><th>Format</th><th>Best for</th></tr>
<tr><td>Cornell-style page (cues, notes, summary)</td><td>Most subjects; built-in self-testing</td></tr>
<tr><td>Bullet outline</td><td>Structured, fact-heavy lectures</td></tr>
<tr><td>Concept map</td><td>Topics where relationships matter</td></tr>
<tr><td>One-paragraph summary + keywords</td><td>Quick weekly review</td></tr>
</table></div>
<p>More on these in <a href="/guides/note-taking-methods/">note-taking methods</a>.</p>
<div class="example"><b>Example</b><p><i>Original notes (invented):</i> "supply/demand - price up -> demand down (most goods) / exceptions? luxury? / elasticity = how much demand reacts / inelastic e.g. basic food, medicine / elastic e.g. restaurant meals / prof: exam q on elasticity likely"</p><p><i>Summary:</i> Demand usually falls when prices rise, and elasticity measures how strongly it reacts: essentials like basic food and medicine are inelastic, while discretionary items like restaurant meals are elastic.</p></div>
<h2>Common mistakes</h2>
<ul>
<li>Copying notes out neatly without condensing them.</li>
<li>Dropping definitions in favor of general impressions.</li>
<li>Never testing yourself - a summary you only reread is much less effective.</li>
<li>Waiting until exam week.</li>
</ul>
<h2>Turning summaries into revision</h2>
<p>A summary only helps if you use it. Once a week, cover your summary and try to explain each heading aloud or on a blank page, then check what you missed. Before exams, combine weekly summaries into one overview per topic and note how topics connect. Spreading these short reviews over several weeks tends to work far better than rereading everything at the end, and it shows you early which lectures you need to revisit.</p>
<h2>Working with recordings</h2>
<p>If lectures are recorded, use the recording to fill gaps and check definitions rather than transcribing it all. Note time stamps for parts you want to revisit.</p>
<h2>Using an app</h2>
<p>If you type your notes, pasting them into Text Summary gives you a Summary, a Highlight with the lecture's main point and a list of Keywords - useful as a starting point for revision cards. Your results stay in Summary Records with the date, so you can find each week's summary again. Check that definitions and formulas are still exact, and add your own questions: the learning happens when you do that part yourself.</p>""",
     faq=[
        ("How long should a lecture summary be?", "About one page or less per lecture. If it is longer than half your original notes, keep condensing."),
        ("Should I summarize slides or my own notes?", "Both: use the slides for accuracy and your notes for what the lecturer emphasized or explained verbally."),
        ("Is it worth summarizing if I already have the slides?", "Yes. Slides are the lecturer's outline; summarizing forces you to understand and connect the ideas yourself."),
     ],
     related=["note-taking-methods", "students", "how-to-find-keywords"]),

dict(key="terms-and-conditions", kind="k1", lang="en", path="/summarize/terms-and-conditions/", emoji="\U0001F4DC",
     title="How to Read and Summarize Terms and Conditions",
     desc="Tips for reading and summarizing terms and conditions or privacy policies: which sections to check first and what to note. General tips, not legal advice.",
     h1="How to read and summarize terms and conditions",
     intro="Few people read terms of service in full, but a focused summary of the parts that affect you takes only a few minutes. These are general reading tips to help you understand a document - not legal advice.",
     body="""<h2>Important: this is not legal advice</h2>
<p>A summary of terms and conditions, whether you write it or a tool does, is only a reading aid. The full text is what applies, and laws differ between countries. For contracts with real financial or legal consequences - leases, employment contracts, loans - read the whole document and ask a qualified professional if anything is unclear.</p>
<h2>Where to look first</h2>
<p>Terms of service tend to use similar section headings. Use your browser's find function to jump to them:</p>
<div class="table-scroll"><table>
<tr><th>Section</th><th>What to note</th></tr>
<tr><td>Payment, renewal, cancellation</td><td>How you are billed, whether it renews automatically, how and when to cancel, refunds</td></tr>
<tr><td>Data and privacy</td><td>What is collected, how it is used, whether it is shared or sold, how to delete it</td></tr>
<tr><td>Your content</td><td>What rights you grant over things you upload</td></tr>
<tr><td>Changes to the terms</td><td>Whether they can change without notice and how you are informed</td></tr>
<tr><td>Termination</td><td>When they can close your account, what happens to your data</td></tr>
<tr><td>Disputes</td><td>Where and how disagreements are handled</td></tr>
</table></div>
<h2>A method for summarizing</h2>
<ol class="checks">
<li>Note the document's date and version - terms change.</li>
<li>Read the sections above and write one line for each in plain language.</li>
<li>Search for words such as <i>automatically, fee, third party, share, retain, waive, terminate</i>.</li>
<li>Flag anything surprising or anything you would not have expected.</li>
<li>List questions you could not answer from the text.</li>
</ol>
<div class="example"><b>Example</b><p><i>Original (invented clause):</i> "Your subscription will renew automatically at the end of each billing period unless you cancel at least 24 hours before the period ends. Cancellation takes effect at the end of the current period, and fees already paid are non-refundable except where required by law."</p><p><i>Summary:</i> The subscription renews automatically unless cancelled at least a day before the period ends; cancelling stops the next renewal but does not refund the current period, unless the law requires it.</p></div>
<h2>Plain language tips</h2>
<ul>
<li>Translate long legal sentences into "you can / you cannot / they can / they will".</li>
<li>Keep conditions: "unless", "except" and "at least 24 hours" change the meaning entirely.</li>
<li>Do not summarize away exceptions - they are often the most important part.</li>
<li>Quote the exact wording for anything you might need to rely on later.</li>
</ul>
<h2>Common mistakes</h2>
<ul>
<li>Relying on a summary instead of the full text when the stakes are high.</li>
<li>Missing that the terms refer to a separate privacy policy or fee schedule.</li>
<li>Summarizing an outdated version.</li>
</ul>
<h2>Comparing two services</h2>
<p>If you are choosing between apps or services, summarize the same sections for each in a small table: price and renewal, cancellation, data sharing and account deletion. Differences jump out quickly when the summaries sit side by side, and you can return to the full text only for the points that matter to your decision.</p>
<h2>Using an app</h2>
<p>Pasting a long section into Text Summary can give you a quick Summary, a Highlight and Keywords to orient yourself before reading closely. AI summaries can drop exceptions and conditions, which in legal text are often the point, so always confirm any detail that matters in the original wording.</p>""",
     faq=[
        ("Can I rely on a summary of terms and conditions?", "Only as an orientation. The full text is what applies, and for important agreements you should read it fully or get professional advice."),
        ("Which part of the terms matters most?", "For most people: payments and cancellation, data and privacy, and what rights you give over your content."),
        ("How do I keep track of changes to terms?", "Save a copy or note the date and version when you agree, and read update notices when they arrive."),
     ],
     related=["check-ai-summaries", "professionals", "how-to-find-keywords"]),
]

# ---------------------------------------------------------------- k2: who it's for
PAGES += [
dict(key="students", kind="k2", lang="en", path="/who-its-for/students/", emoji="\U0001F392",
     title="Summarizing for Students: Study Faster, Remember More",
     desc="How students can use summaries to read faster, revise better and write essays: practical techniques, exam tips and how to use AI summaries responsibly.",
     h1="Summarizing for students",
     intro="Summarizing is one of the most useful study skills you can build: it helps you get through reading lists, prepare for exams and write better essays. Here is how to use it well, with and without AI.",
     body="""<h2>Where summaries help most</h2>
<ul>
<li><b>Reading lists:</b> a short summary after each article or chapter means you never have to reread the whole thing to remember it.</li>
<li><b>Exam revision:</b> condensing a term's notes into a few pages shows you what you know and what you do not.</li>
<li><b>Essays and research:</b> summaries of your sources make it far easier to compare authors and build an argument.</li>
<li><b>Group work:</b> a shared summary gets everyone on the same page quickly.</li>
</ul>
<h2>Summarize to learn, not just to shorten</h2>
<p>The learning comes from the effort of deciding what matters and putting it in your own words. A few habits make that effort count:</p>
<ol class="checks">
<li><b>Close the book first.</b> After reading a section, write what you remember, then check and correct it.</li>
<li><b>Write in your own words.</b> If you cannot rephrase an idea, you probably do not understand it yet.</li>
<li><b>Add questions.</b> Turn each main point into a question and test yourself later.</li>
<li><b>Keep exact definitions and formulas</b> - these are the details exams reward.</li>
<li><b>Review regularly.</b> Short reviews spread over days and weeks beat one long session.</li>
</ol>
<h2>Summaries for different subjects</h2>
<div class="table-scroll"><table>
<tr><th>Subject</th><th>Focus your summary on</th></tr>
<tr><td>Sciences</td><td>Definitions, processes, cause and effect, formulas</td></tr>
<tr><td>History and social sciences</td><td>Events, causes, consequences, key arguments and dates</td></tr>
<tr><td>Literature</td><td>Plot, character change, themes, key quotes with page numbers</td></tr>
<tr><td>Languages</td><td>Main ideas, new vocabulary, useful phrases</td></tr>
</table></div>
<div class="example"><b>Example</b><p><i>Original (invented textbook passage):</i> "Photosynthesis takes place mainly in the leaves of plants. Using energy from sunlight, chloroplasts convert carbon dioxide from the air and water from the soil into glucose, which the plant uses for energy and growth. Oxygen is released as a by-product."</p><p><i>Summary:</i> In photosynthesis, plants use sunlight to turn carbon dioxide and water into glucose for energy, releasing oxygen.</p></div>
<h2>Using AI summaries responsibly</h2>
<p>AI tools can save you time, but they come with real risks for students:</p>
<ul>
<li><b>Accuracy:</b> AI summaries can miss nuance, merge ideas or get facts wrong. Check anything important against the source.</li>
<li><b>Academic integrity:</b> submitting an AI-written summary as your own work may break your school's rules. Read your course policy and ask if unsure.</li>
<li><b>Citation:</b> cite the original source you summarized, not the tool. Some institutions also ask you to state that you used AI.</li>
<li><b>Learning:</b> if the AI does all the summarizing, you skip the step that makes you remember.</li>
</ul>
<p>A good middle path: write your own summary first, then compare it with an AI one to see what you missed - or use an AI summary to decide which readings to study closely.</p>
<h2>How Text Summary fits in</h2>
<p>On iPhone or iPad, paste a reading or your typed notes into Text Summary and tap Summarize text. The result gives you a Summary paragraph, a Highlight with the main point and a few Keywords - a quick way to check your understanding or make revision cards. Past results stay in Summary Records with the date, so a term's worth of summaries is easy to find again. For quick key sentences without the app, try the free <a href="/summarizer/">online summarizer</a>.</p>""",
     faq=[
        ("Is using a summarizer cheating?", "Using one to understand a text is usually fine; submitting its output as your own work often is not. Your school's rules decide, so check them."),
        ("How do I cite something I summarized?", "Cite the original author and work in your required style, exactly as you would for a paraphrase."),
        ("What is the best way to revise from summaries?", "Test yourself with questions from your summaries rather than just rereading them, and spread reviews over several days."),
        ("How long should my study summaries be?", "Short enough to review quickly: roughly a page per lecture or chapter is a good target."),
     ],
     related=["lecture-notes", "summarize-without-plagiarism", "note-taking-methods"]),

dict(key="researchers", kind="k2", lang="en", path="/who-its-for/researchers/", emoji="\U0001F9EA",
     title="Summarizing for Researchers: Literature Reviews Made Easier",
     desc="How researchers can use summaries to screen papers, build literature reviews and keep reading notes organized, plus where AI summaries help and where they fail.",
     h1="Summarizing for researchers",
     intro="Research means reading far more than you can remember. A consistent summarizing habit turns that reading into a searchable, reusable resource for literature reviews, proposals and papers.",
     body="""<h2>Summaries at three depths</h2>
<p>Not every paper deserves the same effort. Many researchers work in layers:</p>
<div class="table-scroll"><table>
<tr><th>Stage</th><th>Summary</th><th>Purpose</th></tr>
<tr><td>Screening</td><td>One or two sentences</td><td>Decide whether a paper is relevant</td></tr>
<tr><td>Reading notes</td><td>Structured summary, 100-200 words</td><td>Capture question, method, results, limits</td></tr>
<tr><td>Synthesis</td><td>Thematic summaries across papers</td><td>Compare findings, spot gaps, build arguments</td></tr>
</table></div>
<h2>A structured note for every paper</h2>
<ol class="checks">
<li>Full citation and a stable identifier such as a DOI.</li>
<li>Research question or aim.</li>
<li>Design, sample and setting.</li>
<li>Main results, with key numbers copied exactly.</li>
<li>Authors' conclusions.</li>
<li>Limitations - theirs and yours.</li>
<li>How it relates to your project, in one line.</li>
<li>Keywords or tags for later retrieval.</li>
</ol>
<p>The last two items are the ones most people skip and most often regret skipping. See <a href="/summarize/research-paper/">how to summarize a research paper</a> for a full walkthrough.</p>
<h2>From summaries to synthesis</h2>
<p>A literature review is not a list of summaries. Once you have notes on many papers, group them by theme, method or finding and write summaries of each group: where studies agree, where they conflict, and why they might differ (sample, measures, setting). Your individual summaries are the raw material; the synthesis is your contribution.</p>
<div class="example"><b>Example</b><p><i>Original (invented findings from three studies):</i> "Study A found that a reading app improved vocabulary in 9-year-olds over 8 weeks. Study B found no difference in 12-year-olds over 4 weeks. Study C, with adults, found gains only for participants who used the app daily."</p><p><i>Synthesis summary:</i> Evidence on reading apps is mixed: gains appear with younger children, longer use or daily practice, suggesting age and exposure may matter more than the app itself.</p></div>
<h2>Where AI summaries help - and where they do not</h2>
<p><b>Helpful:</b> triaging large search results, getting the gist of a paper outside your field, drafting a first-pass note you then correct, extracting keywords for tagging.</p>
<p><b>Risky:</b> reporting exact numbers, distinguishing results from speculation, capturing methodological caveats, and anything where a subtle qualifier changes the meaning. AI summaries can also state things confidently that the paper does not say. Never cite a paper based only on a summary.</p>
<p>Check the policies of your institution, funder and target journals on AI use, and do not paste unpublished, confidential or participant data into external tools.</p>
<h2>Keeping summaries findable</h2>
<p>A summary you cannot find is wasted work. Store each note with its reference, ideally in a reference manager or a single searchable notes system, and use consistent tags for themes, methods and populations. Add the date you read the paper and whether you read it in full or only screened it. When you revisit a topic months later, that metadata tells you instantly which summaries you can trust and which need a second look at the paper.</p>
<h2>How Text Summary fits in</h2>
<p>For a quick first pass on your phone or tablet, paste an abstract, a discussion section or your own notes into Text Summary. You get a Summary, a Highlight with the central point and Keywords that can become tags in your reference manager. Summary Records keeps each result with its date. Treat these as screening aids and verify everything against the paper before it goes into your writing.</p>""",
     faq=[
        ("How detailed should my reading notes be?", "Detailed enough that you would not need to reopen the paper to cite its main finding correctly - usually 100-200 words in a fixed structure."),
        ("Can AI summaries replace reading the paper?", "Not for anything you cite or build on. They are useful for screening and orientation only."),
        ("How should I organize summaries for a literature review?", "Tag each with themes and methods, then group them to compare findings rather than describing papers one by one."),
     ],
     related=["research-paper", "how-to-write-an-abstract", "check-ai-summaries"]),

dict(key="professionals", kind="k2", lang="en", path="/who-its-for/professionals/", emoji="\U0001F4BC",
     title="Summarizing at Work: Reports, Emails and Meetings",
     desc="How professionals use summaries to save time at work: briefing managers, recapping meetings, digesting reports and writing emails people actually read.",
     h1="Summarizing for professionals",
     intro="At work, the person who can say clearly what matters saves everyone time. Summaries help you digest reports and threads faster, and they make your own updates and emails far easier for others to act on.",
     body="""<h2>Where summarizing pays off at work</h2>
<ul>
<li><b>Briefing up:</b> managers and clients want the bottom line first. A three-line summary often decides whether your longer document gets read.</li>
<li><b>Meetings:</b> a clear recap of decisions and action items prevents repeat meetings. See <a href="/summarize/meeting-notes/">summarizing meeting notes</a>.</li>
<li><b>Email:</b> summarizing a long thread for a colleague who has just joined saves them half an hour. See <a href="/summarize/email/">summarizing emails</a>.</li>
<li><b>Reports and research:</b> turning a 40-page industry report into half a page your team will read.</li>
<li><b>Handover:</b> a summary of where a project stands is the most valuable document you can leave before a holiday.</li>
</ul>
<h2>Lead with the bottom line</h2>
<p>Many professional writing guides recommend putting the conclusion or request first - sometimes called BLUF, "bottom line up front". Compare:</p>
<div class="table-scroll"><table>
<tr><th>Buried</th><th>Bottom line first</th></tr>
<tr><td>"Following our analysis of Q2 data across all regions, and after several discussions with the sales leads, we have found a number of patterns..."</td><td>"Recommendation: shift 15% of the events budget to online campaigns. Q2 data shows online leads converted twice as often at lower cost."</td></tr>
</table></div>
<h2>A quick structure for any work summary</h2>
<ol class="checks">
<li><b>Bottom line:</b> the conclusion, decision needed or request.</li>
<li><b>Why:</b> two or three key facts that support it.</li>
<li><b>What happens next:</b> actions, owners, dates.</li>
<li><b>Where to find more:</b> link or attachment for detail.</li>
</ol>
<div class="example"><b>Example</b><p><i>Original (invented status update):</i> "This week we finished testing the new checkout on Android and found two minor layout issues, both now fixed. iOS testing started Wednesday and is about half done. The payment provider confirmed their sandbox will be down for maintenance on Monday, so we have moved the final test run to Tuesday."</p><p><i>Summary:</i> Checkout is on track: Android testing is done and fixed, iOS is half done, and the final test moves from Monday to Tuesday because of the payment provider's maintenance.</p></div>
<h2>Tips for summaries people will read</h2>
<ul>
<li>Write for one reader. What does this person need to decide or do?</li>
<li>Use numbers with context ("up 12% on last quarter"), not raw figures.</li>
<li>Cut jargon your reader does not share.</li>
<li>Keep it to one screen.</li>
</ul>
<h2>AI summaries at work</h2>
<p>AI can give you a fast first draft of a summary, but you are still accountable for what you send. Check figures, names and commitments against the source, and follow your organization's policy on which documents may be pasted into external tools - client, personal and confidential data often may not.</p>
<h2>Summaries in presentations</h2>
<p>The same principle applies to slides. Open with a single slide that states the conclusion and recommendation, then use the remaining slides as evidence. If someone senior has only five minutes, that first slide is your whole presentation - make sure it could stand on its own, and end with a short recap of decisions and next steps.</p>
<h2>How Text Summary fits in</h2>
<p>When you have a long article, report section or newsletter to get through between meetings, paste it into Text Summary on your iPhone or iPad. The Summary, Highlight and Keywords give you the essentials in seconds, the read-aloud button lets you listen on the go, and Summary Records keeps past results with their dates. Edit the result into your own words before you share it.</p>""",
     faq=[
        ("What does BLUF mean?", "Bottom line up front: start with the conclusion, recommendation or request, then give supporting detail."),
        ("How long should a summary for my manager be?", "Ideally readable in under a minute - a few lines or bullet points, with a link to the full document."),
        ("Can I paste company documents into AI tools?", "Only if your organization's policy allows it. When in doubt, ask, and remove confidential details."),
     ],
     related=["report", "email", "meeting-notes"]),

dict(key="writers", kind="k2", lang="en", path="/who-its-for/writers/", emoji="\U0001F58B\uFE0F",
     title="Summarizing for Writers: Synopses, Blurbs and Research",
     desc="How writers and bloggers use summaries: one-line pitches, synopses, blurbs, meta descriptions, research notes and checking that a draft says what you meant.",
     h1="Summarizing for writers",
     intro="Writers summarize constantly: pitching a story, condensing research, writing a blurb or a meta description, or checking whether a draft actually makes its point. Each needs a slightly different kind of summary.",
     body="""<h2>The summaries writers need</h2>
<div class="table-scroll"><table>
<tr><th>Type</th><th>Typical length</th><th>Purpose</th></tr>
<tr><td>Logline or one-line pitch</td><td>One sentence</td><td>Say what the work is about and why it is interesting</td></tr>
<tr><td>Synopsis</td><td>Often one to two pages for a novel, but follow each agent's guidelines</td><td>Show the full story, including the ending</td></tr>
<tr><td>Back-cover blurb</td><td>Roughly 100-200 words</td><td>Hook readers without spoiling the ending</td></tr>
<tr><td>Article dek or standfirst</td><td>One or two sentences</td><td>Tell readers what they will get from the piece</td></tr>
<tr><td>Meta description</td><td>About 150-160 characters</td><td>Summarize a web page for search results</td></tr>
</table></div>
<p>Note the difference between a synopsis and a blurb: a synopsis reveals everything, including the ending; a blurb sells the premise and withholds the resolution.</p>
<h2>Summarize your own draft</h2>
<p>One of the best revision tests is to write a short summary of your draft <b>without looking at it</b>. If you struggle, the piece may not have a clear center yet. Then compare the summary with the draft: every section should serve the point you just wrote down. Sections that do not are candidates for cutting.</p>
<p>Another useful test is to run your draft through a summarizer and see what comes back. If the Highlight or key sentences are not what you think your piece is about, readers may miss your point too.</p>
<h2>Summaries for research</h2>
<ol class="checks">
<li>Summarize each source in your own words as you read, with the full citation.</li>
<li>Mark exact quotes clearly so you never confuse them with your paraphrase later.</li>
<li>Note page numbers or URLs and the date you accessed them.</li>
<li>Write one line on how the source fits your piece.</li>
</ol>
<p>Keeping quotes and summaries separate from the start is the easiest way to avoid accidental plagiarism. See <a href="/guides/summarize-without-plagiarism/">summarizing without plagiarism</a>.</p>
<div class="example"><b>Example</b><p><i>Original (invented story premise):</i> "After her grandfather dies, a sound engineer inherits his collection of old tape recordings and discovers that one of them captures a conversation about a fire that destroyed the town's mill fifty years earlier - a fire everyone was told was an accident."</p><p><i>One-line pitch:</i> A sound engineer finds a tape in her late grandfather's collection suggesting her town's famous mill fire was no accident.</p></div>
<h2>Tips for tight summaries</h2>
<ul>
<li>Use concrete nouns and active verbs; cut adjectives first.</li>
<li>Name the central conflict or question.</li>
<li>For pitches, state what is at stake.</li>
<li>Count: use a <a href="/word-counter/">word and character counter</a> when there is a hard limit.</li>
</ul>
<h2>Summarizing interviews and sources</h2>
<p>After an interview, write a short summary while it is fresh: the three most important things the person said, any facts you need to verify, and the best direct quotes with time stamps. Mark clearly which lines are quotes and which are your paraphrase. This makes drafting faster and protects you from misquoting someone later.</p>
<h2>How Text Summary fits in</h2>
<p>Paste a draft, an interview transcript or research notes into Text Summary on iPhone or iPad to see a Summary, a Highlight and Keywords. The Highlight is a handy sanity check on whether your main point comes through, and the Keywords can suggest tags or search terms. Use it as a mirror, not a ghostwriter - your pitch and blurb should still sound like you.</p>""",
     faq=[
        ("What is the difference between a synopsis and a blurb?", "A synopsis summarizes the whole story including the ending, usually for agents or editors. A blurb is marketing copy that hooks readers without spoilers."),
        ("How long is a meta description?", "Search engines usually show around 150-160 characters, so aim for a complete summary within that range."),
        ("How can summarizing help me edit?", "If you cannot summarize your draft in one or two sentences, its focus may be unclear; sections that do not serve the summary can often go."),
     ],
     related=["tldr-meaning", "summary-vs-paraphrase", "how-to-find-keywords"]),

dict(key="teachers", kind="k2", lang="en", path="/who-its-for/teachers/", emoji="\U0001F34E",
     title="Teaching Summary Writing: Activities and Tips for Teachers",
     desc="How teachers can teach summary writing: classroom activities, a simple rubric, scaffolds for different levels, and how to discuss AI summarizers with students.",
     h1="Summarizing for teachers",
     intro="Summarizing is a core reading and writing skill, and one students often find harder than expected. These ideas help you teach it step by step and talk honestly with students about AI summarizers.",
     body="""<h2>Why students struggle with summaries</h2>
<p>Students commonly copy sentences, include every detail, add their own opinion, or miss the main idea entirely. Underneath, these are two skills: <b>identifying what matters</b> and <b>restating it in new words</b>. Teaching them separately helps.</p>
<h2>Classroom activities</h2>
<ol class="checks">
<li><b>Headline it:</b> students write a headline of eight words or fewer for a paragraph. It forces them to find the main idea.</li>
<li><b>Shrinking summary:</b> summarize a text in 50 words, then 25, then 10. Discuss what was cut at each step.</li>
<li><b>Keep, cut, combine:</b> give students a paragraph and have them mark sentences as essential, supporting or cuttable.</li>
<li><b>Somebody-Wanted-But-So-Then:</b> a classic frame for narrative texts that walks younger students through character, goal, problem, solution and outcome.</li>
<li><b>Hide the text:</b> students read, close the book and write what they remember, then check and correct.</li>
<li><b>Compare summaries:</b> show two or three summaries of the same text and let students judge which is best and why.</li>
</ol>
<h2>A simple rubric</h2>
<div class="table-scroll"><table>
<tr><th>Criterion</th><th>Strong summary</th></tr>
<tr><td>Main idea</td><td>States the central point accurately, early</td></tr>
<tr><td>Key support</td><td>Includes the important points, not minor details</td></tr>
<tr><td>Own words</td><td>Paraphrased; any quote is marked and cited</td></tr>
<tr><td>Neutrality</td><td>No personal opinion; ideas attributed to the author</td></tr>
<tr><td>Concision</td><td>Within the length limit, no repetition</td></tr>
</table></div>
<div class="example"><b>Example</b><p><i>Original (invented class text):</i> "Bees are important for many crops. As they move from flower to flower collecting nectar, they carry pollen, which plants need to produce fruit and seeds. When bee numbers fall, farmers may get smaller harvests."</p><p><i>Student summary model:</i> Bees help crops grow by carrying pollen between flowers, so fewer bees can mean smaller harvests.</p></div>
<h2>Talking about AI summarizers</h2>
<p>Students will meet AI summarizers whether or not they are allowed in your class. Helpful conversations include:</p>
<ul>
<li><b>Make the policy explicit</b> for each task: allowed, allowed with disclosure, or not allowed.</li>
<li><b>Critique AI output together.</b> Have students compare an AI summary with the source and find what is missing, distorted or added. This builds exactly the judgment a summary requires.</li>
<li><b>Grade the process</b> as well as the product - annotations, drafts and reflections show understanding.</li>
<li><b>Discuss citation:</b> the original author is always the source, whatever tool helped.</li>
</ul>
<h2>Differentiating</h2>
<p>For younger or less confident readers, provide sentence starters ("The text is mainly about...", "The author explains that...") and shorter texts with clear structure. For advanced students, use argumentative texts with counterarguments, or ask for summaries of a fixed length.</p>
<h2>Giving feedback on summaries</h2>
<p>Focused feedback works better than marking every error. Ask students to underline their main-idea sentence and check it first; if it is wrong, the rest will be too. Then highlight any copied phrases and any opinions that slipped in. Having students revise one summary using your feedback teaches more than writing several new ones.</p>
<h2>How Text Summary fits in</h2>
<p>On an iPhone or iPad, Text Summary produces a Summary, a Highlight and Keywords from any pasted text. That three-part result can be a useful classroom prompt: does the Highlight match the main idea your students found? Are the Keywords the right ones? Used for comparison and discussion, it supports the skill rather than replacing it. Follow your school's policies on student use of AI tools.</p>""",
     faq=[
        ("At what age can students learn to summarize?", "Simple retelling starts early; structured summarizing of informational texts is often taught in later primary school and refined through secondary school."),
        ("How do I stop students copying sentences?", "Have them write summaries with the text hidden, then check accuracy afterwards."),
        ("Should students be allowed to use AI summarizers?", "That depends on your school's policy and your learning goals. Being explicit for each task is more effective than a blanket rule."),
     ],
     related=["how-to-write-a-summary", "check-ai-summaries", "students"]),

dict(key="language-learners", kind="k2", lang="en", path="/who-its-for/language-learners/", emoji="\U0001F30D",
     title="Summarizing for Language Learners: Read and Write Better",
     desc="How language learners can use summaries to read longer texts, build vocabulary and practise writing in English, with level-based tips and useful phrases.",
     h1="Summarizing for language learners",
     intro="Summarizing is a powerful exercise when you are learning a language: it combines reading comprehension, vocabulary and writing in one task. It is also a common question type in many language exams.",
     body="""<h2>Why summarizing helps you learn</h2>
<ul>
<li><b>Comprehension:</b> you cannot summarize what you did not understand, so it shows you honestly where the gaps are.</li>
<li><b>Vocabulary:</b> restating ideas forces you to use synonyms and new structures.</li>
<li><b>Writing:</b> a summary is short, focused writing practice with a clear model - the original text.</li>
<li><b>Exams:</b> many language and university entrance exams include summary or integrated reading-writing tasks.</li>
</ul>
<h2>A method for learners</h2>
<ol class="checks">
<li><b>Choose the right text.</b> Slightly above your level, short enough to read twice.</li>
<li><b>First read: gist only.</b> Do not use a dictionary. What is it about?</li>
<li><b>Second read: details.</b> Look up only the words you need to understand the main points.</li>
<li><b>Find the main idea</b> and write it in one simple sentence.</li>
<li><b>Write the summary</b> with the text closed, in sentences you are confident about.</li>
<li><b>Compare and correct.</b> Check meaning against the text and grammar with a teacher, partner or reference.</li>
<li><b>Keep a vocabulary list</b> of new words and phrases you used.</li>
</ol>
<h2>Useful phrases for summaries in English</h2>
<div class="table-scroll"><table>
<tr><th>Purpose</th><th>Phrases</th></tr>
<tr><td>Introduce the text</td><td>The article / text is about... ; In this essay, the author...</td></tr>
<tr><td>Report ideas</td><td>The author argues / explains / suggests / points out that...</td></tr>
<tr><td>Add a point</td><td>She also notes that... ; In addition, ...</td></tr>
<tr><td>Contrast</td><td>However, ... ; On the other hand, ...</td></tr>
<tr><td>Conclude</td><td>The author concludes that... ; Overall, the text shows...</td></tr>
</table></div>
<div class="example"><b>Example</b><p><i>Original (invented text):</i> "Many people think learning a language as an adult is almost impossible. In fact, adults often learn grammar and vocabulary faster than children at first, because they can use strategies and study on purpose. Children tend to have an advantage mainly in pronunciation over the long term."</p><p><i>Summary:</i> The text explains that adults can learn languages well and often progress faster than children at first, although children usually develop better pronunciation in the long run.</p></div>
<h2>Tips by level</h2>
<p><b>Beginner:</b> summarize very short texts in two or three simple sentences. Using some words from the text is fine at this stage.</p>
<p><b>Intermediate:</b> aim to rephrase most ideas, use linking words, and keep to a word limit.</p>
<p><b>Advanced:</b> summarize argumentative texts accurately, with neutral reporting verbs and no personal opinion.</p>
<h2>Common mistakes for learners</h2>
<ul>
<li>Translating word by word in your head instead of thinking about the meaning.</li>
<li>Copying long phrases because they sound correct, which hides what you really understood.</li>
<li>Adding opinions with "I think", which a summary should not include.</li>
<li>Forgetting linking words, so the summary reads like a list.</li>
<li>Writing too much: choose the main points, then stop and check your grammar.</li>
</ul>
<h2>Using an app as a check</h2>
<p>Text Summary's app interface is in English. After you write your own English summary, you can paste the original English text into the app and compare your version with its Summary, Highlight and Keywords. Did you find the same main point? Did the Keywords include words you should learn? The read-aloud button also lets you hear the summary, which helps with listening and pronunciation. Do your own summary first - that is where the learning happens.</p>""",
     faq=[
        ("Should I summarize in my native language or in English?", "For language practice, write in the language you are learning. Summarizing an English text in your own language can help check comprehension, but it is a different skill."),
        ("Can I copy words from the original?", "At beginner level, some copying is fine. As you progress, try to rephrase, keeping only key terms that have no simple synonym."),
        ("How often should I practise summarizing?", "A short summary a few times a week builds the skill faster than one long session."),
     ],
     related=["summary-vs-paraphrase", "how-to-write-a-summary", "how-to-find-keywords"]),
]

# ---------------------------------------------------------------- k3: guides
PAGES += [
dict(key="how-to-write-a-summary", kind="k3", lang="en", path="/guides/how-to-write-a-summary/", emoji="\U0001F9ED",
     title="How to Write a Summary: 7 Steps With an Example",
     desc="How to write a summary in seven clear steps: read for the main idea, find key points, write in your own words and check it. With an example and common mistakes.",
     h1="How to write a summary",
     intro="A summary is a short, accurate restatement of a text's main idea and key points in your own words. The method below works for almost anything, from a news article to a textbook chapter.",
     body="""<h2>What makes a good summary</h2>
<p>A good summary is <b>accurate</b> (it does not change the meaning), <b>complete</b> (it covers the main idea and the key supporting points), <b>concise</b> (no examples, repetition or minor detail), <b>neutral</b> (no opinions of your own) and written in <b>your own words</b>. It should make sense to someone who has not read the original.</p>
<h2>Seven steps</h2>
<ol class="checks">
<li><b>Know your purpose and limit.</b> Who is the summary for, and how long can it be?</li>
<li><b>Read the whole text once</b> to understand it as a whole. Do not take notes yet.</li>
<li><b>Find the main idea.</b> Ask: what is the one thing the author wants me to understand? Write it in one sentence.</li>
<li><b>Identify the key points.</b> Reread and mark the ideas that support the main idea - usually one per section or paragraph group.</li>
<li><b>Write without looking.</b> Close the text and write the main idea followed by the key points in your own words. This prevents copying.</li>
<li><b>Revise for length and flow.</b> Cut anything not essential, combine related points and add linking words.</li>
<li><b>Check against the source.</b> Is every statement accurate? Have you added anything that is not there? Are any exact phrases quoted and cited?</li>
</ol>
<h2>How to start a summary</h2>
<p>For academic or formal summaries, a common opening sentence names the author, title and main idea:</p>
<ul>
<li>"In <i>Title</i>, Author argues that..."</li>
<li>"Author's article <i>Title</i> (year) explains how..."</li>
<li>"This report from Organization finds that..."</li>
</ul>
<p>For notes or informal summaries, simply start with the main idea.</p>
<h2>What to leave out</h2>
<div class="table-scroll"><table>
<tr><th>Usually cut</th><th>Why</th></tr>
<tr><td>Examples, stories, anecdotes</td><td>They illustrate a point; keep the point</td></tr>
<tr><td>Repetition</td><td>The author may say the same thing several ways</td></tr>
<tr><td>Detailed statistics</td><td>Keep only the number that carries the finding</td></tr>
<tr><td>Long quotes</td><td>Paraphrase; quote only what cannot be reworded</td></tr>
<tr><td>Your opinion</td><td>Belongs in a response or review, not a summary</td></tr>
</table></div>
<div class="example"><b>Example</b><p><i>Original (invented passage):</i> "Libraries are no longer just places to borrow books. Many now lend tools, offer free internet access and run classes on everything from job applications to coding. For people without a computer at home, the library may be the only place to fill in online forms or search for work. As services move online, these roles are becoming more important, not less."</p><p><i>Summary:</i> Libraries have expanded beyond lending books to provide internet access, classes and other services, which are increasingly vital for people without home computers as more services move online.</p></div>
<h2>Common mistakes</h2>
<ul>
<li>Following the text paragraph by paragraph, producing a shortened copy.</li>
<li>Changing a few words in the original sentences (too close to the source).</li>
<li>Missing the main idea because the text opens with a story.</li>
<li>Adding interpretation, judgment or outside information.</li>
<li>Ignoring the word limit.</li>
</ul>
<h2>Tools that can help</h2>
<p>A word counter helps you hit the limit, and our free <a href="/summarizer/">online summarizer</a> shows which sentences carry the most information, a useful map for step 4. For a fresh AI draft on iPhone or iPad, Text Summary returns a Summary, a Highlight and Keywords; compare it with your own and check it against the source. If the summary is for a class, follow your school's rules on AI tools.</p>""",
     faq=[
        ("How do I find the main idea of a text?", "Look at the title, the introduction and the conclusion, and ask what every paragraph is supporting. Try to state it in one sentence."),
        ("Can a summary include quotes?", "A short quote is fine if it is essential and cited, but most of a summary should be in your own words."),
        ("Should a summary have a conclusion?", "It should include the author's conclusion. It does not need a separate concluding paragraph of your own."),
        ("What tense should I use?", "Present tense is standard for reporting what a text says: the author argues, the study finds."),
     ],
     related=["how-long-should-a-summary-be", "summary-vs-paraphrase", "summarize-without-plagiarism"]),

dict(key="summary-vs-paraphrase", kind="k3", lang="en", path="/guides/summary-vs-paraphrase/", emoji="\U0001F501",
     title="Summary vs Paraphrase vs Quote: Differences and Examples",
     desc="Summary vs paraphrase: what each one is, how long it should be, when to use it and how to cite it, with side-by-side examples and a quick comparison table.",
     h1="Summary vs paraphrase (and quote)",
     intro="Summarizing, paraphrasing and quoting are the three ways to use someone else's ideas in your writing. They differ in length, wording and purpose, and all three need a citation.",
     body="""<h2>The short answer</h2>
<p>A <b>summary</b> condenses the main ideas of a whole text, or a large part of it, into a much shorter version in your own words. A <b>paraphrase</b> restates a specific passage in your own words at roughly the same level of detail, so it is often about as long as the original. A <b>quote</b> reproduces the exact words in quotation marks.</p>
<h2>Side-by-side comparison</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Summary</th><th>Paraphrase</th><th>Quote</th></tr>
<tr><td>Covers</td><td>Main ideas of a whole text or section</td><td>One passage or idea</td><td>Exact words</td></tr>
<tr><td>Length</td><td>Much shorter than the original</td><td>Roughly the same length</td><td>Identical</td></tr>
<tr><td>Wording</td><td>Your own</td><td>Your own</td><td>The author's, in quotation marks</td></tr>
<tr><td>Detail</td><td>Main points only</td><td>All the ideas in the passage</td><td>Everything</td></tr>
<tr><td>Citation needed?</td><td>Yes</td><td>Yes</td><td>Yes, often with page number</td></tr>
</table></div>
<h2>The same passage three ways</h2>
<div class="example"><b>Example</b><p><i>Original (invented):</i> "Remote work has given many employees more control over their schedules, but it has also blurred the line between work and home. Without a commute to mark the end of the day, some people find themselves checking messages late into the evening, which can make it harder to rest."</p><p><i>Summary:</i> Remote work increases flexibility but can make it harder to switch off.</p></div>
<p><b>Paraphrase:</b> Working from home lets many people decide when they work, yet it can also mix up their professional and private lives. With no journey home to close the working day, some employees keep reading work messages at night and struggle to recover.</p>
<p><b>Quote:</b> The author notes that remote work "has also blurred the line between work and home."</p>
<h2>When to use which</h2>
<ul>
<li><b>Summarize</b> when you need the gist of a source - for background, a literature review or to compare authors.</li>
<li><b>Paraphrase</b> when one specific idea or explanation matters and you want to explain it in detail in your own voice.</li>
<li><b>Quote</b> when the exact wording matters: a definition, a striking phrase, or language you are analyzing.</li>
</ul>
<p>Most academic writing relies mainly on summary and paraphrase, with quotes used sparingly.</p>
<h2>Patchwriting: the common trap</h2>
<p>Replacing a few words with synonyms while keeping the original sentence structure is not a paraphrase. It is sometimes called <b>patchwriting</b>, and many institutions treat it as plagiarism even with a citation. A real paraphrase changes both the words and the structure. The most reliable way to avoid patchwriting is to close the source, write from understanding and then check your version against the original. More in <a href="/guides/summarize-without-plagiarism/">how to summarize without plagiarism</a>.</p>
<h2>Do both need citations?</h2>
<p>Yes. Summarizing or paraphrasing changes the words, not the ownership of the ideas. Cite the original author in the style your course or publication requires. Some styles, such as APA, recommend page numbers for paraphrases where helpful, and require them for quotes.</p>
<h2>Where tools fit</h2>
<p>Text Summary on iPhone and iPad is a summarizer, not a paraphrasing tool: it condenses your text into a short Summary, a Highlight and Keywords. If you use any AI output in your work, check it against the source, cite the original and follow your institution's rules on AI.</p>""",
     faq=[
        ("Is a paraphrase shorter than the original?", "Not necessarily. A paraphrase keeps all the ideas of the passage, so it is often about the same length. A summary is the shorter one."),
        ("Do I need to cite a summary?", "Yes. Any time you use someone else's ideas, whether summarized, paraphrased or quoted, you need a citation."),
        ("Is changing a few words enough to paraphrase?", "No. Swapping synonyms while keeping the structure is patchwriting and can count as plagiarism."),
     ],
     related=["summarize-without-plagiarism", "how-to-write-a-summary", "essay"]),

dict(key="how-long-should-a-summary-be", kind="k3", lang="en", path="/guides/how-long-should-a-summary-be/", emoji="\U0001F4CF",
     title="How Long Should a Summary Be? Word Counts and Rules",
     desc="How long should a summary be? Rules of thumb by text type, from one-sentence summaries to executive summaries and abstracts, plus how to cut or expand a draft.",
     h1="How long should a summary be?",
     intro="There is no single correct length, but there are reliable rules of thumb. The right length depends on the original text, your purpose and, above all, any limit you have been given.",
     body="""<h2>Rule one: a given limit always wins</h2>
<p>If your teacher, editor, journal or platform specifies a length, use it. Everything below is guidance for when no limit is set.</p>
<h2>The general rule of thumb</h2>
<p>A common guideline is that a summary is roughly <b>10-25% of the original</b>. Shorter texts tend to sit at the higher end - you cannot summarize a 200-word paragraph in 20 words without losing meaning - while long texts such as books or reports can be summarized in a much smaller share.</p>
<h2>Typical lengths by type</h2>
<div class="table-scroll"><table>
<tr><th>Summary type</th><th>Typical length</th></tr>
<tr><td>One-sentence summary or TL;DR</td><td>15-40 words</td></tr>
<tr><td>News story summary</td><td>1-3 sentences</td></tr>
<tr><td>Article or essay summary</td><td>One paragraph, roughly 100-250 words</td></tr>
<tr><td>Research paper note</td><td>100-200 words</td></tr>
<tr><td>Academic abstract</td><td>Often 150-250 words; follow the journal or school</td></tr>
<tr><td>Book chapter summary</td><td>150-300 words</td></tr>
<tr><td>Executive summary</td><td>Commonly one page or less, often around 5-10% of the report</td></tr>
<tr><td>Meeting summary</td><td>Half a page of bullets</td></tr>
</table></div>
<p>Use our <a href="/word-counter/">word counter</a> to compare your summary with the original.</p>
<h2>Purpose changes length</h2>
<ul>
<li><b>Deciding whether to read something:</b> one or two sentences.</li>
<li><b>Study notes:</b> enough detail to answer exam questions without the original.</li>
<li><b>Briefing someone:</b> as short as possible while still letting them act.</li>
<li><b>Literature review:</b> varies; key studies get more space than peripheral ones.</li>
</ul>
<h2>If your summary is too long</h2>
<ol class="checks">
<li>Delete examples and anecdotes.</li>
<li>Merge points that say similar things.</li>
<li>Cut background the reader already has.</li>
<li>Replace phrases with single words ("due to the fact that" becomes "because").</li>
<li>Remove hedges and filler ("it is interesting to note that").</li>
</ol>
<h2>If it is too short</h2>
<p>Check that you have included each major supporting point, the author's conclusion and any important qualification. A summary that only states the topic ("This article is about climate policy") is a description, not a summary.</p>
<div class="example"><b>Example</b><p><i>Original (invented, 70 words):</i> "Walking meetings are becoming popular in some offices. Instead of sitting in a conference room, two or three colleagues discuss a topic while walking outside. Supporters say people feel more relaxed and speak more openly, and that the movement helps them think. The format works less well for large groups, for meetings that need screens or documents, or for colleagues with limited mobility."</p><p><i>Summary (about 30 words):</i> Walking meetings can make small discussions more relaxed and open, but they suit large groups, document-heavy topics or colleagues with limited mobility poorly.</p></div>
<h2>Length in sentences</h2>
<p>If you think in sentences rather than words, a useful pattern is one sentence for the main idea, one sentence per key supporting point, and one for the conclusion. For a typical article with three key points, that gives a five-sentence summary - usually the right size for notes, emails and short assignments. If a single supporting point needs two sentences to make sense, that is fine; just avoid adding examples to fill space.</p>
<h2>Using an app</h2>
<p>Text Summary on iPhone and iPad writes a short Summary paragraph plus a one-line Highlight, which gives you two lengths at once: the Highlight works as a one-sentence version and the Summary as a paragraph. If you need a specific word count, edit the result and check it with a counter, and verify the content against the original.</p>""",
     faq=[
        ("How many words should a summary of a 1,000-word article be?", "Usually around 100-250 words, unless you have been given a limit."),
        ("Can a summary be one sentence?", "Yes. A one-sentence summary stating the main idea and key reason is useful for notes, emails and TL;DRs."),
        ("Is a summary ever longer than 25% of the original?", "Sometimes, for very short or very dense texts. If it gets close to half, you are probably paraphrasing rather than summarizing."),
     ],
     related=["how-to-write-a-summary", "tldr-meaning", "how-to-write-an-abstract"]),

dict(key="extractive-vs-abstractive", kind="k3", lang="en", path="/guides/extractive-vs-abstractive/", emoji="\U0001F916",
     title="Extractive vs Abstractive Summarization Explained",
     desc="Extractive vs abstractive summarization in plain English: how each AI method works, examples, strengths, weaknesses and which kind of summarizer to use when.",
     h1="Extractive vs abstractive summarization",
     intro="Automatic summarizers work in one of two broad ways: they either pick existing sentences from the text, or write new ones. Knowing the difference helps you choose the right tool and spot its typical errors.",
     body="""<h2>Extractive summarization</h2>
<p>An <b>extractive</b> summarizer selects the most important sentences from the original and puts them together, usually in their original order. It does not write anything new. Classic methods score sentences by features such as how often their words appear across the text, their position, or how similar they are to other sentences, then keep the top-ranked ones.</p>
<p>Our free <a href="/summarizer/">online summarizer</a> is extractive: it ranks sentences by the important words they contain and runs entirely in your browser.</p>
<h2>Abstractive summarization</h2>
<p>An <b>abstractive</b> summarizer generates a new text that expresses the main ideas, much as a person would. Modern abstractive summarizers are based on large language models trained on vast amounts of text. They can merge ideas from different parts of a document, rephrase, and simplify.</p>
<p>The Text Summary app for iPhone and iPad is abstractive: its AI writes a new Summary in fresh wording and adds a Highlight and Keywords.</p>
<h2>Comparison</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Extractive</th><th>Abstractive</th></tr>
<tr><td>Output</td><td>Original sentences, selected</td><td>New sentences, generated</td></tr>
<tr><td>Wording</td><td>Exactly as in the source</td><td>Rephrased</td></tr>
<tr><td>Readability</td><td>Can feel choppy or lack context</td><td>Usually smooth and connected</td></tr>
<tr><td>Typical error</td><td>Misses ideas spread across sentences; dangling references like "this"</td><td>Can state things the source does not say, or blur nuance</td></tr>
<tr><td>Traceability</td><td>Easy: every sentence is in the source</td><td>Harder: needs checking against the source</td></tr>
<tr><td>Compute</td><td>Light; can run in a browser</td><td>Heavier; usually uses large AI models</td></tr>
</table></div>
<div class="example"><b>Example</b><p><i>Original (invented):</i> "The museum will close for renovation in January. The work includes a new roof and better climate control for the galleries. During the closure, part of the collection will travel to partner museums. The museum expects to reopen the following spring."</p><p><i>Extractive:</i> "The museum will close for renovation in January. The museum expects to reopen the following spring."<br><i>Abstractive:</i> The museum is closing from January until the following spring for a new roof and climate upgrades, lending part of its collection to partner museums meanwhile.</p></div>
<h2>Which should you use?</h2>
<ul>
<li><b>Use extractive</b> when you need exact wording you can quote and trace, when the text is well structured, or when privacy matters and you want processing on your own device.</li>
<li><b>Use abstractive</b> when you want a readable paragraph, a single key takeaway, or a summary of loosely structured material such as notes or transcripts.</li>
</ul>
<h2>The hallucination problem</h2>
<p>Abstractive systems can produce statements that are fluent but not supported by the source - often called <b>hallucinations</b>. These may be small (a wrong number, a merged name) or larger (a conclusion the author never drew). Extractive summaries avoid invented content but can still mislead by leaving out context. Either way, check important details against the original. See <a href="/guides/check-ai-summaries/">how to check an AI summary</a>.</p>
<h2>Hybrid approaches</h2>
<p>Many practical systems combine both: they first find the most relevant passages, then generate a summary from them. As a reader, you can do the same thing manually - use key sentences to locate the core of a text, then write or generate a summary based on it.</p><p>Whichever method you use, the original text remains the authority: summaries help you decide what to read closely, not replace reading it.</p>
""",
     faq=[
        ("Is ChatGPT-style summarizing extractive or abstractive?", "Large language model summaries are abstractive: they generate new text rather than copying sentences."),
        ("Which type is more accurate?", "Extractive summaries never invent wording but can omit context; abstractive ones read better but can introduce errors. Both need checking for important uses."),
        ("Can an extractive summary be plagiarism?", "Its sentences are copied verbatim, so if you use them in your own work they must be quoted and cited."),
     ],
     related=["check-ai-summaries", "tldr-meaning", "how-to-write-a-summary"]),

dict(key="how-to-find-keywords", kind="k3", lang="en", path="/guides/how-to-find-keywords/", emoji="\U0001F511",
     title="How to Find Keywords in a Text: 6 Practical Methods",
     desc="How to find keywords in a text: six practical methods for spotting key terms in articles, papers and notes, for summaries, revision, tags and searches.",
     h1="How to find the keywords in a text",
     intro="Keywords are the few terms that carry a text's core concepts. Finding them helps you summarize, revise, tag documents and search for related sources.",
     body="""<h2>What counts as a keyword?</h2>
<p>A keyword is a word or short phrase that names a central concept, entity or topic of the text - "photosynthesis", "inflation target", "remote work". Good keywords are specific: "learning" is too broad, "spaced repetition" tells you what the text is actually about. They are usually nouns or noun phrases.</p>
<h2>Six methods</h2>
<ol class="checks">
<li><b>Check the obvious places.</b> Titles, headings, the first and last paragraphs, bold or italic terms, figure captions. Authors signal importance through structure.</li>
<li><b>Look for repetition.</b> Terms the author returns to again and again are usually central. Ignore common words like "the", "people" or "important".</li>
<li><b>Find defined terms.</b> Phrases like "is defined as", "refers to" or "known as" mark concepts the author considers essential.</li>
<li><b>Ask the summary test.</b> Write a one-sentence summary; the nouns you cannot remove without losing meaning are your keywords.</li>
<li><b>Look for named entities.</b> People, organizations, places, theories, methods and products that the text centers on.</li>
<li><b>Use existing keywords.</b> Research papers often list author keywords under the abstract. Use them as a starting point, but check they match what you need.</li>
</ol>
<h2>How many keywords?</h2>
<p>For most texts, <b>three to eight</b> is plenty. Academic journals commonly ask authors for around four to six. More than ten and you are probably listing topics mentioned in passing.</p>
<div class="example"><b>Example</b><p><i>Original (invented):</i> "Urban heat islands form when cities replace vegetation with asphalt and concrete, which absorb heat during the day and release it at night. As a result, city centers can stay noticeably warmer than surrounding rural areas. Planting street trees, creating green roofs and using lighter-colored paving are among the most common ways to reduce the effect."</p><p><i>Summary:</i> Cities stay warmer than rural areas because hard surfaces store heat, but trees, green roofs and lighter paving can reduce this.<br><i>Keywords:</i> urban heat island, asphalt and concrete, street trees, green roofs, light-colored paving.</p></div>
<h2>Uses for keywords</h2>
<div class="table-scroll"><table>
<tr><th>Purpose</th><th>How keywords help</th></tr>
<tr><td>Summarizing</td><td>A summary missing a key term has probably missed an idea</td></tr>
<tr><td>Revision</td><td>Each keyword becomes a flashcard or self-test prompt</td></tr>
<tr><td>Research</td><td>Combine keywords and synonyms to search databases</td></tr>
<tr><td>Organization</td><td>Tag notes, documents and references for later retrieval</td></tr>
<tr><td>Writing for the web</td><td>Shows which terms readers might search for</td></tr>
</table></div>
<h2>Keywords for searching</h2>
<p>When you use keywords to find sources, list synonyms and related terms for each concept ("remote work", "telework", "working from home") and combine concepts with AND, alternatives with OR. Many library databases also let you search phrases in quotation marks.</p>
<h2>Common mistakes</h2>
<ul>
<li>Choosing words that are frequent but generic.</li>
<li>Picking only single words when the concept is a phrase.</li>
<li>Copying author keywords without checking the body of the text.</li>
</ul>
<h2>Tools that help</h2>
<p>Our free <a href="/summarizer/">online summarizer</a> lists the most frequent meaningful words alongside the key sentences. The Text Summary app for iPhone and iPad returns a short list of Keywords with every Summary and Highlight, which is useful for flashcards and tags. In both cases, review the list: tools favor frequent terms, and the most important concept is not always the most repeated one.</p>""",
     faq=[
        ("What is the difference between a keyword and a topic?", "A topic is the general subject; keywords are the specific terms and concepts the text uses to discuss it."),
        ("How many keywords should an academic paper have?", "Journals typically ask for around four to six. Check the author guidelines for the exact number."),
        ("Can keywords be phrases?", "Yes. Short phrases such as 'climate adaptation' are often more precise than single words."),
     ],
     related=["how-to-write-an-abstract", "lecture-notes", "note-taking-methods"]),
]

PAGES += [
dict(key="how-to-write-an-abstract", kind="k3", lang="en", path="/guides/how-to-write-an-abstract/", emoji="\U0001F9FE",
     title="How to Write an Abstract: Structure, Length and Example",
     desc="How to write an abstract for a paper, thesis or conference: structure, typical 150-250 word length, informative vs descriptive types, an example and mistakes.",
     h1="How to write an abstract",
     intro="An abstract is a short, self-contained summary of your own research or paper. It is often the only part people read, so it must tell them clearly what you did, what you found and why it matters.",
     body="""<h2>What an abstract is (and is not)</h2>
<p>An abstract summarizes your whole work: purpose, method, results and conclusion. It is not an introduction, a teaser or a list of topics. Readers, reviewers and search databases use it to decide whether your work is relevant, so it has to stand on its own without references to the full text.</p>
<h2>Two main types</h2>
<div class="table-scroll"><table>
<tr><th>Type</th><th>What it does</th><th>Common in</th></tr>
<tr><td>Informative</td><td>Reports purpose, methods, main results and conclusions</td><td>Sciences, social sciences, most research papers</td></tr>
<tr><td>Descriptive</td><td>Describes what the work covers, without results</td><td>Some humanities papers, short reports</td></tr>
</table></div>
<p>Many journals also use <b>structured abstracts</b> with fixed headings such as Background, Methods, Results and Conclusions.</p>
<h2>A four-part structure</h2>
<ol class="checks">
<li><b>Purpose (1-2 sentences):</b> the problem and your research question or aim.</li>
<li><b>Method (1-2 sentences):</b> what you did - design, data, participants, materials.</li>
<li><b>Results (2-3 sentences):</b> the main findings, with key numbers where appropriate.</li>
<li><b>Conclusion (1-2 sentences):</b> what the results mean and why they matter, including an important limitation if relevant.</li>
</ol>
<h2>Length</h2>
<p>Abstracts are most often <b>150-250 words</b>, but limits vary widely between journals, conferences and universities, and some theses allow more. Always check the exact requirement and use a <a href="/word-counter/">word counter</a> before submitting.</p>
<div class="example"><b>Example</b><p><i>Abstract (invented study):</i> "Short breaks are often recommended during study sessions, but evidence on their timing is limited. We asked 120 university students to complete two 60-minute reading tasks, once with a 5-minute break at the midpoint and once without, in random order. Comprehension was measured with a 20-question test after each session. Scores were higher after the session with a break (mean 15.2 vs 13.9 correct). Because the study used a single type of task in one setting, further research should test whether the effect holds for other subjects and break lengths. A brief midpoint break may be a simple way to support comprehension during long reading sessions."</p></div>
<h2>Tips for writing it well</h2>
<ul>
<li><b>Write it last,</b> after the paper is finished, so it matches your actual results.</li>
<li><b>Lead with the problem,</b> not general background.</li>
<li><b>Be specific:</b> "scores improved by 9%" beats "scores improved substantially".</li>
<li><b>Use keywords</b> readers will search for, especially in the first sentences. See <a href="/guides/how-to-find-keywords/">how to find keywords</a>.</li>
<li><b>Avoid</b> citations, undefined abbreviations, figures and information not in the paper.</li>
<li>Check tense conventions in your field; many use past tense for methods and results and present tense for conclusions.</li>
</ul>
<h2>Common mistakes</h2>
<ul>
<li>Spending half the abstract on background.</li>
<li>Promising results ("we will show...") instead of stating them.</li>
<li>Claims stronger than the evidence supports.</li>
<li>Exceeding the word limit.</li>
</ul>
<h2>Can AI help?</h2>
<p>You can paste a near-final draft of your own paper into a summarizer such as Text Summary to see what a reader might take away - if the Highlight is not your main finding, your paper may not emphasize it clearly enough. But write the abstract yourself: it must be precise, and many journals and universities have rules on AI-generated text that require disclosure or forbid it. Never paste confidential or unpublished data into a tool your institution has not approved.</p>""",
     faq=[
        ("How long is an abstract?", "Typically 150-250 words, but always follow the limit set by your journal, conference or university."),
        ("Is an abstract the same as a summary?", "It is a specific kind of summary: written by the author, about their own work, following conventions of a field and publication."),
        ("Should an abstract include citations?", "Usually not. An abstract should stand on its own without references."),
        ("When should I write the abstract?", "Last, once the paper and its results are final."),
     ],
     related=["research-paper", "how-long-should-a-summary-be", "researchers"]),

dict(key="tldr-meaning", kind="k3", lang="en", path="/guides/tldr-meaning/", emoji="\U0001F4AC",
     title="TL;DR Meaning: What It Stands For and How to Use It",
     desc="TL;DR meaning explained: what it stands for, where it comes from, how to use it politely in emails and posts, and how to write a TL;DR that is actually useful.",
     h1="What does TL;DR mean?",
     intro="TL;DR stands for \"too long; didn't read\". It started as internet slang and is now widely used to label a short summary of a longer text, in posts, emails and documents.",
     body="""<h2>The two uses</h2>
<p><b>As a reaction:</b> someone replies "tl;dr" to a long post, meaning they did not read it because it was too long. This can come across as dismissive.</p>
<p><b>As a label:</b> the writer adds "TL;DR:" before a one- or two-sentence summary of their own text, so readers can get the point quickly. This is the more common and more useful use today, and it is how you will see it in emails, forum posts, documentation and project updates.</p>
<h2>Spelling and variations</h2>
<ul>
<li>TL;DR, TLDR, tl;dr and TL:DR are all used. TL;DR with the semicolon is the most common in writing.</li>
<li>Some people write "TL;DR version" or use alternatives such as "Summary", "In short" or "Key takeaway".</li>
<li>In formal or professional writing, "Summary" or "Bottom line" is often safer than TL;DR.</li>
</ul>
<h2>Where to put it</h2>
<p>Either at the <b>top</b> (most helpful: readers can stop there if it is all they need) or at the <b>bottom</b> (common in long posts, as a wrap-up). In work emails, a summary at the top is usually best.</p>
<h2>How to write a good TL;DR</h2>
<ol class="checks">
<li>State the main point or conclusion, not the topic. "TL;DR: we are moving the launch to May" beats "TL;DR: an update on the launch".</li>
<li>Include the action needed, if any: "Please approve the budget by Friday."</li>
<li>Keep it to one or two sentences, ideally under about 40 words.</li>
<li>Make it accurate - it should not oversell or change the meaning of the full text.</li>
<li>Write it after the main text, so it reflects what you actually wrote.</li>
</ol>
<div class="example"><b>Example</b><p><i>Original (invented post, condensed):</i> "I tested three ways of watering my balcony tomatoes this summer: daily by hand, a drip kit and self-watering pots. The drip kit used the least water but clogged twice. Hand watering worked but was a chore during heatwaves. The self-watering pots gave the most even growth and needed refilling only every few days."</p><p><i>TL;DR:</i> Self-watering pots worked best for my balcony tomatoes - even growth with little effort - while the drip kit saved water but clogged.</p></div>
<h2>TL;DR versus other summary formats</h2>
<div class="table-scroll"><table>
<tr><th>Format</th><th>Typical context</th><th>Length</th></tr>
<tr><td>TL;DR</td><td>Posts, chats, informal emails</td><td>1-2 sentences</td></tr>
<tr><td>Executive summary</td><td>Business reports</td><td>Up to a page</td></tr>
<tr><td>Abstract</td><td>Academic papers</td><td>Often 150-250 words</td></tr>
<tr><td>Key takeaways</td><td>Articles, presentations</td><td>3-5 bullets</td></tr>
</table></div>
<h2>Etiquette</h2>
<p>Adding a TL;DR to your own long message is considerate. Replying "tl;dr" to someone else's message can feel rude; if you need a summary, ask for one politely, or offer one yourself and check that you understood correctly.</p>
<h2>Where you will see TL;DR</h2>
<p>Besides forum posts and chats, TL;DR labels appear in project documentation, pull requests, product updates and newsletters. Some writers also use it in long social posts or blog articles, either as a short box at the top or a line at the end. Wherever it appears, the rule is the same: the TL;DR should let a busy reader understand the point and any action needed without reading the rest.</p>
<h2>Getting a TL;DR quickly</h2>
<p>When you have a long article and want the gist, the Highlight in the Text Summary app on iPhone and iPad works much like a TL;DR: one line with the most important point, alongside a longer Summary and Keywords. Check it against the source before you pass it on.</p>""",
     faq=[
        ("What does TL;DR stand for?", "Too long; didn't read. It is used either as a reaction to a long text or, more usefully, as a label for a short summary."),
        ("Is TL;DR rude?", "Replying 'tl;dr' to someone can be. Adding a TL;DR to your own long message is generally seen as helpful."),
        ("Can I use TL;DR in a work email?", "In informal workplaces, yes. In formal contexts, 'Summary' or 'Bottom line' is usually a better choice."),
     ],
     related=["email", "how-long-should-a-summary-be", "extractive-vs-abstractive"]),

dict(key="note-taking-methods", kind="k3", lang="en", path="/guides/note-taking-methods/", emoji="\U0001F4DD",
     title="5 Note-Taking Methods: Cornell, Outline, Mapping & More",
     desc="Compare five note-taking methods - Cornell, outline, mapping, charting and sentence method - and how to turn your notes into summaries you can learn from.",
     h1="Note-taking methods compared",
     intro="The way you take notes shapes how easy they are to summarize and review later. Here are five well-known methods, what each is good for, and how to turn notes into useful summaries.",
     body="""<h2>1. The Cornell method</h2>
<p>Developed at Cornell University, this method divides a page into three areas: a wide <b>notes</b> column on the right, a narrow <b>cue</b> column on the left and a <b>summary</b> section at the bottom. During the lecture or reading, you write notes on the right. Afterwards, you add questions or keywords in the cue column and write a short summary at the bottom. To review, cover the notes and answer the cues from memory.</p>
<p><b>Best for:</b> most subjects, especially when you want built-in self-testing and summaries.</p>
<h2>2. The outline method</h2>
<p>Main topics on the left, with subtopics and details indented beneath them. It is quick to read and produces a clear hierarchy.</p>
<p><b>Best for:</b> well-organized lectures and textbooks. <b>Less good for:</b> fast discussions that jump between topics.</p>
<h2>3. Mapping (mind maps, concept maps)</h2>
<p>Start with the central topic in the middle and branch out to related ideas, drawing links between them. Concept maps label the links ("causes", "is part of").</p>
<p><b>Best for:</b> topics where relationships matter, brainstorming and visual learners.</p>
<h2>4. The charting method</h2>
<p>A table with columns for categories you know in advance - for example, theories, key thinkers, strengths and weaknesses.</p>
<p><b>Best for:</b> comparing several items on the same features.</p>
<h2>5. The sentence method</h2>
<p>Each new idea gets its own numbered line or short sentence. It is simple and captures a lot, but it needs organizing afterwards.</p>
<p><b>Best for:</b> fast-paced content where you cannot predict the structure.</p>
<h2>Quick comparison</h2>
<div class="table-scroll"><table>
<tr><th>Method</th><th>Speed during class</th><th>Ease of review</th><th>Built-in summary</th></tr>
<tr><td>Cornell</td><td>Medium</td><td>High</td><td>Yes</td></tr>
<tr><td>Outline</td><td>Medium</td><td>High</td><td>No</td></tr>
<tr><td>Mapping</td><td>Medium</td><td>Medium</td><td>Partly (the center)</td></tr>
<tr><td>Charting</td><td>Fast if prepared</td><td>High for comparisons</td><td>No</td></tr>
<tr><td>Sentence</td><td>Fast</td><td>Low until organized</td><td>No</td></tr>
</table></div>
<h2>Handwriting or typing?</h2>
<p>Both work. Typing is faster but makes it tempting to transcribe word for word; some studies suggest that people who take notes by hand process the material more because they have to condense as they go. Whichever you use, the key is to put ideas in your own words rather than copying everything.</p>
<h2>From notes to summary</h2>
<ol class="checks">
<li>Review your notes within a day.</li>
<li>Fill gaps and fix unclear abbreviations.</li>
<li>Write the main question or theme at the top.</li>
<li>Summarize in a few sentences at the bottom, as in the Cornell method.</li>
<li>Add questions and keywords for self-testing.</li>
</ol>
<div class="example"><b>Example</b><p><i>Original notes (invented, sentence method):</i> "1. Water cycle = continuous movement of water. 2. Evaporation from oceans, lakes. 3. Condensation forms clouds. 4. Precipitation - rain, snow. 5. Collection in rivers, groundwater, back to sea."</p><p><i>Summary:</i> The water cycle moves water continuously through evaporation, condensation into clouds, precipitation and collection before it returns to the sea.</p></div>
<h2>Where an app fits</h2>
<p>If you type your notes, you can paste them into Text Summary on iPhone or iPad to get a Summary, a Highlight and Keywords, then use the Keywords as cues for self-testing. The result is saved in Summary Records with the date. Your own summary is still the best learning tool; use the app's version to compare and fill gaps. More in <a href="/summarize/lecture-notes/">summarizing lecture notes</a>.</p>""",
     faq=[
        ("Which note-taking method is best?", "There is no single best one. Cornell is a strong all-rounder; outline suits structured content, mapping suits connected ideas, charting suits comparisons."),
        ("Should I take notes by hand or on a laptop?", "Either works if you condense ideas into your own words. Avoid typing everything verbatim."),
        ("How often should I review my notes?", "Soon after class, then again at increasing intervals such as a few days and a week later."),
     ],
     related=["lecture-notes", "students", "how-to-find-keywords"]),

dict(key="check-ai-summaries", kind="k3", lang="en", path="/guides/check-ai-summaries/", emoji="\u2705",
     title="How to Check an AI Summary for Accuracy: Checklist",
     desc="AI summaries can miss nuance or invent details. Use this practical checklist to verify facts, numbers, quotes, attribution and tone against the original text.",
     h1="How to check an AI summary",
     intro="AI summarizers save time, but they can leave out key conditions, merge ideas or state things the source never said. A few minutes of checking catches most problems before they reach your notes, essay or inbox.",
     body="""<h2>Why AI summaries go wrong</h2>
<p>Abstractive AI summarizers generate new text based on patterns learned from huge amounts of writing. Most of the time the result is a fair condensation, but typical failure modes include:</p>
<ul>
<li><b>Omission:</b> leaving out an exception, a limitation or the other side of an argument.</li>
<li><b>Overstatement:</b> "may reduce" becomes "reduces"; a correlation becomes a cause.</li>
<li><b>Misattribution:</b> a critic's view is presented as the author's, or a quote is assigned to the wrong person.</li>
<li><b>Number errors:</b> wrong figures, units, dates or time periods.</li>
<li><b>Fabrication:</b> fluent statements that are simply not in the source, often called hallucinations.</li>
<li><b>Lost tone:</b> irony, humor or uncertainty flattened into neutral statements.</li>
</ul>
<h2>The checklist</h2>
<ol class="checks">
<li><b>Main idea:</b> does the summary's central point match the author's thesis? Find the sentence in the source that supports it.</li>
<li><b>Numbers and dates:</b> check every figure against the original, including units and time frames.</li>
<li><b>Names and quotes:</b> are people, organizations and quoted words exactly right?</li>
<li><b>Hedging:</b> did "might", "some", "preliminary" or "in this sample" survive?</li>
<li><b>Attribution:</b> are claims still credited to whoever made them?</li>
<li><b>Balance:</b> if the source presents several views, does the summary?</li>
<li><b>Nothing extra:</b> is every statement traceable to the source? Delete or verify anything that is not.</li>
<li><b>Fit for purpose:</b> is the length and detail right for how you will use it?</li>
</ol>
<div class="example"><b>Example</b><p><i>Original (invented):</i> "In a small pilot at two schools, students who used the new reading program read slightly more books over the term than those who did not. The researchers caution that the schools volunteered for the pilot and may differ from others."</p><p><i>Flawed AI-style summary:</i> "The new reading program makes students read more books."<br><i>Corrected summary:</i> In a small two-school pilot, students in the reading program read slightly more books, though the volunteer schools may not be typical.</p></div>
<h2>Quick techniques</h2>
<ul>
<li><b>Search the source</b> for key terms and numbers from the summary with your browser's or app's find function.</li>
<li><b>Read the conclusion and limitations</b> of the original - the parts AI most often compresses.</li>
<li><b>Compare with an extractive summary.</b> Our free <a href="/summarizer/">online summarizer</a> shows the key sentences in the source's own words; if the AI summary emphasizes something those sentences do not, take a closer look.</li>
<li><b>Ask yourself what is missing</b>, not only whether what is there is true.</li>
</ul>
<h2>When checking matters most</h2>
<div class="table-scroll"><table>
<tr><th>Low stakes</th><th>High stakes</th></tr>
<tr><td>Deciding whether to read an article</td><td>Anything you will cite or submit</td></tr>
<tr><td>Personal reminders</td><td>Health, legal or financial information</td></tr>
<tr><td>Getting the gist of a newsletter</td><td>Summaries shared with colleagues or clients</td></tr>
</table></div>
<p>For high-stakes uses, read the relevant parts of the original yourself, and for health, legal or financial decisions consult a qualified professional.</p>
<h2>Using Text Summary carefully</h2>
<p>Text Summary gives you a Summary, a Highlight and Keywords for any text you paste on iPhone or iPad. The Keywords are a quick first check - if an important concept from the original is missing, the summary may have skipped it. Use the checklist above before you rely on a result, cite the original source rather than the summary, and follow your school's or employer's rules on AI.</p>""",
     faq=[
        ("Are AI summaries reliable?", "They are often useful but not guaranteed to be accurate. Check important facts, numbers, quotes and conclusions against the source."),
        ("What is an AI hallucination in a summary?", "A fluent statement that is not supported by the source text - for example a made-up figure or a conclusion the author never drew."),
        ("Can I cite an AI summary?", "Cite the original work you summarized. Some institutions also require you to disclose AI assistance."),
     ],
     related=["extractive-vs-abstractive", "summarize-without-plagiarism", "research-paper"]),

dict(key="summarize-without-plagiarism", kind="k3", lang="en", path="/guides/summarize-without-plagiarism/", emoji="\U0001F6E1\uFE0F",
     title="How to Summarize Without Plagiarizing: A Practical Guide",
     desc="How to summarize a source without plagiarism: write from understanding, avoid patchwriting, cite properly and use AI tools within your institution's rules.",
     h1="How to summarize without plagiarism",
     intro="Summarizing someone else's work is legitimate and expected in academic and professional writing, as long as the words are yours and the credit is theirs. These habits keep your summaries clearly on the right side of the line.",
     body="""<h2>What counts as plagiarism in a summary?</h2>
<p>Plagiarism means presenting someone else's words or ideas as your own. In summaries, it most often happens in three ways:</p>
<ul>
<li><b>No citation:</b> summarizing a source's ideas without naming it.</li>
<li><b>Copied wording:</b> reusing phrases or sentences without quotation marks, even if the source is cited.</li>
<li><b>Patchwriting:</b> keeping the original sentence structure and swapping in synonyms.</li>
</ul>
<p>Submitting text generated by an AI tool as your own writing may also break academic integrity rules, depending on your institution.</p>
<h2>A method that prevents copying</h2>
<ol class="checks">
<li><b>Read until you understand.</b> You cannot summarize in your own words what you cannot explain.</li>
<li><b>Take notes in your own words,</b> and mark any exact phrase you copy with quotation marks and a page number.</li>
<li><b>Close the source</b> and write the summary from your notes and memory.</li>
<li><b>Compare with the original</b> for accuracy and for accidental echoes of its wording.</li>
<li><b>Cite the source</b> in the required style, in the text and in your reference list.</li>
</ol>
<h2>Patchwriting versus a real summary</h2>
<div class="example"><b>Example</b><p><i>Original (invented):</i> "Community gardens can strengthen neighborhoods by giving residents a shared space to meet, cooperate and take pride in their surroundings."</p><p><i>Patchwriting (avoid):</i> Community gardens can reinforce neighborhoods by giving locals a common space to gather, collaborate and feel proud of their environment.<br><i>Genuine summary:</i> According to the author, community gardens help bring neighbors together.</p></div>
<p>The patchwritten version follows the original word by word. The summary condenses the idea and states it in a new structure, with attribution.</p>
<h2>Citing summaries</h2>
<div class="table-scroll"><table>
<tr><th>Situation</th><th>What to do</th></tr>
<tr><td>Summarizing a whole source</td><td>Cite the author and year (or your style's equivalent) and include it in the reference list</td></tr>
<tr><td>Summarizing a specific section</td><td>Add page or section numbers if your style recommends it</td></tr>
<tr><td>Keeping a distinctive phrase</td><td>Put it in quotation marks with a citation</td></tr>
<tr><td>Common knowledge</td><td>Widely known facts usually need no citation; when unsure, cite</td></tr>
</table></div>
<h2>Signal phrases help</h2>
<p>Phrases like "Smith argues that..." or "According to the report..." make it clear which ideas come from the source, and they make your own contribution easier to see. Use them at the start and, in longer summaries, remind the reader periodically.</p>
<h2>AI tools and academic integrity</h2>
<ul>
<li>Check your course or institution's policy before using AI summarizers for assessed work.</li>
<li>If AI use is allowed, follow any disclosure requirements.</li>
<li>Cite the original source, not the summarizing tool, for the ideas.</li>
<li>Verify the summary against the source - you are responsible for errors.</li>
<li>Remember that similarity checkers and teachers may flag text that does not sound like your writing.</li>
</ul>
<h2>Where Text Summary fits</h2>
<p>Text Summary on iPhone and iPad is designed to help you understand texts quickly: paste a reading and get a Summary, a Highlight and Keywords. Used that way - to grasp the main idea before you write your own summary from your notes - it supports learning. Copying its output into assessed work may not be allowed, so follow your institution's rules. See also <a href="/guides/summary-vs-paraphrase/">summary vs paraphrase</a>.</p><p>When in doubt about whether something needs a citation, ask your teacher or check your institution's academic integrity guidance; citing too much is rarely a problem, citing too little often is.</p>
""",
     faq=[
        ("Do I need to cite a summary if I used my own words?", "Yes. The words are yours but the ideas are the source's, so a citation is required."),
        ("What is patchwriting?", "Rewriting a passage by swapping words for synonyms while keeping its structure. Many institutions treat it as plagiarism."),
        ("Can a plagiarism checker detect AI summaries?", "Some tools try, with varying reliability. Regardless of detection, follow your institution's policy on AI use."),
     ],
     related=["summary-vs-paraphrase", "check-ai-summaries", "students"]),
]
