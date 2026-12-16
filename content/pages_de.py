# -*- coding: utf-8 -*-
"""German content pages for summarytext.app (26 pages: k1, k2, k3)."""

PAGES = []

# ---------------------------------------------------------------- k1: was zusammenfassen
PAGES += [
dict(key="article", kind="k1", lang="de", path="/de/zusammenfassen/artikel/", emoji="\U0001F4F0",
     title="Artikel zusammenfassen: Anleitung Schritt für Schritt",
     desc="So fasst du einen Artikel in fünf Schritten zusammen: These finden, Kernpunkte ordnen, Beispiele streichen und eine kurze, genaue Zusammenfassung schreiben.",
     h1="Einen Artikel zusammenfassen",
     intro="Eine gute Artikelzusammenfassung sagt in einem Bruchteil der Wörter, was der Text behauptet und warum. Hier ist eine verlässliche Methode für Magazinbeiträge, Blogartikel, Kommentare und Online-Erklärtexte.",
     body="""<h2>Zuerst das große Ganze lesen</h2>
<p>Lies den Artikel einmal komplett durch, ohne Notizen zu machen. Beim ersten Durchgang geht es nur um eine Frage: <b>Was will mir die Autorin oder der Autor sagen?</b> Überschriften und Zwischentitel helfen, sind aber oft auf Klicks getrimmt – die Schlagzeile ist also nicht automatisch die These. Suche den Satz, meist in den ersten Absätzen oder im Fazit, in dem die Hauptaussage direkt formuliert wird.</p>
<h2>Die Fünf-Schritte-Methode</h2>
<ol class="checks">
<li><b>These bestimmen.</b> Schreib sie in einem Satz und in eigenen Worten auf.</li>
<li><b>Stützende Punkte ordnen.</b> Notiere für jeden Abschnitt oder jede Absatzgruppe den einen Gedanken, den er beisteuert. Die meisten Artikel haben drei bis fünf.</li>
<li><b>Behauptung und Beleg trennen.</b> Statistiken, Zitate und Geschichten stützen einen Punkt; in die Zusammenfassung gehört der Punkt selbst.</li>
<li><b>Das Fazit festhalten.</b> Empfiehlt der Text etwas, sagt er etwas voraus oder lässt er eine Frage offen?</li>
<li><b>Schreiben und kürzen.</b> Verbinde These, stützende Punkte und Fazit zu einem Absatz und streiche jedes Wort, das keine Bedeutung trägt.</li>
</ol>
<h2>Was bleibt und was rausfliegt</h2>
<div class="table-scroll"><table>
<tr><th>Behalten</th><th>Streichen</th></tr>
<tr><td>Hauptargument oder zentrales Ergebnis</td><td>Anekdoten und Einstiegsszenen</td></tr>
<tr><td>Wichtigste Gründe und Belege</td><td>Weitere Beispiele für denselben Punkt</td></tr>
<tr><td>Fazit oder Empfehlung des Textes</td><td>Lange Zitate und bekanntes Hintergrundwissen</td></tr>
<tr><td>Autor und Medium, falls du zitierst</td><td>Deine eigene Meinung (außer bei einer Stellungnahme)</td></tr>
</table></div>
<h2>Wie lang sollte eine Artikelzusammenfassung sein?</h2>
<p>Als Faustregel gelten <b>etwa 10–25 % des Originals</b>. Aus einer Reportage mit 1.500 Wörtern werden so 150–300 Wörter, während eine kurze Notiz für dich selbst auch zwei, drei Sätze haben kann. Gibt eine Aufgabe eine Wortzahl vor, gilt immer diese. Mit einem <a href="/de/woerter-zaehlen/">Wortzähler</a> vergleichst du deinen Entwurf schnell mit der Vorlage.</p>
<div class="example"><b>Beispiel</b><p><i>Original (Auszug):</i> „Immer mehr Städte der Region ersetzen asphaltierte Schulhöfe durch Bäume, Wiesen und kleine Beete. Lehrkräfte berichten, dass die Kinder nach der Pause ruhiger sind, und die Kommunen erklären, dass die Grünflächen Starkregen aufnehmen, der früher angrenzende Straßen überflutet hat. Die Umgestaltung kostet anfangs mehr, doch Befürworter rechnen mit Einsparungen durch weniger Pflege und weniger Hochwasserschäden.“</p><p><i>Zusammenfassung:</i> Einige Städte begrünen gepflasterte Schulhöfe, was offenbar die Kinder beruhigt und Straßenüberflutungen verringert; trotz höherer Anfangskosten erwarten Befürworter langfristige Einsparungen.</p></div>
<h2>Typische Fehler</h2>
<ul>
<li><b>Absatz für Absatz kürzen.</b> Heraus kommt eine verkürzte Kopie, keine Zusammenfassung. Fasse lieber Gedanken zusammen.</li>
<li><b>Die eigene Meinung einmischen.</b> Wörter wie „überzeugend“ oder „fälschlich“ gehören in eine Kritik, nicht in eine Zusammenfassung.</li>
<li><b>Formulierungen abschreiben.</b> Wenn du den genauen Wortlaut übernimmst, setze ihn in Anführungszeichen und gib die Quelle an.</li>
<li><b>Das Fazit vergessen.</b> Leser wollen wissen, wohin die Argumentation führt.</li>
<li><b>Zahlen falsch übernehmen.</b> Prüfe jede Statistik, die du behältst, noch einmal am Artikel.</li>
</ul>
<h2>Eine App für den ersten Entwurf</h2>
<p>Wenn sich bei dir die Artikel stapeln, füge jeden einzeln auf iPhone oder iPad in Text Summary ein. Du bekommst eine kurze Summary, ein Highlight mit dem wichtigsten Punkt und einige Keywords – so erkennst du schnell, welche Artikel eine genaue Lektüre verdienen. Sieh das Ergebnis als Ausgangspunkt: Vergleiche es mit dem Artikel, ergänze fehlende Nuancen und schreibe deine endgültige Fassung in eigenen Worten, wenn du sie abgeben musst.</p>""",
     faq=[
        ("Wie viele Sätze sollte eine Artikelzusammenfassung haben?", "Bei einem kurzen Artikel decken drei bis fünf Sätze meist These, wichtigste Argumente und Fazit ab. Längere Texte brauchen eventuell ein oder zwei ganze Absätze."),
        ("Muss ich den Namen des Autors nennen?", "Ja, wenn die Zusammenfassung weitergegeben oder bewertet wird. Ein typischer Einstieg lautet: In seinem Artikel „Titel“ (Medium, Jahr) vertritt Autor X die These, dass ..."),
        ("Darf ich in einer Zusammenfassung zitieren?", "Sparsam. Eine Zusammenfassung sollte überwiegend in eigenen Worten geschrieben sein; ist eine Formulierung unverzichtbar, zitiere sie wörtlich mit Quellenangabe."),
        ("Was ist der Unterschied zwischen Zusammenfassung und Rezension?", "Eine Zusammenfassung gibt neutral wieder, was der Artikel sagt. Eine Rezension oder Kritik bewertet zusätzlich, wie gut er es sagt."),
     ],
     related=["how-to-write-a-summary", "news-story", "how-long-should-a-summary-be"]),

dict(key="research-paper", kind="k1", lang="de", path="/de/zusammenfassen/studie/", emoji="\U0001F52C",
     title="Studie zusammenfassen: Fachartikel richtig zusammenfassen",
     desc="So fasst du eine Studie oder einen Fachartikel zusammen: in der richtigen Reihenfolge lesen, Frage, Methode, Ergebnisse und Grenzen erfassen und klar schreiben.",
     h1="Eine wissenschaftliche Studie zusammenfassen",
     intro="Wissenschaftliche Artikel folgen einem festen Aufbau – wer weiß, wo was steht, kann sie leichter zusammenfassen. Der Trick ist, Fragestellung, Methode, Hauptergebnis und Grenzen zu erfassen, ohne in Details zu versinken.",
     body="""<h2>In einer klügeren Reihenfolge lesen</h2>
<p>Du musst eine Studie nicht von der ersten bis zur letzten Zeile lesen. Zum Zusammenfassen spart diese Reihenfolge Zeit:</p>
<ol>
<li><b>Titel und Abstract</b> – die Zusammenfassung der Autoren selbst. Nützlich, aber so geschrieben, dass die Arbeit gut dasteht.</li>
<li><b>Letzter Absatz der Einleitung</b> – dort stehen meist Forschungsfrage oder Hypothese.</li>
<li><b>Abbildungen und Tabellen</b> – hier stecken oft die zentralen Ergebnisse.</li>
<li><b>Diskussion und Fazit</b> – was die Ergebnisse laut Autoren bedeuten und welche Einschränkungen sie einräumen.</li>
<li><b>Methodik</b> – so weit lesen, dass du Design, Stichprobe und Messgrößen kennst.</li>
</ol>
<h2>Fünf Dinge, die jede Studienzusammenfassung braucht</h2>
<ol class="checks">
<li><b>Fragestellung:</b> Welches Problem untersucht die Studie, und warum ist es relevant?</li>
<li><b>Methode:</b> Um welche Art Studie handelt es sich (Experiment, Befragung, Kohortenstudie, Review, Modell), mit wem oder was und in welchem Umfang?</li>
<li><b>Hauptergebnisse:</b> die zentralen Befunde, bei Bedarf mit den wichtigsten Zahlen.</li>
<li><b>Interpretation:</b> welche Schlüsse die Autoren daraus ziehen.</li>
<li><b>Einschränkungen:</b> Stichprobengröße, Schwächen im Design oder offene Fragen, die bestimmen, wie weit man den Ergebnissen trauen oder sie verallgemeinern kann.</li>
</ol>
<h2>Ergebnisse und Behauptungen auseinanderhalten</h2>
<p>Ein häufiger Fehler: die stärkste Aussage der Autoren so wiederzugeben, als sei sie das Ergebnis. „Die Maßnahme verbesserte die Testergebnisse in einem Schulbezirk leicht, aber signifikant“ ist ein Ergebnis. „Die Maßnahme revolutioniert das Lernen“ ist eine Deutung. Eine sorgfältige Zusammenfassung nennt beides und macht klar, was was ist. Achte besonders auf kausale Sprache: Eine Korrelationsstudie kann nicht zeigen, dass das eine das andere verursacht, auch wenn die Diskussion das andeutet.</p>
<div class="example"><b>Beispiel</b><p><i>Original (erfundener Abstract-Auszug):</i> „Wir befragten 412 Studierende im ersten Studienjahr ein Semester lang zu ihrem Schlaf und ihren Noten. Wer angab, an Wochentagen weniger als sechs Stunden zu schlafen, hatte im Schnitt schlechtere Noten als Studierende mit sieben oder mehr Stunden, auch unter Berücksichtigung der Arbeitslast. Da die Daten selbst berichtet und beobachtend sind, lässt sich nicht feststellen, ob kurzer Schlaf schlechtere Noten verursacht.“</p><p><i>Zusammenfassung:</i> In einer einsemestrigen Befragung von 412 Erstsemestern ging kürzerer Schlaf unter der Woche mit schlechteren Noten einher; das beobachtende Design mit Selbstauskünften kann jedoch keinen Ursache-Wirkungs-Zusammenhang belegen.</p></div>
<h2>Länge und Form</h2>
<p>Für einen Literaturüberblick oder eine kommentierte Bibliografie umfasst eine Studienzusammenfassung oft <b>100–200 Wörter</b>. Für eigene Notizen bewährt sich ein strukturiertes Format: je eine Zeile für Fragestellung, Methode, Ergebnisse, Fazit und Grenzen, dazu die vollständige Quellenangabe. Wenn du ein formales Abstract für deine eigene Arbeit schreiben musst, lies <a href="/de/ratgeber/abstract-schreiben/">Abstract schreiben</a>.</p>
<h2>Fehler, die du vermeiden solltest</h2>
<ul>
<li>Das Abstract kopieren und als Zusammenfassung ausgeben – das ist die Sicht der Autoren, nicht deine.</li>
<li>Stichprobe oder Kontext weglassen, obwohl sie zeigen, für wen die Ergebnisse gelten.</li>
<li>Zahlen runden oder falsch wiedergeben. Übernimm Werte direkt aus den Tabellen.</li>
<li>Den Abschnitt zu den Limitationen ignorieren.</li>
</ul>
<h2>Wo eine KI-Zusammenfassung hilft</h2>
<p>Wenn du Dutzende Studien sichtest, liefert Text Summary dir zu eingefügtem Abstract und Diskussion schnell eine Summary, ein Highlight und Keywords – so trennst du Relevantes leichter von Irrelevantem. Für alles, was du zitierst, geh zurück zur Studie selbst: KI-Zusammenfassungen können den Unterschied zwischen Ergebnis und Spekulation verwischen und Zahlen falsch wiedergeben.</p>""",
     faq=[
        ("Kann ich einfach das Abstract als Zusammenfassung nehmen?", "Nein. Das Abstract enthält Worte und Sichtweise der Autoren. Ohne Anführungszeichen übernommen, ist das ein Plagiat – und Einschränkungen betont es selten."),
        ("Gehören Statistiken in eine Studienzusammenfassung?", "Nimm die ein, zwei Zahlen auf, die das Hauptergebnis tragen, etwa Stichprobengröße und Effekt, und übernimm sie exakt aus der Studie."),
        ("Wie fasse ich eine Studie zusammen, die ich nicht ganz verstehe?", "Konzentriere dich in einfacher Sprache auf Fragestellung, Design und Fazit, schlag Fachbegriffe nach und notiere, wo du unsicher bist, statt zu raten."),
     ],
     related=["how-to-write-an-abstract", "researchers", "check-ai-summaries"]),

dict(key="book-chapter", kind="k1", lang="de", path="/de/zusammenfassen/buchkapitel/", emoji="\U0001F4D6",
     title="Buchkapitel zusammenfassen: Roman und Sachbuch",
     desc="So fasst du ein Buchkapitel für Unterricht oder Studium zusammen: worauf du bei Roman und Sachbuch achtest, wie lang es wird und eine einfache Vorlage dazu.",
     h1="Ein Buchkapitel zusammenfassen",
     intro="Kapitelzusammenfassungen machen aus einem dicken Buch etwas, das du in Minuten wiederholen kannst. Bei Romanen gehst du anders vor als bei Sachbüchern, aber in beiden Fällen geht es darum, was sich verändert und warum es wichtig ist.",
     body="""<h2>Bevor du anfängst</h2>
<p>Kläre, wofür du zusammenfasst. Für die Prüfungsvorbereitung brauchst du Fachbegriffe und Argumente, für den Lesekreis Handlung und Figuren, für die Lehrkraft vielleicht beides plus Textbelege. Überfliege vor dem genauen Lesen Kapiteltitel, Zwischenüberschriften sowie ersten und letzten Absatz – sie rahmen oft das ganze Kapitel.</p>
<h2>Romane und Erzählungen zusammenfassen</h2>
<p>Bei Romanen und Geschichten geht es um <b>das, was passiert und was sich verändert</b> – im Deutschunterricht heißt diese Form oft Inhaltsangabe:</p>
<ul>
<li><b>Ereignisse:</b> die zwei bis vier Handlungsschritte, die die Geschichte voranbringen. Szenen, die nur Stimmung erzeugen, fallen weg.</li>
<li><b>Figuren:</b> wer beteiligt ist und wie sich Lage, Beziehungen oder Einsichten verändern.</li>
<li><b>Schauplatz:</b> nur, wenn er wechselt oder für die Handlung wichtig ist.</li>
<li><b>Konflikt und Wendepunkt:</b> Welches Problem entsteht oder wird gelöst?</li>
<li><b>Themen oder Motive:</b> eine Zeile zu Ideen, die das Kapitel entwickelt, falls eine Deutung gefragt ist.</li>
</ul>
<p>Schreib im Präsens („Mara entdeckt den Brief“) – das ist bei Inhaltsangaben im Deutschen die Regel. Wörtliche Rede wird in indirekte Rede umgewandelt.</p>
<h2>Sachbücher zusammenfassen</h2>
<p>Bei Lehrbüchern, Geschichts-, Wissenschafts- oder Wirtschaftsbüchern steht <b>die Argumentation</b> im Mittelpunkt:</p>
<ul>
<li>Die Hauptaussage oder das Ziel des Kapitels.</li>
<li>Die zentralen Begriffe und wie der Autor sie definiert.</li>
<li>Die wichtigsten Belege oder Beispiele – eins oder zwei, nicht alle.</li>
<li>Wie das Kapitel an das vorige anknüpft und das nächste vorbereitet.</li>
</ul>
<h2>Eine Vorlage zum Wiederverwenden</h2>
<ol class="checks">
<li><b>Kapitel und Seiten:</b> Nummer, Titel, Seitenbereich.</li>
<li><b>Kernaussage:</b> ein Satz.</li>
<li><b>Wichtige Ereignisse oder Gedanken:</b> drei bis fünf Stichpunkte.</li>
<li><b>Wichtige Begriffe, Namen oder Zitate:</b> mit Seitenzahlen.</li>
<li><b>Bedeutung:</b> ein Satz, der das Kapitel mit dem ganzen Buch verbindet.</li>
</ol>
<div class="example"><b>Beispiel</b><p><i>Original (erfundene Passage):</i> „Tomas hatte sich geschworen, nie wieder zum Hafen zu fahren. Doch als im Radio die Sturmwarnung kam und seine Schwester nicht ans Telefon ging, nahm er den alten Transporter und fuhr durch den Regen, vorbei an der geschlossenen Bäckerei und der leeren Schule, bis er ihr Boot noch immer am Ende des Stegs vertäut sah.“</p><p><i>Zusammenfassung:</i> Trotz seines Vorsatzes fährt Tomas während eines Sturms zum Hafen, um seine Schwester zu suchen, deren Boot noch am Steg liegt.</p></div>
<h2>Wie lang sollte sie sein?</h2>
<p>Eine Kapitelzusammenfassung für Lernnotizen umfasst meist <b>150–300 Wörter</b>, also etwa eine halbe Seite. Fasst du ein ganzes Buch Kapitel für Kapitel zusammen, halte jede einzelne kurz, damit die Sammlung lesbar bleibt. Weitere Faustregeln findest du unter <a href="/de/ratgeber/laenge-zusammenfassung/">Wie lang sollte eine Zusammenfassung sein?</a></p>
<h2>Typische Fehler</h2>
<ul>
<li>Jede Szene der Reihe nach nacherzählen, statt die wichtigen auszuwählen.</li>
<li>Seitenzahlen vergessen, die du später für Aufsätze brauchst.</li>
<li>Die Ansicht einer Figur mit der Position des Autors verwechseln.</li>
<li>Interpretieren, obwohl nur eine Zusammenfassung verlangt ist – oder umgekehrt.</li>
</ul>
<h2>Mit einer App arbeiten</h2>
<p>Wenn du abgetippte Notizen oder eine digitale Fassung eines Kapitels hast, die du verwenden darfst, kannst du sie in Text Summary einfügen und bekommst schnell Summary, Highlight und Keywords zum Wiederholen. Prüfe das Ergebnis am Buch – KI-Zusammenfassungen von Literatur können Ironie, Subtext und die Frage, wer was gesagt hat, übersehen – und nutze für Abgaben deine eigenen Notizen.</p>""",
     faq=[
        ("Gehören Zitate in eine Kapitelzusammenfassung?", "Meist höchstens ein kurzes, wichtiges Zitat mit Seitenzahl. Der Rest sollte in eigenen Worten formuliert sein."),
        ("Welche Zeitform nutze ich für eine Inhaltsangabe?", "Das Präsens. Bei Vorzeitigkeit nutzt du das Perfekt, wörtliche Rede gibst du in indirekter Rede wieder."),
        ("Wie fasse ich ein sehr langes Kapitel zusammen?", "Teile es in Abschnitte, schreib zu jedem einen Satz und verbinde und kürze diese Sätze dann zu einem Absatz."),
     ],
     related=["students", "lecture-notes", "how-to-write-a-summary"]),

dict(key="essay", kind="k1", lang="de", path="/de/zusammenfassen/essay/", emoji="✍️",
     title="Essay zusammenfassen: These, Argumente, Schluss",
     desc="So fasst du einen Essay klar zusammen: These erkennen, jedem Argument folgen, Beispiele streichen und neutral in passender Länge und passendem Ton schreiben.",
     h1="Einen Essay zusammenfassen",
     intro="Essays sind um eine These und eine Kette von Argumenten gebaut – deine Zusammenfassung hat also schon ein fertiges Gerüst. Deine Aufgabe ist, dieses Gerüst klar, neutral und mit deutlich weniger Wörtern zu zeigen.",
     body="""<h2>Zuerst die These finden</h2>
<p>Die These ist die zentrale Behauptung des Essays. In Schul- und Uni-Essays steht sie meist am Ende der Einleitung; in längeren oder literarischeren Essays entwickelt sie sich oft langsam und wird erst gegen Ende ausdrücklich. Frag dich: <b>Wenn der Autor nur einen einzigen Satz sagen dürfte, welcher wäre es?</b> Schreib diesen Satz in eigenen Worten auf, bevor du irgendetwas anderes tust.</p>
<h2>Den Argumentationsgang nachzeichnen</h2>
<p>Die meisten Essays bewegen sich durch eine Reihe von Punkten, die jeweils die These stützen. Die Themensätze am Absatzanfang sind dabei der beste Wegweiser. Notiere jeden Hauptgrund in wenigen Worten und achte darauf, wie der Text mit <b>Gegenargumenten</b> umgeht – eine gute Zusammenfassung erwähnt, ob der Essay eine Gegenposition aufgreift und wie er darauf antwortet.</p>
<h2>Schritt für Schritt</h2>
<ol class="checks">
<li>Lies den ganzen Essay einmal ohne Notizen.</li>
<li>Unterstreiche die These und den Themensatz jedes Hauptteil-Absatzes.</li>
<li>Formuliere jeden Hauptpunkt in eigenen Worten, je eine Zeile.</li>
<li>Halte den Schluss fest: Wiederholt, erweitert oder relativiert er die These?</li>
<li>Entwirf einen Absatz: Autor und Titel, These, Hauptpunkte, Schluss.</li>
<li>Streiche Beispiele, rhetorische Fragen und Wiederholungen.</li>
<li>Lies den Essay noch einmal, um sicherzugehen, dass du den Sinn nicht verändert hast.</li>
</ol>
<h2>Neutral bleiben</h2>
<p>Eine Zusammenfassung berichtet, sie urteilt nicht. Verwende redeeinleitende Verben, die genau beschreiben, was der Autor tut: <i>argumentiert, behauptet, legt nahe, erklärt, hinterfragt, folgert</i>. Wertende Wörter wie <i>brillant</i> oder <i>scheitert daran</i> lässt du weg, solange keine Stellungnahme oder Kritik verlangt ist. Ordne Gedanken regelmäßig zu („die Autorin vertritt die Ansicht, dass ...“) und nutze dabei gern den Konjunktiv, damit niemand die Ansichten des Essays mit deinen verwechselt.</p>
<div class="example"><b>Beispiel</b><p><i>Original (erfundener Auszug):</i> „Hausaufgaben werden oft damit verteidigt, dass sie Disziplin fördern. Doch bei jüngeren Kindern verdrängen lange Aufgaben das Lesen zum Vergnügen, das Spielen und die Familienzeit – und auch dabei lernen Kinder Selbstbeherrschung. Grundschulen sollten Hausaufgaben daher kurz und gezielt halten und größere selbstständige Projekte den älteren Jahrgängen vorbehalten.“</p><p><i>Zusammenfassung:</i> Die Autorin argumentiert, Grundschulen sollten Hausaufgaben auf kurze, gezielte Aufgaben beschränken, weil lange Aufgaben Zeit für Tätigkeiten kosten, die ebenfalls Disziplin fördern, und größere Projekte älteren Schülern vorbehalten.</p></div>
<h2>Länge</h2>
<p>Die Zusammenfassung eines normalen Essays umfasst oft <b>einen Absatz mit 100–250 Wörtern</b>, also etwa 10–25 % des Originals. Auch eine Ein-Satz-Zusammenfassung lohnt sich: Sie zwingt dich, These und Hauptgrund präzise zu benennen. Mehr dazu unter <a href="/de/ratgeber/laenge-zusammenfassung/">Länge einer Zusammenfassung</a>.</p>
<h2>Fehler, die du vermeiden solltest</h2>
<ul>
<li>Mit Hintergrund statt mit der These beginnen.</li>
<li>Jedes Beispiel des Autors aufzählen.</li>
<li>Sätze abschreiben und nur ein paar Wörter austauschen – das ist immer noch zu nah an der Quelle. Siehe <a href="/de/ratgeber/ohne-plagiat-zusammenfassen/">ohne Plagiat zusammenfassen</a>.</li>
<li>Eigene Gegenargumente hinzufügen.</li>
</ul>
<h2>Mit der App ausprobieren</h2>
<p>Der Bildungsessay auf unserer Startseite ist ein echtes Beispiel: Text Summary hat daraus einen Summary-Absatz, ein einzeiliges Highlight und einige Keywords gemacht. So ein Ergebnis ist ein guter Abgleich mit deinem eigenen Verständnis – weicht das Highlight der App von der These ab, die du gefunden hast, lies den Essay noch einmal und finde heraus, warum. Für bewertete Arbeiten schreibst du deine eigene Zusammenfassung und hältst dich an die Regeln deiner Schule oder Hochschule zu KI-Tools.</p>""",
     faq=[
        ("Wo steht die These in einem Essay?", "Meist am Ende der Einleitung, manchmal aber im Schluss oder verteilt auf den Anfang. Suche die Behauptung, die jeder Absatz stützt."),
        ("Darf eine Zusammenfassung meine Meinung enthalten?", "In einer reinen Zusammenfassung nicht. Ist eine Zusammenfassung mit Stellungnahme verlangt, bleibt der zusammenfassende Teil neutral und deine Meinung kommt in einen eigenen Abschnitt."),
        ("Welche Verben passen in eine Essay-Zusammenfassung?", "Neutrale redeeinleitende Verben wie argumentiert, erklärt, legt nahe, vertritt die Ansicht, räumt ein und folgert."),
     ],
     related=["how-to-write-a-summary", "summary-vs-paraphrase", "students"]),

dict(key="news-story", kind="k1", lang="de", path="/de/zusammenfassen/nachrichten/", emoji="\U0001F5DE️",
     title="Nachrichten zusammenfassen mit den W-Fragen",
     desc="So fasst du eine Nachricht in zwei, drei Sätzen zusammen: mit den W-Fragen und der umgekehrten Pyramide – und mit korrekten Fakten, Quellen und Zahlen.",
     h1="Eine Nachricht zusammenfassen",
     intro="Nachrichten sind so geschrieben, dass die wichtigsten Fakten zuerst kommen – das macht sie zu den am leichtesten zusammenzufassenden Texten. Die Herausforderung ist, genau zu bleiben und zu trennen, was passiert ist und was Leute darüber sagen.",
     body="""<h2>Die umgekehrte Pyramide nutzen</h2>
<p>Die meisten Nachrichten folgen der <b>umgekehrten Pyramide</b>: die wesentlichen Fakten im ersten oder zweiten Absatz, danach Details, Zitate und Hintergrund in absteigender Wichtigkeit. Der Vorspann (Lead) enthält also oft schon den Großteil deiner Zusammenfassung. Lies ihn genau und überfliege dann den Rest nach allem, was ihn verändert oder einschränkt.</p>
<h2>Die W-Fragen beantworten</h2>
<div class="table-scroll"><table>
<tr><th>Frage</th><th>Worauf du achtest</th></tr>
<tr><td><b>Wer</b></td><td>Beteiligte Personen, Organisationen oder Orte</td></tr>
<tr><td><b>Was</b></td><td>Ereignis, Entscheidung oder Befund</td></tr>
<tr><td><b>Wann</b></td><td>Datum oder Zeitraum</td></tr>
<tr><td><b>Wo</b></td><td>Ort</td></tr>
<tr><td><b>Warum</b></td><td>Die genannte Ursache oder Begründung – und wer sie nennt</td></tr>
<tr><td><b>Wie</b></td><td>Wie es geschah oder wie es funktionieren soll</td></tr>
</table></div>
<p>Nicht jede Meldung beantwortet alle sechs Fragen. Ist das „Warum“ unbekannt oder umstritten, schreib das, statt die Lücke zu füllen.</p>
<h2>Fakten und zugeschriebene Aussagen</h2>
<p>Guter Journalismus ordnet Aussagen zu: „laut Polizei“, „wie das Ministerium mitteilte“, „Kritiker meinen“. Diese Zuordnung gehört auch in deine Zusammenfassung. Wer „die Maßnahme senkt die Kosten“ schreibt, obwohl im Artikel „die Regierung sagt, die Maßnahme werde die Kosten senken“ steht, macht aus einer Behauptung eine Tatsache. Das ist der häufigste Fehler in Nachrichtenzusammenfassungen – bei Menschen wie bei KI.</p>
<div class="example"><b>Beispiel</b><p><i>Original (erfundene Meldung):</i> „Der Gemeinderat hat am Dienstag mit 7 zu 2 Stimmen beschlossen, die Hauptstraße von Juni bis September samstags für Autos zu sperren. Die Ratsmitglieder erklärten, die Änderung werde den örtlichen Geschäften helfen und die Innenstadt für Fußgänger sicherer machen. Einige Geschäftsleute lehnten den Plan ab und warnten, Kundschaft aus den umliegenden Dörfern könnte wegbleiben.“</p><p><i>Zusammenfassung:</i> Der Gemeinderat hat am Dienstag mit 7 zu 2 Stimmen beschlossen, die Hauptstraße an Sommersamstagen autofrei zu machen, was laut Rat Geschäften und Fußgängern hilft; einige Händler befürchten jedoch, Kundschaft mit dem Auto zu verlieren.</p></div>
<h2>Wie lang?</h2>
<p>Eine Nachrichtenzusammenfassung hat meist <b>ein bis drei Sätze</b> – oft unter 60 Wörter. In einem Briefing mit mehreren Meldungen ist ein Satz pro Meldung mit Link zur Quelle üblich. Für längere Reportagen oder Analysen nimm besser die Methode für <a href="/de/zusammenfassen/artikel/">Artikel zusammenfassen</a>.</p>
<h2>Checkliste vor dem Teilen</h2>
<ol class="checks">
<li>Zahlen, Daten und Namen stimmen exakt mit dem Artikel überein.</li>
<li>Aussagen sind der Person oder Stelle zugeordnet, von der sie stammen.</li>
<li>Bei einem Streit werden beide Seiten erwähnt.</li>
<li>Quelle und Datum sind notiert – Nachrichten ändern sich schnell.</li>
<li>Die Zuspitzung der Schlagzeile hat nicht ersetzt, was im Text tatsächlich steht.</li>
</ol>
<h2>Typische Fehler</h2>
<ul>
<li>Die Schlagzeile statt der Meldung zusammenfassen.</li>
<li>Einschränkungen wie „vorläufig“, „geschätzt“ oder „mutmaßlich“ weglassen.</li>
<li>Informationen aus anderen Artikeln untermischen, die du gelesen hast.</li>
</ul>
<h2>Mehrere Meldungen auf einmal zusammenfassen</h2>
<p>Wenn du ein laufendes Thema verfolgst oder ein tägliches Briefing erstellst, fasse jede Meldung zuerst einzeln zusammen und kombiniere sie dann. Notiere, was in jedem Update neu ist, welche früheren Angaben korrigiert wurden und wo sich verschiedene Medien widersprechen. Ordne das Briefing nach Wichtigkeit für die Leser statt nach Erscheinungszeit und gib zu jedem Punkt Link und Datum an, damit alle die Originalberichterstattung prüfen können.</p>
<h2>Mit einer App arbeiten</h2>
<p>Wenn du lange Berichte schnell nachholen willst, füge den Text in Text Summary ein, erhalte Summary, Highlight und Keywords und hör dir das Ergebnis über die Vorlesefunktion an, während du etwas anderes erledigst. Bevor du etwas weitergibst, prüfe Namen, Zahlen und Zuordnungen am Originalartikel.</p>""",
     faq=[
        ("Was ist der Lead einer Nachricht?", "Der Einstiegssatz oder -absatz, der normalerweise die wichtigsten Fakten enthält: wer, was, wann und wo."),
        ("Wie kurz darf eine Nachrichtenzusammenfassung sein?", "Bei einer einfachen Meldung reicht oft ein Satz, solange er wer, was und wann korrekt beantwortet."),
        ("Soll ich Zitate aus dem Artikel übernehmen?", "Meist gibst du sie mit Zuordnung sinngemäß wieder. Wörtlich zitierst du nur, wenn der genaue Wortlaut selbst die Nachricht ist."),
     ],
     related=["article", "tldr-meaning", "check-ai-summaries"]),
]

PAGES += [
dict(key="email", kind="k1", lang="de", path="/de/zusammenfassen/e-mail/", emoji="\U0001F4E7",
     title="E-Mail zusammenfassen: lange Mails und Mailverläufe",
     desc="So fasst du eine lange E-Mail oder einen unübersichtlichen Mailverlauf zusammen: Entscheidungen, Aufgaben, Zuständige und Fristen in einem kurzen Überblick.",
     h1="Eine E-Mail oder einen Mailverlauf zusammenfassen",
     intro="Lange E-Mails und Antwort-an-alle-Verläufe verstecken die wenigen Dinge, auf die es ankommt: was entschieden wurde, was du tun musst und bis wann. Eine gute E-Mail-Zusammenfassung bringt genau das nach oben – lesbar in zehn Sekunden.",
     body="""<h2>Was Leser von einer E-Mail-Zusammenfassung wollen</h2>
<p>Ob du selbst einen Verlauf nachholst oder ihn an eine Kollegin weiterleitest, die nicht in CC war – die Fragen sind fast immer dieselben:</p>
<ul>
<li><b>Worum geht es?</b> Eine Zeile Kontext.</li>
<li><b>Was wurde entschieden?</b> Vereinbarungen, Freigaben, Absagen.</li>
<li><b>Was ist noch offen?</b> Fragen, die niemand beantwortet hat.</li>
<li><b>Wer muss was bis wann tun?</b> Aufgaben mit Zuständigen und Fristen.</li>
</ul>
<h2>So fasst du einen langen Verlauf zusammen</h2>
<ol class="checks">
<li><b>Von der ältesten Nachricht aus lesen.</b> Verläufe zeigen das Neueste zuerst, Entscheidungen entstehen aber nach und nach.</li>
<li><b>Positionswechsel markieren.</b> Wurde die Frist von Freitag auf Montag verschoben, zählt nur der letzte Stand – aber notiere, dass sie sich geändert hat.</li>
<li><b>Aufgaben sammeln,</b> jeweils mit dem Namen der Person, die zugesagt hat.</li>
<li><b>Höflichkeitsfloskeln ignorieren,</b> ebenso Signaturen, zitierte Wiederholungen und „Danke!“-Antworten.</li>
<li><b>Den Überblick schreiben</b> – mit der Struktur unten.</li>
</ol>
<h2>Ein Format, das funktioniert</h2>
<div class="table-scroll"><table>
<tr><th>Abschnitt</th><th>Inhalt</th></tr>
<tr><td>Kontext</td><td>Ein Satz: das Thema und warum es jetzt wichtig ist</td></tr>
<tr><td>Entscheidungen</td><td>Stichpunkte zu allem, was vereinbart wurde</td></tr>
<tr><td>Aufgaben</td><td>Aufgabe – zuständige Person – Frist</td></tr>
<tr><td>Offene Fragen</td><td>Was noch eine Antwort braucht, und von wem</td></tr>
</table></div>
<p>Stell das Wichtigste an den Anfang. Fasst du für eine Führungskraft zusammen, beginne mit der Entscheidung, die sie treffen muss.</p>
<div class="example"><b>Beispiel</b><p><i>Original (erfundener Verlauf, gekürzt):</i> „Können wir den Kundenworkshop auf den 14. verschieben? / Der 14. passt mir, aber der Raum ist belegt – geht es online? / Online ist okay, ich schicke eine neue Einladung. / Bitte teilt die aktualisierten Folien bis Donnerstag, damit die Rechtsabteilung sie prüfen kann.“</p><p><i>Zusammenfassung:</i> Der Kundenworkshop findet am 14. online statt; Sam verschickt die neue Einladung, und die aktualisierten Folien müssen bis Donnerstag zur Prüfung an die Rechtsabteilung.</p></div>
<h2>Eine Zusammenfassung über deiner eigenen E-Mail</h2>
<p>Wenn du lange E-Mails schreibst, hilf deinen Lesern mit einer zweizeiligen Zusammenfassung ganz oben, manchmal mit <b>TL;DR</b> oder „Kurz gesagt“ überschrieben. Nenne zuerst die Bitte oder das Ergebnis, die Details folgen darunter. Siehe <a href="/de/ratgeber/tldr-bedeutung/">was TL;DR bedeutet und wie man es nutzt</a>.</p>
<h2>Typische Fehler</h2>
<ul>
<li>Eine frühe Entscheidung wiedergeben, die später zurückgenommen wurde.</li>
<li>Aufgaben ohne namentlich Zuständige – die werden meist nicht erledigt.</li>
<li>Vertrauliche Details mitschicken, wenn die Zusammenfassung an einen größeren Kreis geht.</li>
<li>So lang schreiben wie der Verlauf selbst.</li>
</ul>
<h2>Ein Hinweis zum Datenschutz</h2>
<p>Bevor du dienstliche E-Mails in ein Online-Tool oder eine KI-App einfügst, prüfe die Richtlinien deines Unternehmens zum Umgang mit internen oder Kundendaten. Entferne Namen, Adressen und sensible Angaben, wo es geht.</p>
<h2>Zusammenfassen für jemanden, der neu dazukommt</h2>
<p>Wenn du einen langen Verlauf an eine Kollegin weiterleitest, die nicht in CC war, schreib nicht nur „siehe unten“. Setze drei, vier Zeilen über die weitergeleiteten Nachrichten: warum du sie einbindest, was bisher entschieden wurde und was genau du von ihr brauchst. Diese kleine Zusammenfassung erspart ihr oft das Lesen von vierzig Nachrichten und verhindert, dass bereits getroffene Entscheidungen wieder aufgerollt werden.</p>
<h2>Mit einer App arbeiten</h2>
<p>Bei langen Newslettern oder Nachrichten, die du verarbeiten darfst, füge den Text auf iPhone oder iPad in Text Summary ein, erhalte Summary, Highlight und Keywords und kopiere das Ergebnis in deine Antwort oder deine Notizen. Prüfe Namen, Termine und Zusagen immer an der Original-Mail, bevor du handelst.</p>""",
     faq=[
        ("Wie lang sollte eine E-Mail-Zusammenfassung sein?", "So kurz, dass man nicht scrollen muss – meist zwei bis sechs Zeilen oder eine Handvoll Stichpunkte."),
        ("Was gehört in einer Zusammenfassung nach oben?", "Die Entscheidung oder Bitte, die für die Leser am wichtigsten ist, gefolgt von Aufgaben mit Zuständigen und Fristen."),
        ("Darf ich dienstliche E-Mails in ein KI-Tool einfügen?", "Das hängt von den Regeln deines Arbeitgebers ab. Prüfe zuerst die Richtlinien und entferne persönliche oder vertrauliche Informationen."),
     ],
     related=["meeting-notes", "professionals", "tldr-meaning"]),

dict(key="meeting-notes", kind="k1", lang="de", path="/de/zusammenfassen/besprechungsnotizen/", emoji="\U0001F5D2️",
     title="Besprechungsnotizen zusammenfassen (mit Vorlage)",
     desc="Aus chaotischen Besprechungsnotizen wird eine klare Zusammenfassung: Entscheidungen, Aufgaben, Zuständige, Fristen und offene Fragen – mit einfacher Vorlage.",
     h1="Besprechungsnotizen zusammenfassen",
     intro="Besprechungsnotizen sind meist ein Durcheinander aus halben Sätzen, Nebendiskussionen und Entscheidungen, die irgendwo in der Mitte stehen. Eine gute Zusammenfassung macht daraus ein kurzes Protokoll, das allen sagt, was vereinbart wurde und wie es weitergeht.",
     body="""<h2>Wozu eine Besprechungszusammenfassung dient</h2>
<p>Niemand braucht ein Wortprotokoll. Wer dabei war, will bestätigt sehen, was vereinbart wurde; wer gefehlt hat, will wissen, was sich geändert hat und ob neue Aufgaben anstehen. Deine Zusammenfassung sollte in unter einer Minute lesbar sein und alle ohne Unklarheiten an die Arbeit schicken.</p>
<h2>Eine Vorlage zum Wiederverwenden</h2>
<ol class="checks">
<li><b>Besprechung:</b> Name, Datum, Teilnehmende.</li>
<li><b>Zweck:</b> ein Satz dazu, warum ihr euch getroffen habt.</li>
<li><b>Wichtige Entscheidungen:</b> jeweils in einem klaren Satz.</li>
<li><b>Aufgaben:</b> Aufgabe, zuständige Person, Frist.</li>
<li><b>Offene Fragen / Themenspeicher:</b> angesprochen, aber nicht geklärt.</li>
<li><b>Nächster Termin:</b> Datum und übertragene Tagesordnungspunkte.</li>
</ol>
<h2>Von Rohnotizen zur Zusammenfassung</h2>
<p><b>Zeitnah schreiben.</b> Verfasse die Zusammenfassung innerhalb weniger Stunden, solange du noch weißt, was deine Kürzel bedeuten.</p>
<p><b>Sortieren statt nacherzählen.</b> Geh die Notizen mit drei gedachten Textmarkerfarben durch: Entscheidungen, Aufgaben und offene Fragen. Alles andere – wie die Diskussion lief, wer was zuerst gesagt hat – kann meist weg.</p>
<p><b>Entscheidungen ausdrücklich machen.</b> Besprechungen enden oft mit einem vagen Konsens. Formuliere ihn konkret („Wir starten das Pilotprojekt im März mit zwei Teams“), damit alle, die anderer Meinung sind, es jetzt sagen können.</p>
<p><b>Jede Aufgabe hat genau eine zuständige Person.</b> „Marketing schaut sich das an“ ist keine Aufgabe. „Priya erstellt das Briefing bis zum 10. Mai“ schon.</p>
<div class="example"><b>Beispiel</b><p><i>Originalnotizen (erfunden):</i> „Budget – Q3 Reisekosten überschritten, ca. 12 % / beschlossen: Reisen ohne Kundenbezug bis Sept. gestoppt / Leo aktualisiert Richtlinie / Ana fragt nach Konferenz im Aug. – nicht entschieden / nächstes Treffen in 2 Wo.“</p><p><i>Zusammenfassung:</i> Nach einer Überschreitung der Reisekosten im dritten Quartal um rund 12 % sind Reisen ohne Kundenbezug bis September gestoppt; Leo aktualisiert die Reiserichtlinie, und die Konferenzanfrage für August bleibt bis zum Treffen in zwei Wochen offen.</p></div>
<h2>Länge und Form</h2>
<p>Die meisten Besprechungszusammenfassungen passen auf <b>eine halbe Seite</b>. Stichpunkte sind hier besser als Fließtext, weil Leser nach ihrem eigenen Namen suchen. Setze die Namen der Zuständigen bei Aufgaben fett. Schick die Zusammenfassung an alle Teilnehmenden und an alle, die von den Entscheidungen betroffen sind.</p>
<h2>Typische Fehler</h2>
<ul>
<li>Die Diskussion ausführlich festhalten, die Entscheidungen aber nur andeuten.</li>
<li>Aufgaben an Gruppen statt an Personen vergeben.</li>
<li>Fristen vergessen oder „asap“ schreiben.</li>
<li>Vertrauliche Bemerkungen aufnehmen, die im Raum bleiben sollten.</li>
<li>Sie Tage später verschicken, wenn sich niemand mehr an den Zusammenhang erinnert.</li>
</ul>
<h2>Transkripte zusammenfassen</h2>
<p>Wenn dein Meeting-Tool ein Transkript erstellt, gelten dieselben Regeln, nur mit mehr Rauschen. Suche nach Formulierungen wie „wir haben vereinbart“, „lass uns“, „kannst du“, „bis Freitag“ und „nächster Schritt“, um Entscheidungen und Aufgaben schnell zu finden. Prüfe die Regeln deines Unternehmens, bevor du Transkripte in einen externen Dienst gibst.</p>
<h2>Mit einer App arbeiten</h2>
<p>Wenn du deine Notizen am Handy tippst oder ein Transkript verwenden darfst, kannst du es in Text Summary einfügen und bekommst schnell eine Summary, ein Highlight mit dem wichtigsten Ergebnis und einige Keywords. Aufgaben und Zuständige ergänzt du dann selbst – sie erfordern menschliches Urteil und sollten mit den Beteiligten abgestimmt werden. Deine bisherigen Ergebnisse bleiben mit Datum in „Summary Records“, so kannst du frühere Besprechungen leicht nachschlagen.</p>""",
     faq=[
        ("Was ist der Unterschied zwischen Protokoll und Besprechungszusammenfassung?", "Ein Protokoll ist eine formale Aufzeichnung, teils vorgeschrieben, und kann Anträge und Abstimmungen enthalten. Eine Zusammenfassung ist ein kürzerer, informeller Überblick mit Fokus auf Entscheidungen und Aufgaben."),
        ("Wer sollte die Zusammenfassung schreiben?", "Am besten eine Person, die vor Beginn der Besprechung festgelegt wird – dann kann sie gleich mit Blick auf die Zusammenfassung mitschreiben."),
        ("Soll ich alle aufführen, die gesprochen haben?", "Meist nicht. Nenne die Teilnehmenden einmal und Personen nur dort, wo sie eine Aufgabe übernehmen oder eine Entscheidung getroffen haben."),
     ],
     related=["email", "report", "professionals"]),

dict(key="report", kind="k1", lang="de", path="/de/zusammenfassen/bericht/", emoji="\U0001F4CA",
     title="Bericht zusammenfassen und Management Summary schreiben",
     desc="Bericht zusammenfassen und Management Summary schreiben: Ergebnisse zuerst, wichtige Kennzahlen, Empfehlungen und alles, was Entscheider brauchen.",
     h1="Einen Bericht zusammenfassen",
     intro="Berichte werden für Leute geschrieben, die keine Zeit haben, sie zu lesen. Ob du den Bericht eines anderen zusammenfasst oder das Management Summary für deinen eigenen schreibst – das Ziel ist dasselbe: Entscheidern zuerst Ergebnisse und Empfehlungen liefern.",
     body="""<h2>Zwei Situationen</h2>
<p><b>Einen erhaltenen Bericht zusammenfassen</b> – etwa eine Branchenstudie oder eine Beratungsanalyse – heißt, das für dein Team Relevante herauszuziehen. <b>Ein Management Summary (Executive Summary) für den eigenen Bericht schreiben</b> heißt, einen eigenständigen Überblick zu liefern, auf dessen Grundlage jemand handeln kann, ohne den Rest zu lesen. Die Techniken überschneiden sich, aber das zweite muss für sich allein vollständig sein.</p>
<h2>Den Kern schnell finden</h2>
<ol>
<li><b>Vorhandene Zusammenfassung, Fazit und Empfehlungen zuerst lesen</b> – sie zeigen, worauf der Bericht hinausläuft.</li>
<li><b>Zweck und Umfang in der Einleitung prüfen:</b> Welche Frage beantwortet der Bericht, für wen und für welchen Zeitraum?</li>
<li><b>Überschriften, Diagramme und Tabellen überfliegen</b> – dort stehen die wichtigsten Ergebnisse.</li>
<li><b>Die Methodik kurz lesen,</b> damit du weißt, wie belastbar die Ergebnisse sind.</li>
</ol>
<h2>Was in ein Management Summary gehört</h2>
<ol class="checks">
<li><b>Zweck:</b> die Frage oder das Problem, um das es im Bericht geht.</li>
<li><b>Wichtigste Ergebnisse:</b> drei bis fünf, jeweils in einem Satz, mit den entscheidenden Zahlen.</li>
<li><b>Schlussfolgerungen:</b> was die Ergebnisse bedeuten.</li>
<li><b>Empfehlungen:</b> was getan werden sollte, von wem und mit welchem Aufwand.</li>
<li><b>Risiken oder Einschränkungen:</b> alles, was das Fazit ändern könnte.</li>
</ol>
<p>Beginne mit der Antwort. Entscheider wollen das Fazit im ersten Absatz lesen, nicht nach dem Hintergrund.</p>
<h2>Länge</h2>
<p>Ein Management Summary umfasst üblicherweise <b>eine Seite oder weniger</b> und oft grob 5–10 % des Gesamtberichts. Die Zusammenfassung eines externen Berichts für dein eigenes Team kann noch kürzer sein: ein Absatz und einige Stichpunkte mit Seitenverweisen.</p>
<div class="example"><b>Beispiel</b><p><i>Original (erfundener Berichtsauszug):</i> „Die Zahl der Support-Tickets stieg gegenüber dem Vorjahr um 34 %, vor allem durch Fragen zur Abrechnung nach Einführung des neuen Rechnungsformats im März. Die durchschnittliche Erstreaktionszeit wuchs von 4 auf 9 Stunden. Ein Pilotprojekt, bei dem Abrechnungs-FAQs direkt in den Rechnungen verlinkt wurden, senkte die Abrechnungstickets in sechs Wochen um etwa ein Fünftel.“</p><p><i>Zusammenfassung:</i> Die Support-Tickets stiegen um 34 %, überwiegend Abrechnungsfragen nach der Rechnungsumstellung im März, und die Reaktionszeit hat sich mehr als verdoppelt; verlinkte FAQs in Rechnungen senkten die Abrechnungstickets im sechswöchigen Pilot um rund ein Fünftel, ein vollständiger Rollout ist daher erwägenswert.</p></div>
<h2>Zahlen darstellen</h2>
<ul>
<li>Übernimm Werte exakt, mit Einheiten und Zeiträumen.</li>
<li>Runde einheitlich und schreib „etwa“, wenn du rundest.</li>
<li>Ein aussagekräftiger Vergleich („verdoppelt“, „34 % mehr als im Vorjahr“) ist besser als eine Liste von Rohzahlen.</li>
<li>Übernimm die Vorbehalte des Berichts: Schätzungen, kleine Stichproben und Prognosen müssen als solche gekennzeichnet sein.</li>
</ul>
<h2>Typische Fehler</h2>
<ul>
<li>Eine Einleitung statt einer Zusammenfassung schreiben – Hintergrund ist kein Ergebnis.</li>
<li>Informationen ergänzen, die nicht im Bericht stehen.</li>
<li>Die Empfehlung ans Ende verbannen.</li>
<li>Fachjargon verwenden, den die Zielgruppe nicht kennt.</li>
</ul>
<h2>Einen Bericht für das eigene Team zusammenfassen</h2>
<p>Stammt der Bericht von außen, ergänze eine Zeile zur Relevanz: was er für die Pläne oder Entscheidungen deines Teams bedeutet. Nenne Herausgeber, Datum und Seitenzahlen, damit Kolleginnen und Kollegen Details selbst nachprüfen können.</p>
<h2>Eine App für den ersten Durchgang</h2>
<p>Bei langen Berichten, die du mit einem Tool teilen darfst, liefert Text Summary zu eingefügten Abschnitten jeweils schnell eine Summary, ein Highlight und Keywords – so siehst du die Gesamtstruktur, bevor du schreibst. Nutze das nur als Entwurf: Prüfe jede Zahl am Bericht und ergänze Empfehlungen und Kontext, die deine Leser brauchen, selbst.</p>""",
     faq=[
        ("Ist ein Management Summary dasselbe wie eine Einleitung?", "Nein. Eine Einleitung führt in den Bericht ein; ein Management Summary verdichtet ihn ganz, einschließlich Ergebnissen und Empfehlungen."),
        ("Wann schreibe ich das Management Summary?", "Zuletzt, wenn der Bericht fertig ist – dann spiegelt es die endgültigen Ergebnisse wider."),
        ("Gehören Diagramme in ein Management Summary?", "Meist nicht, aber eine einfache Schlüsselgrafik kann helfen, wenn die Zusammenfassung länger als eine Seite ist."),
     ],
     related=["professionals", "meeting-notes", "how-long-should-a-summary-be"]),

dict(key="lecture-notes", kind="k1", lang="de", path="/de/zusammenfassen/vorlesungsmitschrift/", emoji="\U0001F393",
     title="Vorlesungsmitschrift zusammenfassen und besser lernen",
     desc="Aus Vorlesungsnotizen lernfertige Zusammenfassungen machen: wann du schreibst, was bleibt, wie du Fragen und Schlüsselwörter ergänzt und gezielt wiederholst.",
     h1="Eine Vorlesungsmitschrift zusammenfassen",
     intro="Rohe Vorlesungsnotizen sind einen Monat später selten noch nützlich. Wer sie kurz nach der Vorlesung zusammenfasst, macht aus verstreuten Punkten ein kompaktes Paket, mit dem man wirklich lernen kann.",
     body="""<h2>Warum Zusammenfassen funktioniert</h2>
<p>Wer Notizen verdichtet neu schreibt, muss entscheiden, was wichtig ist und wie Gedanken zusammenhängen. Genau diese Mühe ist der Punkt: Es ist eine Form aktiver Verarbeitung, die Stoff meist besser im Gedächtnis verankert als bloßes Wiederlesen markierter Seiten. Außerdem hast du vor der Prüfung ein kurzes Dokument zum Wiederholen statt fünfzig Seiten Notizen.</p>
<h2>Wann du zusammenfasst</h2>
<p>Am besten <b>innerhalb von 24 Stunden</b> nach der Vorlesung, solange du Lücken noch aus dem Gedächtnis füllen kannst. Eine kurze Zusammenfassung nach jeder Sitzung ist viel leichter, als ein ganzes Semester in der Woche vor der Klausur aufzuarbeiten.</p>
<h2>Schritt für Schritt</h2>
<ol class="checks">
<li><b>Zuerst Lücken füllen.</b> Vervollständige halbe Punkte mit Folien, Lehrbuch oder den Notizen einer Kommilitonin.</li>
<li><b>Die Leitfrage der Vorlesung finden.</b> Was sollte das heutige Thema erklären? Schreib es oben hin.</li>
<li><b>Punkte unter drei bis fünf Überschriften ordnen.</b> Vorlesungen schweifen ab, deine Zusammenfassung nicht.</li>
<li><b>Definitionen, wichtige Beispiele und Formeln</b> exakt übernehmen – genau das wird geprüft.</li>
<li><b>Streichen:</b> Wiederholungen, Witze, organisatorische Ansagen und alles, was du schon sicher kannst.</li>
<li><b>Fragen ergänzen.</b> Mach aus jeder Überschrift eine Frage, die du aus dem Kopf beantworten könntest.</li>
<li><b>Schlüsselwörter auflisten</b> – unten auf der Seite, zum schnellen Wiederholen.</li>
</ol>
<h2>Formate, die gut funktionieren</h2>
<div class="table-scroll"><table>
<tr><th>Format</th><th>Am besten für</th></tr>
<tr><td>Cornell-Seite (Stichworte, Notizen, Zusammenfassung)</td><td>Die meisten Fächer; Selbsttest eingebaut</td></tr>
<tr><td>Gliederung in Stichpunkten</td><td>Strukturierte, faktenreiche Vorlesungen</td></tr>
<tr><td>Concept-Map</td><td>Themen, bei denen Zusammenhänge zählen</td></tr>
<tr><td>Ein Absatz Zusammenfassung + Schlüsselwörter</td><td>Schnelle Wochenwiederholung</td></tr>
</table></div>
<p>Mehr dazu unter <a href="/de/ratgeber/mitschreibmethoden/">Mitschreibmethoden</a>.</p>
<div class="example"><b>Beispiel</b><p><i>Originalnotizen (erfunden):</i> „Angebot/Nachfrage – Preis hoch → Nachfrage runter (meiste Güter) / Ausnahmen? Luxus? / Elastizität = wie stark Nachfrage reagiert / unelastisch z. B. Grundnahrungsmittel, Medikamente / elastisch z. B. Restaurantbesuche / Prof: Klausurfrage zu Elastizität wahrscheinlich“</p><p><i>Zusammenfassung:</i> Die Nachfrage sinkt meist, wenn Preise steigen, und die Elastizität misst, wie stark sie reagiert: Grundbedarf wie Lebensmittel und Medikamente ist unelastisch, verzichtbare Güter wie Restaurantbesuche sind elastisch.</p></div>
<h2>Typische Fehler</h2>
<ul>
<li>Notizen nur schön abschreiben, ohne sie zu verdichten.</li>
<li>Definitionen zugunsten allgemeiner Eindrücke weglassen.</li>
<li>Sich nie selbst abfragen – eine Zusammenfassung, die man nur wieder liest, bringt viel weniger.</li>
<li>Bis zur Klausurwoche warten.</li>
</ul>
<h2>Aus Zusammenfassungen wird Wiederholung</h2>
<p>Eine Zusammenfassung hilft nur, wenn du sie nutzt. Deck sie einmal pro Woche ab und versuch, jede Überschrift laut oder auf einem leeren Blatt zu erklären; dann prüfst du, was gefehlt hat. Vor der Prüfung fasst du die Wochenzusammenfassungen zu einem Überblick pro Thema zusammen und notierst, wie die Themen zusammenhängen. Solche kurzen, über mehrere Wochen verteilten Wiederholungen wirken meist deutlich besser als alles am Ende noch einmal zu lesen – und du merkst früh, welche Vorlesungen du nacharbeiten musst.</p>
<h2>Mit Aufzeichnungen arbeiten</h2>
<p>Wenn Vorlesungen aufgezeichnet werden, nutze die Aufnahme, um Lücken zu füllen und Definitionen zu prüfen, statt alles abzutippen. Notiere Zeitmarken für Stellen, die du dir noch einmal ansehen willst.</p>
<h2>Mit einer App arbeiten</h2>
<p>Wenn du deine Notizen tippst, liefert Text Summary dir nach dem Einfügen eine Summary, ein Highlight mit der Kernaussage der Vorlesung und eine Liste von Keywords – ein guter Ausgangspunkt für Karteikarten. Deine Ergebnisse bleiben mit Datum in „Summary Records“, so findest du die Zusammenfassung jeder Woche wieder. Prüfe, ob Definitionen und Formeln noch exakt stimmen, und ergänze eigene Fragen: Gelernt wird genau bei diesem Teil, den du selbst machst.</p>""",
     faq=[
        ("Wie lang sollte eine Vorlesungszusammenfassung sein?", "Etwa eine Seite oder weniger pro Vorlesung. Ist sie länger als die Hälfte deiner ursprünglichen Notizen, verdichte weiter."),
        ("Soll ich die Folien oder meine eigenen Notizen zusammenfassen?", "Beides: Die Folien sorgen für Genauigkeit, deine Notizen zeigen, was die Lehrperson betont oder mündlich erklärt hat."),
        ("Lohnt sich Zusammenfassen, wenn ich die Folien schon habe?", "Ja. Folien sind die Gliederung der Lehrperson; beim Zusammenfassen musst du die Gedanken selbst verstehen und verknüpfen."),
     ],
     related=["note-taking-methods", "students", "how-to-find-keywords"]),

dict(key="terms-and-conditions", kind="k1", lang="de", path="/de/zusammenfassen/agb/", emoji="\U0001F4DC",
     title="AGB lesen und zusammenfassen: worauf du achten solltest",
     desc="Tipps zum Lesen und Zusammenfassen von AGB und Datenschutzerklärungen: welche Abschnitte zuerst, was du notierst. Allgemeine Tipps, keine Rechtsberatung.",
     h1="AGB lesen und zusammenfassen",
     intro="Kaum jemand liest Nutzungsbedingungen vollständig, doch eine gezielte Zusammenfassung der Teile, die dich betreffen, dauert nur wenige Minuten. Das sind allgemeine Lesetipps zum besseren Verständnis – keine Rechtsberatung.",
     body="""<h2>Wichtig: keine Rechtsberatung</h2>
<p>Eine Zusammenfassung von AGB, ob von dir oder einem Tool geschrieben, ist nur eine Lesehilfe. Maßgeblich ist der vollständige Text, und Gesetze unterscheiden sich von Land zu Land. Bei Verträgen mit echten finanziellen oder rechtlichen Folgen – Mietverträge, Arbeitsverträge, Kredite – lies das ganze Dokument und frag bei Unklarheiten eine qualifizierte Fachperson.</p>
<h2>Wo du zuerst hinschaust</h2>
<p>Nutzungsbedingungen verwenden meist ähnliche Abschnittsüberschriften. Mit der Suchfunktion deines Browsers springst du direkt hin:</p>
<div class="table-scroll"><table>
<tr><th>Abschnitt</th><th>Was du notierst</th></tr>
<tr><td>Zahlung, Verlängerung, Kündigung</td><td>Wie abgerechnet wird, ob sich etwas automatisch verlängert, wie und wann du kündigst, Erstattungen</td></tr>
<tr><td>Daten und Datenschutz</td><td>Was erhoben und wie es genutzt wird, ob es weitergegeben oder verkauft wird, wie du es löschen lässt</td></tr>
<tr><td>Deine Inhalte</td><td>Welche Rechte du an hochgeladenen Inhalten einräumst</td></tr>
<tr><td>Änderungen der Bedingungen</td><td>Ob sie ohne Ankündigung geändert werden können und wie du informiert wirst</td></tr>
<tr><td>Beendigung</td><td>Wann dein Konto geschlossen werden kann und was mit deinen Daten passiert</td></tr>
<tr><td>Streitigkeiten</td><td>Wo und wie Konflikte geregelt werden</td></tr>
</table></div>
<h2>Eine Methode zum Zusammenfassen</h2>
<ol class="checks">
<li>Notiere Datum und Version des Dokuments – AGB ändern sich.</li>
<li>Lies die Abschnitte oben und schreib zu jedem eine Zeile in einfacher Sprache.</li>
<li>Suche nach Wörtern wie <i>automatisch, Gebühr, Dritte, weitergeben, speichern, verzichten, kündigen</i>.</li>
<li>Markiere alles Überraschende oder Unerwartete.</li>
<li>Liste Fragen auf, die der Text nicht beantwortet.</li>
</ol>
<div class="example"><b>Beispiel</b><p><i>Original (erfundene Klausel):</i> „Ihr Abonnement verlängert sich zum Ende jedes Abrechnungszeitraums automatisch, sofern Sie nicht mindestens 24 Stunden vor Ablauf des Zeitraums kündigen. Die Kündigung wird zum Ende des laufenden Zeitraums wirksam; bereits gezahlte Entgelte werden nicht erstattet, soweit gesetzlich nicht anders vorgeschrieben.“</p><p><i>Zusammenfassung:</i> Das Abo verlängert sich automatisch, wenn du nicht spätestens einen Tag vor Ablauf kündigst; die Kündigung stoppt die nächste Verlängerung, den laufenden Zeitraum bekommst du aber nicht erstattet, außer das Gesetz schreibt es vor.</p></div>
<h2>Tipps für einfache Sprache</h2>
<ul>
<li>Übersetze lange juristische Sätze in „du darfst / du darfst nicht / sie dürfen / sie werden“.</li>
<li>Behalte Bedingungen bei: „sofern nicht“, „außer“ und „mindestens 24 Stunden“ verändern den Sinn komplett.</li>
<li>Fasse Ausnahmen nicht weg – sie sind oft der wichtigste Teil.</li>
<li>Zitiere den genauen Wortlaut bei allem, worauf du dich später berufen musst.</li>
</ul>
<h2>Typische Fehler</h2>
<ul>
<li>Sich bei hohem Einsatz auf eine Zusammenfassung statt auf den vollständigen Text verlassen.</li>
<li>Übersehen, dass die AGB auf eine separate Datenschutzerklärung oder Preisliste verweisen.</li>
<li>Eine veraltete Version zusammenfassen.</li>
</ul>
<h2>Zwei Dienste vergleichen</h2>
<p>Wenn du zwischen Apps oder Diensten wählst, fasse für jeden dieselben Abschnitte in einer kleinen Tabelle zusammen: Preis und Verlängerung, Kündigung, Datenweitergabe und Kontolöschung. Nebeneinander fallen Unterschiede sofort auf, und du musst nur für die Punkte, die für deine Entscheidung zählen, in den vollständigen Text zurück.</p>
<h2>Mit einer App arbeiten</h2>
<p>Wenn du einen langen Abschnitt in Text Summary einfügst, bekommst du schnell eine Summary, ein Highlight und Keywords zur Orientierung, bevor du genau liest. KI-Zusammenfassungen können Ausnahmen und Bedingungen weglassen, die in juristischen Texten oft das Entscheidende sind – prüfe daher jedes wichtige Detail immer im Originalwortlaut.</p>""",
     faq=[
        ("Kann ich mich auf eine Zusammenfassung der AGB verlassen?", "Nur zur Orientierung. Maßgeblich ist der vollständige Text, und bei wichtigen Vereinbarungen solltest du ihn ganz lesen oder dich fachlich beraten lassen."),
        ("Welcher Teil der AGB ist am wichtigsten?", "Für die meisten: Zahlung und Kündigung, Daten und Datenschutz sowie die Rechte, die du an deinen Inhalten einräumst."),
        ("Wie behalte ich Änderungen der AGB im Blick?", "Speichere eine Kopie oder notiere Datum und Version, wenn du zustimmst, und lies Änderungsmitteilungen, wenn sie kommen."),
     ],
     related=["check-ai-summaries", "professionals", "how-to-find-keywords"]),
]

# ---------------------------------------------------------------- k2: für wen
PAGES += [
dict(key="students", kind="k2", lang="de", path="/de/fuer-wen/schueler-und-studierende/", emoji="\U0001F392",
     title="Zusammenfassen in Schule und Studium: schneller lernen",
     desc="Mit Zusammenfassungen schneller lesen, besser lernen und Hausarbeiten schreiben: Techniken, Prüfungstipps und verantwortungsvolle KI-Nutzung für Lernende.",
     h1="Zusammenfassen für Schüler und Studierende",
     intro="Zusammenfassen gehört zu den nützlichsten Lerntechniken überhaupt: Es hilft dir durch Leselisten, bei der Prüfungsvorbereitung und beim Schreiben besserer Arbeiten. So nutzt du es gut – mit und ohne KI.",
     body="""<h2>Wo Zusammenfassungen am meisten helfen</h2>
<ul>
<li><b>Leselisten:</b> Eine kurze Zusammenfassung nach jedem Text oder Kapitel bedeutet, dass du nie alles noch einmal lesen musst, um dich zu erinnern.</li>
<li><b>Prüfungsvorbereitung:</b> Wer die Notizen eines Semesters auf wenige Seiten verdichtet, sieht, was er kann und was nicht.</li>
<li><b>Hausarbeiten und Referate:</b> Zusammenfassungen deiner Quellen machen es viel leichter, Autoren zu vergleichen und eine Argumentation aufzubauen.</li>
<li><b>Gruppenarbeit:</b> Eine gemeinsame Zusammenfassung bringt alle schnell auf denselben Stand.</li>
</ul>
<h2>Zusammenfassen, um zu lernen – nicht nur, um zu kürzen</h2>
<p>Gelernt wird durch die Anstrengung, zu entscheiden, was wichtig ist, und es in eigene Worte zu fassen. Ein paar Gewohnheiten sorgen dafür, dass sich diese Mühe lohnt:</p>
<ol class="checks">
<li><b>Erst das Buch zuklappen.</b> Schreib nach einem Abschnitt auf, was du behalten hast, und prüfe und korrigiere es dann.</li>
<li><b>In eigenen Worten schreiben.</b> Wenn du einen Gedanken nicht umformulieren kannst, hast du ihn vermutlich noch nicht verstanden.</li>
<li><b>Fragen ergänzen.</b> Mach aus jedem Hauptpunkt eine Frage und frag dich später selbst ab.</li>
<li><b>Definitionen und Formeln exakt übernehmen</b> – genau diese Details bringen in Prüfungen Punkte.</li>
<li><b>Regelmäßig wiederholen.</b> Kurze, über Tage und Wochen verteilte Wiederholungen schlagen eine lange Sitzung.</li>
</ol>
<h2>Zusammenfassungen für verschiedene Fächer</h2>
<div class="table-scroll"><table>
<tr><th>Fach</th><th>Schwerpunkt der Zusammenfassung</th></tr>
<tr><td>Naturwissenschaften</td><td>Definitionen, Prozesse, Ursache und Wirkung, Formeln</td></tr>
<tr><td>Geschichte und Sozialwissenschaften</td><td>Ereignisse, Ursachen, Folgen, zentrale Argumente und Daten</td></tr>
<tr><td>Literatur</td><td>Handlung, Entwicklung der Figuren, Themen, wichtige Zitate mit Seitenzahl</td></tr>
<tr><td>Fremdsprachen</td><td>Hauptgedanken, neuer Wortschatz, nützliche Wendungen</td></tr>
</table></div>
<div class="example"><b>Beispiel</b><p><i>Original (erfundener Lehrbuchtext):</i> „Die Fotosynthese findet vor allem in den Blättern der Pflanzen statt. Mithilfe der Energie des Sonnenlichts wandeln die Chloroplasten Kohlenstoffdioxid aus der Luft und Wasser aus dem Boden in Glukose um, die der Pflanze als Energiequelle und zum Wachstum dient. Als Nebenprodukt wird Sauerstoff freigesetzt.“</p><p><i>Zusammenfassung:</i> Bei der Fotosynthese wandeln Pflanzen mit Sonnenlicht Kohlenstoffdioxid und Wasser in energiereiche Glukose um und geben dabei Sauerstoff ab.</p></div>
<h2>KI-Zusammenfassungen verantwortungsvoll nutzen</h2>
<p>KI-Tools können Zeit sparen, bergen aber für Lernende echte Risiken:</p>
<ul>
<li><b>Genauigkeit:</b> KI-Zusammenfassungen können Nuancen übersehen, Gedanken vermischen oder Fakten falsch wiedergeben. Prüfe Wichtiges an der Quelle.</li>
<li><b>Wissenschaftliche Redlichkeit:</b> Eine KI-Zusammenfassung als eigene Leistung abzugeben, kann gegen die Regeln deiner Schule oder Hochschule verstoßen. Lies die Vorgaben deines Kurses und frag im Zweifel nach.</li>
<li><b>Zitieren:</b> Zitiere die Originalquelle, die du zusammengefasst hast, nicht das Tool. Manche Hochschulen verlangen zusätzlich eine Angabe, dass du KI genutzt hast.</li>
<li><b>Lernen:</b> Wenn die KI das ganze Zusammenfassen übernimmt, überspringst du genau den Schritt, der dich etwas behalten lässt.</li>
</ul>
<p>Ein guter Mittelweg: Schreib zuerst deine eigene Zusammenfassung und vergleiche sie dann mit einer KI-Fassung, um zu sehen, was dir entgangen ist – oder nutze eine KI-Zusammenfassung, um zu entscheiden, welche Texte du genau studierst.</p>
<h2>Wie Text Summary dazu passt</h2>
<p>Auf iPhone oder iPad fügst du einen Text oder deine getippten Notizen in Text Summary ein und tippst auf „Summarize text“. Das Ergebnis liefert einen Summary-Absatz, ein Highlight mit dem Kernpunkt und einige Keywords – ein schneller Weg, dein Verständnis zu prüfen oder Karteikarten zu erstellen. Frühere Ergebnisse bleiben mit Datum in „Summary Records“, so findest du die Zusammenfassungen eines ganzen Semesters leicht wieder. Für schnelle Kernsätze ohne App probier den kostenlosen <a href="/de/text-zusammenfassen/">Online-Zusammenfasser</a>.</p>""",
     faq=[
        ("Ist die Nutzung eines Zusammenfassungs-Tools Schummeln?", "Um einen Text zu verstehen, ist sie meist in Ordnung; das Ergebnis als eigene Arbeit abzugeben, oft nicht. Entscheidend sind die Regeln deiner Schule oder Hochschule – prüfe sie."),
        ("Wie zitiere ich etwas, das ich zusammengefasst habe?", "Gib Autor und Werk im vorgeschriebenen Zitierstil an – genau wie bei einer Paraphrase bzw. einem indirekten Zitat."),
        ("Wie lerne ich am besten mit Zusammenfassungen?", "Frag dich mit Fragen aus deinen Zusammenfassungen selbst ab, statt sie nur wieder zu lesen, und verteile die Wiederholungen auf mehrere Tage."),
        ("Wie lang sollten meine Lernzusammenfassungen sein?", "Kurz genug, um sie schnell zu wiederholen: Etwa eine Seite pro Vorlesung oder Kapitel ist ein gutes Ziel."),
     ],
     related=["lecture-notes", "summarize-without-plagiarism", "note-taking-methods"]),

dict(key="researchers", kind="k2", lang="de", path="/de/fuer-wen/forschende/", emoji="\U0001F9EA",
     title="Zusammenfassen für Forschende: Literaturrecherche leichter",
     desc="Wie Forschende mit Zusammenfassungen Studien sichten, Literaturüberblicke aufbauen und Lesenotizen ordnen – und wo KI-Zusammenfassungen helfen oder versagen.",
     h1="Zusammenfassen für Forschende",
     intro="Forschung heißt, weit mehr zu lesen, als man behalten kann. Eine konsequente Zusammenfassungsroutine macht aus dieser Lektüre eine durchsuchbare, wiederverwendbare Grundlage für Literaturüberblicke, Anträge und Publikationen.",
     body="""<h2>Zusammenfassungen in drei Tiefen</h2>
<p>Nicht jede Studie verdient denselben Aufwand. Viele Forschende arbeiten in Stufen:</p>
<div class="table-scroll"><table>
<tr><th>Stufe</th><th>Zusammenfassung</th><th>Zweck</th></tr>
<tr><td>Sichtung</td><td>Ein oder zwei Sätze</td><td>Entscheiden, ob eine Studie relevant ist</td></tr>
<tr><td>Lesenotizen</td><td>Strukturierte Zusammenfassung, 100–200 Wörter</td><td>Fragestellung, Methode, Ergebnisse, Grenzen festhalten</td></tr>
<tr><td>Synthese</td><td>Thematische Zusammenfassungen über mehrere Studien</td><td>Ergebnisse vergleichen, Lücken erkennen, Argumente aufbauen</td></tr>
</table></div>
<h2>Eine strukturierte Notiz für jede Studie</h2>
<ol class="checks">
<li>Vollständige Quellenangabe und eine dauerhafte Kennung wie die DOI.</li>
<li>Forschungsfrage oder Ziel.</li>
<li>Design, Stichprobe und Kontext.</li>
<li>Hauptergebnisse, zentrale Zahlen exakt übernommen.</li>
<li>Schlussfolgerungen der Autoren.</li>
<li>Limitationen – ihre und deine.</li>
<li>Bezug zu deinem Projekt, in einer Zeile.</li>
<li>Schlagwörter oder Tags zum späteren Wiederfinden.</li>
</ol>
<p>Die letzten beiden Punkte lassen die meisten weg – und bereuen es am häufigsten. Eine ausführliche Anleitung findest du unter <a href="/de/zusammenfassen/studie/">Studie zusammenfassen</a>.</p>
<h2>Von Zusammenfassungen zur Synthese</h2>
<p>Ein Literaturüberblick ist keine Aneinanderreihung von Zusammenfassungen. Wenn du Notizen zu vielen Studien hast, gruppiere sie nach Thema, Methode oder Ergebnis und fasse jede Gruppe zusammen: wo Studien übereinstimmen, wo sie sich widersprechen und warum sie sich unterscheiden könnten (Stichprobe, Messinstrumente, Kontext). Die einzelnen Zusammenfassungen sind das Rohmaterial; die Synthese ist dein eigener Beitrag.</p>
<div class="example"><b>Beispiel</b><p><i>Original (erfundene Ergebnisse dreier Studien):</i> „Studie A fand, dass eine Lese-App den Wortschatz von Neunjährigen über 8 Wochen verbesserte. Studie B fand bei Zwölfjährigen über 4 Wochen keinen Unterschied. Studie C mit Erwachsenen fand Zuwächse nur bei Teilnehmenden, die die App täglich nutzten.“</p><p><i>Synthese:</i> Die Befundlage zu Lese-Apps ist uneinheitlich: Zuwächse zeigen sich bei jüngeren Kindern, längerer Nutzung oder täglicher Übung – Alter und Nutzungsintensität könnten also wichtiger sein als die App selbst.</p></div>
<h2>Wo KI-Zusammenfassungen helfen – und wo nicht</h2>
<p><b>Hilfreich:</b> große Trefferlisten vorsortieren, den Kern einer Studie außerhalb des eigenen Fachs erfassen, eine erste Notiz entwerfen, die du dann korrigierst, Schlagwörter fürs Taggen herausziehen.</p>
<p><b>Riskant:</b> exakte Zahlen wiedergeben, Ergebnisse von Spekulation unterscheiden, methodische Einschränkungen erfassen und alles, bei dem eine feine Einschränkung den Sinn ändert. KI-Zusammenfassungen können auch Dinge selbstbewusst behaupten, die gar nicht in der Studie stehen. Zitiere eine Studie nie allein auf Grundlage einer Zusammenfassung.</p>
<p>Prüfe die Richtlinien deiner Hochschule, deiner Förderer und der Zielzeitschriften zum KI-Einsatz und füge keine unveröffentlichten, vertraulichen oder personenbezogenen Studiendaten in externe Tools ein.</p>
<h2>Zusammenfassungen auffindbar halten</h2>
<p>Eine Zusammenfassung, die du nicht wiederfindest, ist verlorene Arbeit. Speichere jede Notiz zusammen mit der Quelle, idealerweise in einem Literaturverwaltungsprogramm oder einem einzigen durchsuchbaren Notizsystem, und nutze einheitliche Tags für Themen, Methoden und Zielgruppen. Ergänze, wann du die Studie gelesen hast und ob vollständig oder nur gesichtet. Wenn du Monate später zu einem Thema zurückkehrst, sagen dir diese Metadaten sofort, welchen Zusammenfassungen du trauen kannst und welche einen zweiten Blick in die Studie brauchen.</p>
<h2>Wie Text Summary dazu passt</h2>
<p>Für einen schnellen ersten Durchgang auf Handy oder Tablet fügst du ein Abstract, einen Diskussionsteil oder deine eigenen Notizen in Text Summary ein. Du bekommst eine Summary, ein Highlight mit dem zentralen Punkt und Keywords, die zu Tags in deiner Literaturverwaltung werden können. „Summary Records“ speichert jedes Ergebnis mit Datum. Betrachte das als Sichtungshilfe und prüfe alles an der Studie, bevor es in deinen Text einfließt.</p>""",
     faq=[
        ("Wie ausführlich sollten meine Lesenotizen sein?", "So ausführlich, dass du die Studie nicht erneut öffnen musst, um ihr Hauptergebnis korrekt zu zitieren – meist 100–200 Wörter in fester Struktur."),
        ("Können KI-Zusammenfassungen das Lesen der Studie ersetzen?", "Nicht für alles, was du zitierst oder worauf du aufbaust. Sie eignen sich nur zur Sichtung und Orientierung."),
        ("Wie ordne ich Zusammenfassungen für einen Literaturüberblick?", "Versieh jede mit Tags zu Themen und Methoden und gruppiere sie dann, um Ergebnisse zu vergleichen, statt Studien einzeln zu beschreiben."),
     ],
     related=["research-paper", "how-to-write-an-abstract", "check-ai-summaries"]),

dict(key="professionals", kind="k2", lang="de", path="/de/fuer-wen/berufstaetige/", emoji="\U0001F4BC",
     title="Zusammenfassen im Job: Berichte, E-Mails und Meetings",
     desc="Wie Berufstätige mit Zusammenfassungen Zeit sparen: Chefs briefen, Meetings zusammenfassen, Berichte verarbeiten und E-Mails schreiben, die gelesen werden.",
     h1="Zusammenfassen für Berufstätige",
     intro="Im Job spart jeder, der klar sagen kann, worauf es ankommt, allen anderen Zeit. Zusammenfassungen helfen dir, Berichte und Mailverläufe schneller zu verarbeiten, und machen deine eigenen Updates und E-Mails für andere viel leichter umsetzbar.",
     body="""<h2>Wo sich Zusammenfassen im Job auszahlt</h2>
<ul>
<li><b>Nach oben berichten:</b> Führungskräfte und Kunden wollen das Ergebnis zuerst. Eine Zusammenfassung in drei Zeilen entscheidet oft, ob dein längeres Dokument gelesen wird.</li>
<li><b>Meetings:</b> Ein klarer Überblick über Entscheidungen und Aufgaben verhindert Wiederholungstermine. Siehe <a href="/de/zusammenfassen/besprechungsnotizen/">Besprechungsnotizen zusammenfassen</a>.</li>
<li><b>E-Mail:</b> Wer einen langen Verlauf für eine neu hinzugekommene Kollegin zusammenfasst, spart ihr eine halbe Stunde. Siehe <a href="/de/zusammenfassen/e-mail/">E-Mails zusammenfassen</a>.</li>
<li><b>Berichte und Recherche:</b> aus einem 40-seitigen Branchenbericht eine halbe Seite machen, die dein Team auch liest.</li>
<li><b>Übergabe:</b> Eine Zusammenfassung zum Projektstand ist das wertvollste Dokument, das du vor dem Urlaub hinterlassen kannst.</li>
</ul>
<h2>Mit dem Ergebnis beginnen</h2>
<p>Viele Leitfäden für berufliches Schreiben empfehlen, Fazit oder Bitte an den Anfang zu stellen – oft BLUF genannt, „Bottom Line Up Front“. Ein Vergleich:</p>
<div class="table-scroll"><table>
<tr><th>Versteckt</th><th>Ergebnis zuerst</th></tr>
<tr><td>„Nach unserer Analyse der Q2-Daten aller Regionen und mehreren Gesprächen mit den Vertriebsleitungen haben wir eine Reihe von Mustern festgestellt ...“</td><td>„Empfehlung: 15 % des Eventbudgets in Online-Kampagnen verlagern. Laut Q2-Daten konvertierten Online-Leads doppelt so oft und zu geringeren Kosten.“</td></tr>
</table></div>
<h2>Eine schnelle Struktur für jede Zusammenfassung im Job</h2>
<ol class="checks">
<li><b>Ergebnis:</b> Fazit, nötige Entscheidung oder Bitte.</li>
<li><b>Warum:</b> zwei, drei zentrale Fakten, die es stützen.</li>
<li><b>Wie es weitergeht:</b> Aufgaben, Zuständige, Termine.</li>
<li><b>Wo es mehr gibt:</b> Link oder Anhang mit Details.</li>
</ol>
<div class="example"><b>Beispiel</b><p><i>Original (erfundenes Status-Update):</i> „Diese Woche haben wir die Tests des neuen Checkouts unter Android abgeschlossen und zwei kleinere Layoutfehler gefunden, die inzwischen behoben sind. Die iOS-Tests haben am Mittwoch begonnen und sind etwa zur Hälfte erledigt. Der Zahlungsdienstleister hat bestätigt, dass seine Testumgebung am Montag wegen Wartung nicht verfügbar ist, daher haben wir den letzten Testlauf auf Dienstag verschoben.“</p><p><i>Zusammenfassung:</i> Der Checkout liegt im Plan: Android ist getestet und korrigiert, iOS zur Hälfte, und der letzte Test rückt wegen Wartungsarbeiten beim Zahlungsdienstleister von Montag auf Dienstag.</p></div>
<h2>Tipps für Zusammenfassungen, die gelesen werden</h2>
<ul>
<li>Schreib für eine Person. Was muss sie entscheiden oder tun?</li>
<li>Nenne Zahlen mit Kontext („12 % mehr als im Vorquartal“), keine nackten Werte.</li>
<li>Streiche Fachjargon, den deine Leser nicht teilen.</li>
<li>Bleib bei einer Bildschirmseite.</li>
</ul>
<h2>KI-Zusammenfassungen im Job</h2>
<p>KI kann dir schnell einen ersten Entwurf liefern, verantwortlich für das Verschickte bleibst aber du. Prüfe Zahlen, Namen und Zusagen an der Quelle und halte dich an die Richtlinien deines Unternehmens, welche Dokumente in externe Tools dürfen – Kunden-, Personen- und vertrauliche Daten oft nicht.</p>
<h2>Zusammenfassungen in Präsentationen</h2>
<p>Für Folien gilt dasselbe Prinzip. Beginne mit einer einzigen Folie, die Fazit und Empfehlung nennt, und nutze die übrigen Folien als Beleg. Hat jemand aus der Geschäftsleitung nur fünf Minuten, ist diese erste Folie deine ganze Präsentation – sie muss also für sich allein stehen können. Am Ende fasst du Entscheidungen und nächste Schritte kurz zusammen.</p>
<h2>Wie Text Summary dazu passt</h2>
<p>Wenn du zwischen zwei Terminen einen langen Artikel, einen Berichtsabschnitt oder einen Newsletter durcharbeiten musst, füge ihn auf iPhone oder iPad in Text Summary ein. Summary, Highlight und Keywords liefern dir das Wesentliche in Sekunden, über die Vorlesefunktion kannst du unterwegs zuhören, und „Summary Records“ bewahrt frühere Ergebnisse mit Datum auf. Formuliere das Ergebnis in eigene Worte um, bevor du es weitergibst.</p>""",
     faq=[
        ("Was bedeutet BLUF?", "Bottom Line Up Front: Beginne mit Fazit, Empfehlung oder Bitte und liefere danach die Details."),
        ("Wie lang sollte eine Zusammenfassung für meine Führungskraft sein?", "Idealerweise in unter einer Minute lesbar – ein paar Zeilen oder Stichpunkte mit Link zum vollständigen Dokument."),
        ("Darf ich Firmendokumente in KI-Tools einfügen?", "Nur wenn die Richtlinien deines Unternehmens es erlauben. Frag im Zweifel nach und entferne vertrauliche Angaben."),
     ],
     related=["report", "email", "meeting-notes"]),

dict(key="writers", kind="k2", lang="de", path="/de/fuer-wen/autoren/", emoji="\U0001F58B️",
     title="Zusammenfassen für Autoren: Exposé, Klappentext, Recherche",
     desc="Wie Autoren und Blogger zusammenfassen: Pitch in einem Satz, Exposé, Klappentext, Meta-Description, Recherchenotizen und der Test für den eigenen Entwurf.",
     h1="Zusammenfassen für Autorinnen und Autoren",
     intro="Wer schreibt, fasst ständig zusammen: beim Pitch für eine Geschichte, beim Verdichten von Recherche, beim Klappentext oder der Meta-Description oder bei der Frage, ob ein Entwurf seinen Punkt wirklich trifft. Jede dieser Aufgaben braucht eine etwas andere Art von Zusammenfassung.",
     body="""<h2>Die Zusammenfassungen, die Schreibende brauchen</h2>
<div class="table-scroll"><table>
<tr><th>Art</th><th>Typische Länge</th><th>Zweck</th></tr>
<tr><td>Logline oder Pitch in einem Satz</td><td>Ein Satz</td><td>Sagen, worum es geht und warum es interessant ist</td></tr>
<tr><td>Exposé bzw. Synopsis</td><td>Für einen Roman oft ein bis zwei Seiten, aber die Vorgaben jeder Agentur oder jedes Verlags beachten</td><td>Die ganze Geschichte zeigen, einschließlich Ende</td></tr>
<tr><td>Klappentext</td><td>Grob 100–200 Wörter</td><td>Leser neugierig machen, ohne das Ende zu verraten</td></tr>
<tr><td>Vorspann oder Teaser eines Artikels</td><td>Ein oder zwei Sätze</td><td>Sagen, was der Text den Lesern bringt</td></tr>
<tr><td>Meta-Description</td><td>Etwa 150–160 Zeichen</td><td>Eine Webseite für die Suchergebnisse zusammenfassen</td></tr>
</table></div>
<p>Beachte den Unterschied zwischen Synopsis und Klappentext: Die Synopsis verrät alles, auch das Ende; der Klappentext verkauft die Ausgangslage und hält die Auflösung zurück.</p>
<h2>Den eigenen Entwurf zusammenfassen</h2>
<p>Einer der besten Überarbeitungstests: Schreib eine kurze Zusammenfassung deines Entwurfs, <b>ohne hineinzuschauen</b>. Fällt dir das schwer, hat der Text womöglich noch kein klares Zentrum. Vergleiche die Zusammenfassung dann mit dem Entwurf: Jeder Abschnitt sollte dem Punkt dienen, den du gerade notiert hast. Abschnitte, die das nicht tun, sind Kandidaten zum Streichen.</p>
<p>Ein weiterer nützlicher Test: Lass deinen Entwurf durch einen Zusammenfasser laufen und schau, was herauskommt. Wenn Highlight oder Kernsätze nicht dem entsprechen, worum es deiner Meinung nach geht, übersehen Leser deinen Punkt vielleicht auch.</p>
<h2>Zusammenfassungen für die Recherche</h2>
<ol class="checks">
<li>Fasse jede Quelle beim Lesen in eigenen Worten zusammen, mit vollständiger Quellenangabe.</li>
<li>Kennzeichne wörtliche Zitate deutlich, damit du sie später nie mit deiner Paraphrase verwechselst.</li>
<li>Notiere Seitenzahlen oder URLs und das Abrufdatum.</li>
<li>Schreib eine Zeile dazu, wie die Quelle in deinen Text passt.</li>
</ol>
<p>Zitate und Zusammenfassungen von Anfang an zu trennen, ist der einfachste Weg, versehentliche Plagiate zu vermeiden. Siehe <a href="/de/ratgeber/ohne-plagiat-zusammenfassen/">ohne Plagiat zusammenfassen</a>.</p>
<div class="example"><b>Beispiel</b><p><i>Original (erfundene Ausgangslage):</i> „Nach dem Tod ihres Großvaters erbt eine Tontechnikerin seine Sammlung alter Tonbänder und entdeckt, dass eines davon ein Gespräch über einen Brand festhält, der vor fünfzig Jahren die Mühle des Ortes zerstörte – einen Brand, der allen als Unfall verkauft wurde.“</p><p><i>Pitch in einem Satz:</i> Eine Tontechnikerin findet in der Sammlung ihres verstorbenen Großvaters ein Band, das nahelegt, dass der berühmte Mühlenbrand ihres Heimatorts kein Unfall war.</p></div>
<h2>Tipps für knappe Zusammenfassungen</h2>
<ul>
<li>Nutze konkrete Substantive und aktive Verben; Adjektive streichst du zuerst.</li>
<li>Benenne den zentralen Konflikt oder die zentrale Frage.</li>
<li>Sag beim Pitch, was auf dem Spiel steht.</li>
<li>Zähl nach: Nutze bei festen Grenzen einen <a href="/de/woerter-zaehlen/">Wort- und Zeichenzähler</a>.</li>
</ul>
<h2>Interviews und Quellen zusammenfassen</h2>
<p>Schreib nach einem Interview eine kurze Zusammenfassung, solange alles frisch ist: die drei wichtigsten Aussagen der Person, Fakten, die du prüfen musst, und die besten wörtlichen Zitate mit Zeitmarke. Kennzeichne klar, was Zitat und was deine Paraphrase ist. Das beschleunigt das Schreiben und schützt dich davor, jemanden später falsch zu zitieren.</p>
<h2>Wie Text Summary dazu passt</h2>
<p>Füge einen Entwurf, ein Interviewtranskript oder Recherchenotizen auf iPhone oder iPad in Text Summary ein, um Summary, Highlight und Keywords zu sehen. Das Highlight ist ein praktischer Plausibilitätscheck, ob dein Hauptpunkt ankommt, und die Keywords können Tags oder Suchbegriffe liefern. Nutze die App als Spiegel, nicht als Ghostwriter – Pitch und Klappentext sollten nach dir klingen.</p>""",
     faq=[
        ("Was ist der Unterschied zwischen Synopsis und Klappentext?", "Eine Synopsis fasst die ganze Geschichte samt Ende zusammen, meist für Agenturen oder Verlage. Ein Klappentext ist Werbetext, der neugierig macht, ohne zu spoilern."),
        ("Wie lang ist eine Meta-Description?", "Suchmaschinen zeigen meist rund 150–160 Zeichen an – peile also eine vollständige Zusammenfassung in diesem Rahmen an."),
        ("Wie hilft mir Zusammenfassen beim Überarbeiten?", "Wenn du deinen Entwurf nicht in ein, zwei Sätzen zusammenfassen kannst, ist sein Fokus vielleicht unklar; Abschnitte, die der Zusammenfassung nicht dienen, können oft weg."),
     ],
     related=["tldr-meaning", "summary-vs-paraphrase", "how-to-find-keywords"]),

dict(key="teachers", kind="k2", lang="de", path="/de/fuer-wen/lehrkraefte/", emoji="\U0001F34E",
     title="Zusammenfassen unterrichten: Übungen und Tipps für Lehrkräfte",
     desc="So bringen Lehrkräfte das Zusammenfassen bei: Unterrichtsübungen, ein einfaches Bewertungsraster, Hilfen für verschiedene Niveaus und der Umgang mit KI-Tools.",
     h1="Zusammenfassen für Lehrkräfte",
     intro="Zusammenfassen ist eine Kernkompetenz beim Lesen und Schreiben – und vielen Lernenden fällt es schwerer als gedacht. Diese Ideen helfen dir, es Schritt für Schritt zu vermitteln und offen mit der Klasse über KI-Zusammenfasser zu sprechen.",
     body="""<h2>Warum Lernende mit Zusammenfassungen kämpfen</h2>
<p>Häufig werden Sätze abgeschrieben, jedes Detail übernommen, eigene Meinungen ergänzt oder die Hauptaussage ganz verfehlt. Dahinter stecken zwei Fähigkeiten: <b>erkennen, was wichtig ist</b>, und <b>es mit neuen Worten wiedergeben</b>. Es hilft, beide getrennt zu üben.</p>
<h2>Übungen für den Unterricht</h2>
<ol class="checks">
<li><b>Schlagzeile finden:</b> Die Lernenden schreiben zu einem Absatz eine Schlagzeile mit höchstens acht Wörtern. So müssen sie die Hauptaussage finden.</li>
<li><b>Schrumpfende Zusammenfassung:</b> einen Text in 50, dann 25, dann 10 Wörtern zusammenfassen. Besprecht, was bei jedem Schritt wegfiel.</li>
<li><b>Behalten, streichen, verbinden:</b> Die Lernenden markieren in einem Absatz Sätze als wesentlich, stützend oder verzichtbar.</li>
<li><b>Wer – wollte – aber – deshalb – schließlich:</b> ein klassisches Raster für erzählende Texte, das jüngere Kinder durch Figur, Ziel, Problem, Lösung und Ausgang führt.</li>
<li><b>Text verdecken:</b> lesen, Buch zuklappen, aufschreiben, was hängen geblieben ist, dann prüfen und korrigieren.</li>
<li><b>Zusammenfassungen vergleichen:</b> zwei oder drei Zusammenfassungen desselben Textes zeigen und beurteilen lassen, welche am besten ist und warum.</li>
</ol>
<h2>Ein einfaches Bewertungsraster</h2>
<div class="table-scroll"><table>
<tr><th>Kriterium</th><th>Starke Zusammenfassung</th></tr>
<tr><td>Hauptaussage</td><td>Gibt den Kern korrekt und früh wieder</td></tr>
<tr><td>Wichtige Stützen</td><td>Enthält die wichtigen Punkte, nicht Nebensächliches</td></tr>
<tr><td>Eigene Worte</td><td>Umformuliert; Zitate sind gekennzeichnet und belegt</td></tr>
<tr><td>Neutralität</td><td>Keine eigene Meinung; Gedanken werden dem Autor zugeordnet</td></tr>
<tr><td>Knappheit</td><td>Innerhalb der Längenvorgabe, ohne Wiederholungen</td></tr>
</table></div>
<div class="example"><b>Beispiel</b><p><i>Original (erfundener Unterrichtstext):</i> „Bienen sind für viele Nutzpflanzen wichtig. Wenn sie auf der Suche nach Nektar von Blüte zu Blüte fliegen, tragen sie Pollen mit, den die Pflanzen brauchen, um Früchte und Samen zu bilden. Gibt es weniger Bienen, fällt die Ernte für die Landwirte womöglich kleiner aus.“</p><p><i>Musterzusammenfassung:</i> Bienen helfen Nutzpflanzen, indem sie Pollen zwischen Blüten übertragen; weniger Bienen können daher kleinere Ernten bedeuten.</p></div>
<h2>Über KI-Zusammenfasser sprechen</h2>
<p>Lernende begegnen KI-Zusammenfassern, ob sie im Unterricht erlaubt sind oder nicht. Hilfreiche Gespräche sind:</p>
<ul>
<li><b>Regeln ausdrücklich machen</b> – für jede Aufgabe: erlaubt, erlaubt mit Kennzeichnung oder nicht erlaubt.</li>
<li><b>KI-Ergebnisse gemeinsam kritisieren.</b> Die Lernenden vergleichen eine KI-Zusammenfassung mit der Quelle und finden, was fehlt, verzerrt oder hinzugefügt ist. Genau das trainiert das Urteilsvermögen, das eine Zusammenfassung erfordert.</li>
<li><b>Den Prozess bewerten,</b> nicht nur das Produkt – Anmerkungen, Entwürfe und Reflexionen zeigen Verständnis.</li>
<li><b>Über Quellenangaben sprechen:</b> Die Quelle ist immer der ursprüngliche Autor, egal welches Tool geholfen hat.</li>
</ul>
<h2>Differenzieren</h2>
<p>Für jüngere oder unsichere Lesende eignen sich Satzanfänge („Der Text handelt hauptsächlich von ...“, „Die Autorin erklärt, dass ...“) und kürzere, klar gegliederte Texte. Fortgeschrittene bekommen argumentative Texte mit Gegenargumenten oder Zusammenfassungen mit fester Länge.</p>
<h2>Rückmeldung zu Zusammenfassungen geben</h2>
<p>Gezieltes Feedback wirkt besser, als jeden Fehler anzustreichen. Lass die Lernenden ihren Hauptaussage-Satz unterstreichen und prüfe ihn zuerst – ist er falsch, ist es der Rest auch. Markiere dann abgeschriebene Formulierungen und eingeschlichene Meinungen. Eine Zusammenfassung anhand deines Feedbacks zu überarbeiten, lehrt mehr, als mehrere neue zu schreiben.</p>
<h2>Wie Text Summary dazu passt</h2>
<p>Auf iPhone oder iPad erstellt Text Summary aus jedem eingefügten Text eine Summary, ein Highlight und Keywords. Dieses dreiteilige Ergebnis kann ein guter Impuls im Unterricht sein: Passt das Highlight zur Hauptaussage, die die Klasse gefunden hat? Sind die Keywords die richtigen? Zum Vergleichen und Diskutieren eingesetzt, stärkt es die Fähigkeit, statt sie zu ersetzen. Beachte die Regeln deiner Schule zur KI-Nutzung durch Lernende.</p>""",
     faq=[
        ("Ab welchem Alter können Kinder zusammenfassen lernen?", "Einfaches Nacherzählen beginnt früh; strukturiertes Zusammenfassen von Sachtexten wird oft gegen Ende der Grundschule eingeführt und in der Sekundarstufe vertieft."),
        ("Wie verhindere ich, dass Sätze abgeschrieben werden?", "Lass Zusammenfassungen mit verdecktem Text schreiben und die Genauigkeit erst danach prüfen."),
        ("Sollten Lernende KI-Zusammenfasser nutzen dürfen?", "Das hängt von den Regeln deiner Schule und deinen Lernzielen ab. Klare Vorgaben für jede Aufgabe wirken besser als ein Pauschalverbot."),
     ],
     related=["how-to-write-a-summary", "check-ai-summaries", "students"]),

dict(key="language-learners", kind="k2", lang="de", path="/de/fuer-wen/sprachlernende/", emoji="\U0001F30D",
     title="Zusammenfassen beim Sprachenlernen: besser lesen und schreiben",
     desc="Wie Sprachlernende mit Zusammenfassungen längere Texte lesen, Wortschatz aufbauen und Schreiben üben – mit Tipps je Niveau und nützlichen englischen Wendungen.",
     h1="Zusammenfassen für Sprachlernende",
     intro="Zusammenfassen ist eine starke Übung beim Sprachenlernen: Es verbindet Leseverstehen, Wortschatz und Schreiben in einer Aufgabe. Außerdem ist es ein häufiger Aufgabentyp in vielen Sprachprüfungen.",
     body="""<h2>Warum Zusammenfassen beim Lernen hilft</h2>
<ul>
<li><b>Verstehen:</b> Was du nicht verstanden hast, kannst du nicht zusammenfassen – die Übung zeigt dir ehrlich, wo die Lücken sind.</li>
<li><b>Wortschatz:</b> Gedanken neu zu formulieren zwingt dich zu Synonymen und neuen Strukturen.</li>
<li><b>Schreiben:</b> Eine Zusammenfassung ist kurze, fokussierte Schreibübung mit klarer Vorlage – dem Originaltext.</li>
<li><b>Prüfungen:</b> Viele Sprach- und Hochschulzugangsprüfungen enthalten Zusammenfassungen oder kombinierte Lese-Schreib-Aufgaben.</li>
</ul>
<h2>Eine Methode für Lernende</h2>
<ol class="checks">
<li><b>Den richtigen Text wählen.</b> Etwas über deinem Niveau und kurz genug, um ihn zweimal zu lesen.</li>
<li><b>Erstes Lesen: nur den Kern.</b> Kein Wörterbuch. Worum geht es?</li>
<li><b>Zweites Lesen: Details.</b> Schlag nur die Wörter nach, die du für die Hauptpunkte brauchst.</li>
<li><b>Die Hauptaussage finden</b> und in einem einfachen Satz aufschreiben.</li>
<li><b>Die Zusammenfassung schreiben</b> – mit geschlossenem Text, in Sätzen, bei denen du dir sicher bist.</li>
<li><b>Vergleichen und korrigieren.</b> Prüfe den Inhalt am Text und die Grammatik mit Lehrkraft, Tandempartner oder Nachschlagewerk.</li>
<li><b>Eine Vokabelliste führen</b> mit den neuen Wörtern und Wendungen, die du benutzt hast.</li>
</ol>
<h2>Nützliche Wendungen für Zusammenfassungen auf Englisch</h2>
<p>Viele, die Englisch lernen, brauchen diese Formulierungen in Schule, Studium und Prüfungen:</p>
<div class="table-scroll"><table>
<tr><th>Zweck</th><th>Wendungen</th></tr>
<tr><td>Text vorstellen</td><td>The article / text is about... ; In this essay, the author...</td></tr>
<tr><td>Gedanken wiedergeben</td><td>The author argues / explains / suggests / points out that...</td></tr>
<tr><td>Punkt ergänzen</td><td>She also notes that... ; In addition, ...</td></tr>
<tr><td>Gegensatz</td><td>However, ... ; On the other hand, ...</td></tr>
<tr><td>Abschließen</td><td>The author concludes that... ; Overall, the text shows...</td></tr>
</table></div>
<div class="example"><b>Beispiel</b><p><i>Original (erfundener Text):</i> „Viele glauben, als Erwachsener eine Sprache zu lernen, sei fast unmöglich. Tatsächlich lernen Erwachsene Grammatik und Wortschatz anfangs oft schneller als Kinder, weil sie Strategien nutzen und gezielt üben können. Kinder sind vor allem langfristig bei der Aussprache im Vorteil.“</p><p><i>Zusammenfassung:</i> Der Text erklärt, dass Erwachsene Sprachen gut lernen können und anfangs oft schneller vorankommen als Kinder, auch wenn Kinder langfristig meist eine bessere Aussprache entwickeln.</p></div>
<h2>Tipps je nach Niveau</h2>
<p><b>Anfänger:</b> Fasse sehr kurze Texte in zwei, drei einfachen Sätzen zusammen. Einige Wörter aus dem Text zu übernehmen, ist in dieser Phase in Ordnung.</p>
<p><b>Mittelstufe:</b> Formuliere die meisten Gedanken um, nutze Verbindungswörter und halte eine Wortgrenze ein.</p>
<p><b>Fortgeschrittene:</b> Fasse argumentative Texte genau zusammen, mit neutralen redeeinleitenden Verben und ohne eigene Meinung.</p>
<h2>Typische Fehler beim Sprachenlernen</h2>
<ul>
<li>Im Kopf Wort für Wort übersetzen, statt an die Bedeutung zu denken.</li>
<li>Lange Formulierungen abschreiben, weil sie richtig klingen – das verdeckt, was du wirklich verstanden hast.</li>
<li>Meinungen mit „I think“ einfügen, die in eine Zusammenfassung nicht gehören.</li>
<li>Verbindungswörter vergessen, sodass die Zusammenfassung wie eine Liste klingt.</li>
<li>Zu viel schreiben: Wähle die Hauptpunkte, hör dann auf und prüfe deine Grammatik.</li>
</ul>
<h2>Eine App als Kontrolle</h2>
<p>Die Oberfläche der App Text Summary ist auf Englisch. Wenn du deine eigene englische Zusammenfassung geschrieben hast, kannst du den englischen Originaltext in die App einfügen und deine Fassung mit Summary, Highlight und Keywords vergleichen. Hast du denselben Hauptpunkt gefunden? Enthalten die Keywords Wörter, die du lernen solltest? Über die Vorlesefunktion hörst du die Zusammenfassung außerdem, was Hörverstehen und Aussprache trainiert. Schreib zuerst deine eigene Zusammenfassung – dort passiert das Lernen.</p>""",
     faq=[
        ("Soll ich in meiner Muttersprache oder in der Fremdsprache zusammenfassen?", "Zum Üben schreibst du in der Sprache, die du lernst. Einen englischen Text auf Deutsch zusammenzufassen, kann das Verständnis prüfen, ist aber eine andere Fähigkeit."),
        ("Darf ich Wörter aus dem Original übernehmen?", "Auf Anfängerniveau ist etwas Abschreiben in Ordnung. Mit wachsendem Können solltest du umformulieren und nur Fachbegriffe ohne einfaches Synonym behalten."),
        ("Wie oft sollte ich das Zusammenfassen üben?", "Ein paar kurze Zusammenfassungen pro Woche bringen dich schneller voran als eine lange Sitzung."),
     ],
     related=["summary-vs-paraphrase", "how-to-write-a-summary", "how-to-find-keywords"]),
]

# ---------------------------------------------------------------- k3: Ratgeber
PAGES += [
dict(key="how-to-write-a-summary", kind="k3", lang="de", path="/de/ratgeber/zusammenfassung-schreiben/", emoji="\U0001F9ED",
     title="Zusammenfassung schreiben: 7 Schritte mit Beispiel",
     desc="Zusammenfassung schreiben in sieben Schritten: Kernaussage finden, wichtige Punkte erkennen, in eigenen Worten schreiben und prüfen. Mit Beispiel und Fehlern.",
     h1="Eine Zusammenfassung schreiben",
     intro="Eine Zusammenfassung gibt die Kernaussage und die wichtigsten Punkte eines Textes kurz, genau und in eigenen Worten wieder. Die folgende Methode funktioniert für fast alles, vom Zeitungsartikel bis zum Lehrbuchkapitel.",
     body="""<h2>Was eine gute Zusammenfassung ausmacht</h2>
<p>Eine gute Zusammenfassung ist <b>genau</b> (sie verändert den Sinn nicht), <b>vollständig</b> (sie deckt Kernaussage und wichtigste Stützpunkte ab), <b>knapp</b> (keine Beispiele, Wiederholungen oder Nebensächlichkeiten), <b>sachlich</b> (keine eigene Meinung) und in <b>eigenen Worten</b> geschrieben. Sie muss auch für jemanden verständlich sein, der das Original nicht kennt.</p>
<h2>Sieben Schritte</h2>
<ol class="checks">
<li><b>Zweck und Umfang klären.</b> Für wen ist die Zusammenfassung, und wie lang darf sie sein?</li>
<li><b>Den ganzen Text einmal lesen,</b> um ihn als Ganzes zu verstehen. Noch keine Notizen.</li>
<li><b>Die Kernaussage finden.</b> Frag dich: Was will mir der Autor vor allem vermitteln? Schreib es in einem Satz auf.</li>
<li><b>Die wichtigsten Punkte bestimmen.</b> Lies erneut und markiere die Gedanken, die die Kernaussage stützen – meist einer pro Abschnitt oder Absatzgruppe.</li>
<li><b>Ohne Hinschauen schreiben.</b> Schließ den Text und schreib Kernaussage und wichtigste Punkte in eigenen Worten auf. So vermeidest du Abschreiben.</li>
<li><b>Länge und Lesefluss überarbeiten.</b> Streiche Unwesentliches, fasse Verwandtes zusammen und ergänze Verbindungswörter.</li>
<li><b>Mit der Quelle abgleichen.</b> Stimmt jede Aussage? Hast du etwas hinzugefügt, das nicht dasteht? Sind wörtliche Formulierungen als Zitat gekennzeichnet und belegt?</li>
</ol>
<h2>So beginnt eine Zusammenfassung</h2>
<p>In schulischen oder formalen Zusammenfassungen nennt der Einleitungssatz meist Autor, Titel, Textsorte und Kernaussage:</p>
<ul>
<li>„In dem Artikel <i>Titel</i> vertritt Autor X die These, dass ...“</li>
<li>„Der Essay <i>Titel</i> (Jahr) von Autorin Y erklärt, wie ...“</li>
<li>„Der Bericht der Organisation Z kommt zu dem Ergebnis, dass ...“</li>
</ul>
<p>Bei Notizen oder informellen Zusammenfassungen beginnst du einfach mit der Kernaussage. Geschrieben wird im Präsens; Aussagen des Autors gibst du sachlich und oft im Konjunktiv der indirekten Rede wieder.</p>
<h2>Was wegfällt</h2>
<div class="table-scroll"><table>
<tr><th>Meist streichen</th><th>Warum</th></tr>
<tr><td>Beispiele, Geschichten, Anekdoten</td><td>Sie veranschaulichen einen Punkt; behalte den Punkt</td></tr>
<tr><td>Wiederholungen</td><td>Der Autor sagt dasselbe oft auf mehrere Arten</td></tr>
<tr><td>Detaillierte Statistiken</td><td>Behalte nur die Zahl, die das Ergebnis trägt</td></tr>
<tr><td>Lange Zitate</td><td>Umformulieren; zitieren nur, was sich nicht umformulieren lässt</td></tr>
<tr><td>Deine Meinung</td><td>Gehört in eine Stellungnahme oder Rezension, nicht in eine Zusammenfassung</td></tr>
</table></div>
<div class="example"><b>Beispiel</b><p><i>Original (erfundene Passage):</i> „Bibliotheken sind längst nicht mehr nur Orte zum Bücherausleihen. Viele verleihen heute Werkzeug, bieten kostenloses Internet und Kurse zu allem Möglichen, von Bewerbungen bis zum Programmieren. Für Menschen ohne Computer zu Hause ist die Bibliothek womöglich der einzige Ort, an dem sie Online-Formulare ausfüllen oder Arbeit suchen können. Da immer mehr Dienstleistungen ins Internet wandern, werden diese Aufgaben wichtiger, nicht unwichtiger.“</p><p><i>Zusammenfassung:</i> Bibliotheken bieten über das Ausleihen von Büchern hinaus Internetzugang, Kurse und weitere Dienste, die für Menschen ohne eigenen Computer immer wichtiger werden, weil sich immer mehr Angebote ins Netz verlagern.</p></div>
<h2>Typische Fehler</h2>
<ul>
<li>Dem Text Absatz für Absatz folgen und so eine verkürzte Kopie erzeugen.</li>
<li>In Originalsätzen nur ein paar Wörter austauschen (zu nah an der Quelle).</li>
<li>Die Kernaussage verpassen, weil der Text mit einer Geschichte beginnt.</li>
<li>Deutung, Bewertung oder Wissen von außen hinzufügen.</li>
<li>Die Wortgrenze ignorieren.</li>
</ul>
<h2>Tools, die helfen</h2>
<p>Ein Wortzähler hilft dir, die Vorgabe einzuhalten, und unser kostenloser <a href="/de/text-zusammenfassen/">Online-Zusammenfasser</a> zeigt, welche Sätze die meisten Informationen tragen – eine nützliche Landkarte für Schritt 4. Für einen neuen KI-Entwurf auf iPhone oder iPad liefert Text Summary eine Summary, ein Highlight und Keywords; vergleiche das mit deiner eigenen Fassung und prüfe es an der Quelle. Ist die Zusammenfassung für Schule oder Uni, halte dich an die dortigen Regeln zu KI-Tools.</p>""",
     faq=[
        ("Wie finde ich die Kernaussage eines Textes?", "Schau dir Titel, Einleitung und Schluss an und frag dich, was jeder Absatz stützt. Versuch, es in einem Satz zu formulieren."),
        ("Darf eine Zusammenfassung Zitate enthalten?", "Ein kurzes Zitat ist in Ordnung, wenn es unverzichtbar und belegt ist; der größte Teil sollte aber in eigenen Worten stehen."),
        ("Braucht eine Zusammenfassung einen Schluss?", "Sie sollte das Fazit des Autors enthalten. Einen eigenen Schlussabsatz mit deiner Meinung braucht sie nicht."),
        ("Welche Zeitform verwende ich?", "Das Präsens ist Standard, wenn du wiedergibst, was ein Text sagt: Die Autorin argumentiert, die Studie zeigt."),
     ],
     related=["how-long-should-a-summary-be", "summary-vs-paraphrase", "summarize-without-plagiarism"]),

dict(key="summary-vs-paraphrase", kind="k3", lang="de", path="/de/ratgeber/unterschied-zusammenfassung-paraphrase/", emoji="\U0001F501",
     title="Unterschied Zusammenfassung, Paraphrase und Zitat",
     desc="Unterschied zwischen Zusammenfassung und Paraphrase: was beides ist, wie lang es sein sollte, wann du was nutzt und wie du belegst – mit Beispielen und Tabelle.",
     h1="Zusammenfassung vs. Paraphrase (und Zitat)",
     intro="Zusammenfassen, Paraphrasieren und Zitieren sind die drei Wege, fremde Gedanken in einem eigenen Text zu verwenden. Sie unterscheiden sich in Länge, Wortwahl und Zweck – und alle drei brauchen eine Quellenangabe.",
     body="""<h2>Die kurze Antwort</h2>
<p>Eine <b>Zusammenfassung</b> verdichtet die Hauptgedanken eines ganzen Textes oder eines großen Teils davon zu einer viel kürzeren Fassung in eigenen Worten. Eine <b>Paraphrase</b> gibt eine bestimmte Passage in eigenen Worten und etwa gleich detailliert wieder und ist daher oft ungefähr so lang wie das Original. Ein <b>Zitat</b> übernimmt den genauen Wortlaut in Anführungszeichen. Im Deutschen spricht man bei der Paraphrase auch vom indirekten, beim Zitat vom direkten Zitat.</p>
<h2>Der direkte Vergleich</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Zusammenfassung</th><th>Paraphrase</th><th>Zitat</th></tr>
<tr><td>Umfasst</td><td>Hauptgedanken eines ganzen Textes oder Abschnitts</td><td>Eine Passage oder einen Gedanken</td><td>Den genauen Wortlaut</td></tr>
<tr><td>Länge</td><td>Viel kürzer als das Original</td><td>Etwa gleich lang</td><td>Identisch</td></tr>
<tr><td>Wortwahl</td><td>Eigene</td><td>Eigene</td><td>Die des Autors, in Anführungszeichen</td></tr>
<tr><td>Detailgrad</td><td>Nur Hauptpunkte</td><td>Alle Gedanken der Passage</td><td>Alles</td></tr>
<tr><td>Quellenangabe nötig?</td><td>Ja</td><td>Ja</td><td>Ja, oft mit Seitenzahl</td></tr>
</table></div>
<h2>Dieselbe Passage auf drei Arten</h2>
<div class="example"><b>Beispiel</b><p><i>Original (erfunden):</i> „Das Arbeiten von zu Hause hat vielen Beschäftigten mehr Kontrolle über ihre Zeiteinteilung gegeben, aber auch die Grenze zwischen Arbeit und Privatleben verwischt. Ohne den Arbeitsweg, der das Ende des Tages markiert, lesen manche bis spät abends Nachrichten, was das Abschalten erschwert.“</p><p><i>Zusammenfassung:</i> Homeoffice bringt mehr Flexibilität, kann aber das Abschalten erschweren.</p></div>
<p><b>Paraphrase:</b> Wer im Homeoffice arbeitet, kann oft selbst bestimmen, wann er arbeitet, doch dabei vermischen sich Beruf und Privates leichter. Weil kein Heimweg den Arbeitstag beendet, schauen manche Beschäftigte noch abends in ihre beruflichen Nachrichten und erholen sich schlechter.</p>
<p><b>Zitat:</b> Der Autor stellt fest, das Arbeiten von zu Hause habe „auch die Grenze zwischen Arbeit und Privatleben verwischt“.</p>
<h2>Wann du was verwendest</h2>
<ul>
<li><b>Zusammenfassen</b>, wenn du den Kern einer Quelle brauchst – als Hintergrund, für einen Literaturüberblick oder um Autoren zu vergleichen.</li>
<li><b>Paraphrasieren</b>, wenn ein bestimmter Gedanke oder eine Erklärung wichtig ist und du ihn ausführlich mit eigener Stimme erklären willst.</li>
<li><b>Zitieren</b>, wenn der genaue Wortlaut zählt: eine Definition, eine prägnante Formulierung oder Sprache, die du analysierst.</li>
</ul>
<p>Die meisten wissenschaftlichen Texte stützen sich vor allem auf Zusammenfassung und Paraphrase; wörtliche Zitate werden sparsam eingesetzt.</p>
<h2>Patchwriting: die häufige Falle</h2>
<p>Ein paar Wörter durch Synonyme zu ersetzen und den Satzbau beizubehalten, ist keine Paraphrase. Das nennt man manchmal <b>Patchwriting</b>, und viele Hochschulen werten es auch mit Quellenangabe als Plagiat. Eine echte Paraphrase ändert Wörter und Satzbau. Am zuverlässigsten vermeidest du Patchwriting, indem du die Quelle schließt, aus dem Verständnis heraus schreibst und deine Fassung dann mit dem Original vergleichst. Mehr dazu unter <a href="/de/ratgeber/ohne-plagiat-zusammenfassen/">ohne Plagiat zusammenfassen</a>.</p>
<h2>Brauchen beide eine Quellenangabe?</h2>
<p>Ja. Zusammenfassen oder Paraphrasieren ändert die Wörter, nicht die Urheberschaft der Gedanken. Belege den ursprünglichen Autor im Zitierstil, den dein Kurs oder deine Publikation verlangt. Manche Stile, etwa APA, empfehlen Seitenzahlen auch bei Paraphrasen, wo es hilft, und verlangen sie bei wörtlichen Zitaten; in der deutschen Zitierweise wird ein indirektes Zitat oft mit „vgl.“ gekennzeichnet.</p>
<h2>Wo Tools ins Spiel kommen</h2>
<p>Text Summary auf iPhone und iPad ist ein Zusammenfasser, kein Paraphrasier-Tool: Die App verdichtet deinen Text zu einer kurzen Summary, einem Highlight und Keywords. Wenn du KI-Ergebnisse in deiner Arbeit nutzt, prüfe sie an der Quelle, zitiere das Original und halte dich an die Regeln deiner Hochschule zu KI.</p>""",
     faq=[
        ("Ist eine Paraphrase kürzer als das Original?", "Nicht unbedingt. Eine Paraphrase behält alle Gedanken der Passage und ist daher oft etwa gleich lang. Kürzer ist die Zusammenfassung."),
        ("Muss ich eine Zusammenfassung belegen?", "Ja. Immer wenn du fremde Gedanken verwendest – zusammengefasst, paraphrasiert oder zitiert –, brauchst du eine Quellenangabe."),
        ("Reicht es, ein paar Wörter auszutauschen?", "Nein. Synonyme bei gleichem Satzbau einzusetzen ist Patchwriting und kann als Plagiat gelten."),
     ],
     related=["summarize-without-plagiarism", "how-to-write-a-summary", "essay"]),

dict(key="how-long-should-a-summary-be", kind="k3", lang="de", path="/de/ratgeber/laenge-zusammenfassung/", emoji="\U0001F4CF",
     title="Wie lang sollte eine Zusammenfassung sein? Faustregeln",
     desc="Wie lang sollte eine Zusammenfassung sein? Faustregeln je Textsorte, vom Ein-Satz-Fazit bis zu Management Summary und Abstract – und wie du kürzt oder ergänzt.",
     h1="Wie lang sollte eine Zusammenfassung sein?",
     intro="Die eine richtige Länge gibt es nicht, aber verlässliche Faustregeln. Die passende Länge hängt vom Originaltext, deinem Zweck und vor allem von einer etwaigen Vorgabe ab.",
     body="""<h2>Regel eins: Eine Vorgabe geht immer vor</h2>
<p>Wenn Lehrkraft, Redaktion, Zeitschrift oder Plattform eine Länge vorgeben, halte dich daran. Alles Folgende ist Orientierung für den Fall, dass es keine Vorgabe gibt.</p>
<h2>Die allgemeine Faustregel</h2>
<p>Eine gängige Richtlinie: Eine Zusammenfassung umfasst etwa <b>10–25 % des Originals</b>. Kürzere Texte liegen eher am oberen Ende – einen Absatz mit 200 Wörtern kannst du nicht in 20 Wörtern zusammenfassen, ohne Sinn zu verlieren –, während lange Texte wie Bücher oder Berichte auf einen viel kleineren Anteil schrumpfen können.</p>
<h2>Typische Längen nach Textsorte</h2>
<div class="table-scroll"><table>
<tr><th>Art der Zusammenfassung</th><th>Typische Länge</th></tr>
<tr><td>Ein-Satz-Zusammenfassung oder TL;DR</td><td>15–40 Wörter</td></tr>
<tr><td>Nachrichtenzusammenfassung</td><td>1–3 Sätze</td></tr>
<tr><td>Zusammenfassung eines Artikels oder Essays</td><td>Ein Absatz, grob 100–250 Wörter</td></tr>
<tr><td>Notiz zu einer Studie</td><td>100–200 Wörter</td></tr>
<tr><td>Wissenschaftliches Abstract</td><td>Oft 150–250 Wörter; Vorgaben von Zeitschrift oder Hochschule beachten</td></tr>
<tr><td>Zusammenfassung eines Buchkapitels</td><td>150–300 Wörter</td></tr>
<tr><td>Management Summary</td><td>Meist eine Seite oder weniger, oft etwa 5–10 % des Berichts</td></tr>
<tr><td>Besprechungszusammenfassung</td><td>Eine halbe Seite Stichpunkte</td></tr>
</table></div>
<p>Mit unserem <a href="/de/woerter-zaehlen/">Wortzähler</a> vergleichst du deine Zusammenfassung mit dem Original.</p>
<h2>Der Zweck bestimmt die Länge</h2>
<ul>
<li><b>Entscheiden, ob man etwas liest:</b> ein oder zwei Sätze.</li>
<li><b>Lernnotizen:</b> so viel Detail, dass du Prüfungsfragen ohne das Original beantworten kannst.</li>
<li><b>Jemanden briefen:</b> so kurz wie möglich, aber so, dass die Person handeln kann.</li>
<li><b>Literaturüberblick:</b> unterschiedlich; zentrale Studien bekommen mehr Raum als Randstudien.</li>
</ul>
<h2>Wenn deine Zusammenfassung zu lang ist</h2>
<ol class="checks">
<li>Beispiele und Anekdoten streichen.</li>
<li>Punkte zusammenlegen, die Ähnliches sagen.</li>
<li>Hintergrund kürzen, den die Leser schon kennen.</li>
<li>Wendungen durch einzelne Wörter ersetzen („aufgrund der Tatsache, dass“ wird zu „weil“).</li>
<li>Füllwörter und Absicherungen entfernen („es ist interessant festzustellen, dass“).</li>
</ol>
<h2>Wenn sie zu kurz ist</h2>
<p>Prüfe, ob jeder wichtige Stützpunkt, das Fazit des Autors und jede wichtige Einschränkung enthalten sind. Eine Zusammenfassung, die nur das Thema nennt („Dieser Artikel handelt von Klimapolitik“), ist eine Beschreibung, keine Zusammenfassung.</p>
<div class="example"><b>Beispiel</b><p><i>Original (erfunden, rund 65 Wörter):</i> „In manchen Büros werden Meetings im Gehen beliebt. Statt im Konferenzraum zu sitzen, besprechen zwei oder drei Kollegen ein Thema bei einem Spaziergang draußen. Befürworter sagen, man sei entspannter, rede offener, und die Bewegung helfe beim Denken. Weniger gut funktioniert das Format für große Gruppen, für Besprechungen, die Bildschirme oder Unterlagen brauchen, oder für Kolleginnen und Kollegen mit eingeschränkter Mobilität.“</p><p><i>Zusammenfassung (rund 25 Wörter):</i> Meetings im Gehen können kleine Runden entspannter und offener machen, eignen sich aber kaum für große Gruppen, unterlagenlastige Themen oder Menschen mit eingeschränkter Mobilität.</p></div>
<h2>Länge in Sätzen</h2>
<p>Wenn du lieber in Sätzen als in Wörtern denkst, hilft dieses Muster: ein Satz für die Kernaussage, ein Satz pro wichtigem Stützpunkt und einer für das Fazit. Bei einem typischen Artikel mit drei Kernpunkten ergibt das eine Zusammenfassung aus fünf Sätzen – meist die richtige Größe für Notizen, E-Mails und kurze Aufgaben. Braucht ein Stützpunkt zwei Sätze, um verständlich zu sein, ist das in Ordnung; füll nur keinen Platz mit Beispielen.</p>
<h2>Mit einer App arbeiten</h2>
<p>Text Summary auf iPhone und iPad schreibt einen kurzen Summary-Absatz plus ein einzeiliges Highlight und liefert damit zwei Längen auf einmal: Das Highlight dient als Ein-Satz-Fassung, die Summary als Absatz. Brauchst du eine bestimmte Wortzahl, bearbeite das Ergebnis, prüfe es mit einem Zähler und gleiche den Inhalt mit dem Original ab.</p>""",
     faq=[
        ("Wie viele Wörter hat die Zusammenfassung eines Artikels mit 1.000 Wörtern?", "Meist etwa 100–250 Wörter, sofern es keine Vorgabe gibt."),
        ("Darf eine Zusammenfassung nur einen Satz lang sein?", "Ja. Eine Ein-Satz-Zusammenfassung mit Kernaussage und Hauptgrund ist nützlich für Notizen, E-Mails und TL;DRs."),
        ("Ist eine Zusammenfassung je länger als 25 % des Originals?", "Manchmal, bei sehr kurzen oder sehr dichten Texten. Nähert sie sich der Hälfte, paraphrasierst du vermutlich eher, als zusammenzufassen."),
     ],
     related=["how-to-write-a-summary", "tldr-meaning", "how-to-write-an-abstract"]),

dict(key="extractive-vs-abstractive", kind="k3", lang="de", path="/de/ratgeber/extraktiv-vs-abstraktiv/", emoji="\U0001F916",
     title="Extraktive vs. abstraktive Zusammenfassung erklärt",
     desc="Extraktive und abstraktive Textzusammenfassung einfach erklärt: wie beide KI-Methoden arbeiten, Beispiele, Stärken, Schwächen und welches Tool wann passt.",
     h1="Extraktive vs. abstraktive Zusammenfassung",
     intro="Automatische Zusammenfasser arbeiten grob auf zwei Arten: Entweder wählen sie vorhandene Sätze aus dem Text aus, oder sie schreiben neue. Wer den Unterschied kennt, wählt das passende Tool und erkennt dessen typische Fehler.",
     body="""<h2>Extraktive Zusammenfassung</h2>
<p>Ein <b>extraktiver</b> Zusammenfasser wählt die wichtigsten Sätze aus dem Original aus und setzt sie zusammen, meist in der ursprünglichen Reihenfolge. Er schreibt nichts Neues. Klassische Verfahren bewerten Sätze nach Merkmalen wie der Häufigkeit ihrer Wörter im gesamten Text, ihrer Position oder ihrer Ähnlichkeit zu anderen Sätzen und behalten die am höchsten bewerteten.</p>
<p>Unser kostenloser <a href="/de/text-zusammenfassen/">Online-Zusammenfasser</a> arbeitet extraktiv: Er bewertet Sätze nach den wichtigen Wörtern, die sie enthalten, und läuft komplett in deinem Browser.</p>
<h2>Abstraktive Zusammenfassung</h2>
<p>Ein <b>abstraktiver</b> Zusammenfasser erzeugt einen neuen Text, der die Hauptgedanken ausdrückt – ähnlich wie ein Mensch. Moderne abstraktive Zusammenfasser beruhen auf großen Sprachmodellen, die mit riesigen Textmengen trainiert wurden. Sie können Gedanken aus verschiedenen Teilen eines Dokuments verbinden, umformulieren und vereinfachen.</p>
<p>Die App Text Summary für iPhone und iPad arbeitet abstraktiv: Ihre KI schreibt eine neue Summary in eigenen Worten und ergänzt Highlight und Keywords.</p>
<h2>Vergleich</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Extraktiv</th><th>Abstraktiv</th></tr>
<tr><td>Ergebnis</td><td>Ausgewählte Originalsätze</td><td>Neu erzeugte Sätze</td></tr>
<tr><td>Wortlaut</td><td>Genau wie in der Quelle</td><td>Umformuliert</td></tr>
<tr><td>Lesbarkeit</td><td>Kann holprig wirken oder Kontext vermissen lassen</td><td>Meist flüssig und zusammenhängend</td></tr>
<tr><td>Typischer Fehler</td><td>Übersieht Gedanken, die über mehrere Sätze verteilt sind; Bezüge wie „dies“ hängen in der Luft</td><td>Kann Dinge behaupten, die nicht in der Quelle stehen, oder Nuancen verwischen</td></tr>
<tr><td>Nachvollziehbarkeit</td><td>Einfach: Jeder Satz steht in der Quelle</td><td>Schwieriger: muss an der Quelle geprüft werden</td></tr>
<tr><td>Rechenaufwand</td><td>Gering; läuft auch im Browser</td><td>Höher; nutzt meist große KI-Modelle</td></tr>
</table></div>
<div class="example"><b>Beispiel</b><p><i>Original (erfunden):</i> „Das Museum schließt im Januar für eine Renovierung. Zu den Arbeiten gehören ein neues Dach und eine bessere Klimatisierung der Ausstellungsräume. Während der Schließung geht ein Teil der Sammlung an Partnermuseen. Das Museum rechnet damit, im folgenden Frühjahr wieder zu öffnen.“</p><p><i>Extraktiv:</i> „Das Museum schließt im Januar für eine Renovierung. Das Museum rechnet damit, im folgenden Frühjahr wieder zu öffnen.“<br><i>Abstraktiv:</i> Das Museum schließt von Januar bis zum folgenden Frühjahr für ein neues Dach und eine bessere Klimatechnik und verleiht in der Zwischenzeit einen Teil seiner Sammlung an Partnermuseen.</p></div>
<h2>Was solltest du verwenden?</h2>
<ul>
<li><b>Extraktiv</b>, wenn du genauen, zitier- und nachprüfbaren Wortlaut brauchst, der Text gut gegliedert ist oder Datenschutz zählt und die Verarbeitung auf deinem eigenen Gerät stattfinden soll.</li>
<li><b>Abstraktiv</b>, wenn du einen gut lesbaren Absatz, eine einzige Kernaussage oder die Zusammenfassung locker gegliederter Texte wie Notizen oder Transkripte willst.</li>
</ul>
<h2>Das Halluzinationsproblem</h2>
<p>Abstraktive Systeme können Aussagen erzeugen, die flüssig klingen, aber nicht von der Quelle gedeckt sind – oft <b>Halluzinationen</b> genannt. Das können Kleinigkeiten sein (eine falsche Zahl, vermischte Namen) oder Größeres (ein Fazit, das der Autor nie gezogen hat). Extraktive Zusammenfassungen erfinden nichts, können aber durch fehlenden Kontext in die Irre führen. So oder so: Prüfe wichtige Details am Original. Siehe <a href="/de/ratgeber/ki-zusammenfassungen-pruefen/">KI-Zusammenfassungen prüfen</a>.</p>
<h2>Hybride Ansätze</h2>
<p>Viele praktische Systeme kombinieren beides: Sie suchen zuerst die relevantesten Passagen und erzeugen daraus eine Zusammenfassung. Als Leser kannst du das von Hand genauso machen – mit Kernsätzen den Kern eines Textes finden und darauf aufbauend eine Zusammenfassung schreiben oder erzeugen lassen.</p><p>Egal welche Methode du nutzt, maßgeblich bleibt der Originaltext: Zusammenfassungen helfen dir zu entscheiden, was du genau liest – sie ersetzen das Lesen nicht.</p>
""",
     faq=[
        ("Fassen Chatbots wie ChatGPT extraktiv oder abstraktiv zusammen?", "Zusammenfassungen großer Sprachmodelle sind abstraktiv: Sie erzeugen neuen Text, statt Sätze zu kopieren."),
        ("Welche Art ist genauer?", "Extraktive Zusammenfassungen erfinden keinen Wortlaut, können aber Kontext weglassen; abstraktive lesen sich besser, können aber Fehler einbauen. Für wichtige Zwecke müssen beide geprüft werden."),
        ("Kann eine extraktive Zusammenfassung ein Plagiat sein?", "Ihre Sätze sind wörtlich kopiert – wenn du sie in deiner eigenen Arbeit verwendest, musst du sie als Zitat kennzeichnen und belegen."),
     ],
     related=["check-ai-summaries", "tldr-meaning", "how-to-write-a-summary"]),

dict(key="how-to-find-keywords", kind="k3", lang="de", path="/de/ratgeber/schluesselwoerter-finden/", emoji="\U0001F511",
     title="Schlüsselwörter in einem Text finden: 6 Methoden",
     desc="So findest du die Schlüsselwörter eines Textes: sechs Methoden für Artikel, Studien und Notizen – für Zusammenfassungen, Lernkarten, Tags und Recherche.",
     h1="Die Schlüsselwörter eines Textes finden",
     intro="Schlüsselwörter sind die wenigen Begriffe, die die zentralen Konzepte eines Textes tragen. Wer sie findet, kann besser zusammenfassen, lernen, Dokumente verschlagworten und nach verwandten Quellen suchen.",
     body="""<h2>Was ist ein Schlüsselwort?</h2>
<p>Ein Schlüsselwort ist ein Wort oder eine kurze Wortgruppe, die ein zentrales Konzept, eine Größe oder ein Thema des Textes benennt – „Fotosynthese“, „Inflationsziel“, „Homeoffice“. Gute Schlüsselwörter sind konkret: „Lernen“ ist zu allgemein, „verteiltes Wiederholen“ sagt dir, worum es im Text tatsächlich geht. Meist sind es Substantive oder Nominalgruppen – im Deutschen oft auch zusammengesetzte Wörter.</p>
<h2>Sechs Methoden</h2>
<ol class="checks">
<li><b>Die offensichtlichen Stellen prüfen.</b> Titel, Überschriften, erster und letzter Absatz, fett oder kursiv gesetzte Begriffe, Bildunterschriften. Autoren zeigen Wichtigkeit über die Struktur.</li>
<li><b>Auf Wiederholungen achten.</b> Begriffe, zu denen der Autor immer wieder zurückkehrt, sind meist zentral. Ignoriere allgemeine Wörter wie „der“, „Menschen“ oder „wichtig“.</li>
<li><b>Definierte Begriffe suchen.</b> Wendungen wie „wird definiert als“, „bezeichnet“ oder „man spricht von“ markieren Konzepte, die der Autor für wesentlich hält.</li>
<li><b>Den Zusammenfassungstest machen.</b> Schreib eine Ein-Satz-Zusammenfassung; die Substantive, die du nicht streichen kannst, ohne Sinn zu verlieren, sind deine Schlüsselwörter.</li>
<li><b>Nach Eigennamen suchen.</b> Personen, Organisationen, Orte, Theorien, Methoden und Produkte, um die sich der Text dreht.</li>
<li><b>Vorhandene Schlagwörter nutzen.</b> Wissenschaftliche Artikel nennen oft unter dem Abstract Schlüsselwörter der Autoren. Nimm sie als Ausgangspunkt, prüfe aber, ob sie zu deinem Bedarf passen.</li>
</ol>
<h2>Wie viele Schlüsselwörter?</h2>
<p>Für die meisten Texte reichen <b>drei bis acht</b>. Fachzeitschriften verlangen von Autoren meist etwa vier bis sechs. Bei mehr als zehn listest du vermutlich Themen auf, die nur nebenbei vorkommen.</p>
<div class="example"><b>Beispiel</b><p><i>Original (erfunden):</i> „Städtische Wärmeinseln entstehen, wenn Städte Pflanzen durch Asphalt und Beton ersetzen, die tagsüber Wärme speichern und nachts wieder abgeben. Dadurch bleiben Innenstädte spürbar wärmer als das ländliche Umland. Straßenbäume pflanzen, Dächer begrünen und hellere Beläge verwenden gehören zu den häufigsten Mitteln, um den Effekt zu verringern.“</p><p><i>Zusammenfassung:</i> Städte bleiben wärmer als das Umland, weil versiegelte Flächen Wärme speichern; Bäume, Gründächer und hellere Beläge können das abschwächen.<br><i>Schlüsselwörter:</i> städtische Wärmeinsel, Asphalt und Beton, Straßenbäume, Gründächer, helle Beläge.</p></div>
<h2>Wofür Schlüsselwörter nützlich sind</h2>
<div class="table-scroll"><table>
<tr><th>Zweck</th><th>Wie Schlüsselwörter helfen</th></tr>
<tr><td>Zusammenfassen</td><td>Fehlt einer Zusammenfassung ein Schlüsselbegriff, fehlt ihr vermutlich ein Gedanke</td></tr>
<tr><td>Lernen</td><td>Jedes Schlüsselwort wird zur Karteikarte oder Selbsttestfrage</td></tr>
<tr><td>Recherche</td><td>Schlüsselwörter und Synonyme kombiniert in Datenbanken suchen</td></tr>
<tr><td>Ordnung</td><td>Notizen, Dokumente und Quellen zum Wiederfinden verschlagworten</td></tr>
<tr><td>Schreiben fürs Web</td><td>Zeigt, nach welchen Begriffen Leser suchen könnten</td></tr>
</table></div>
<h2>Schlüsselwörter für die Suche</h2>
<p>Wenn du mit Schlüsselwörtern Quellen suchst, notiere zu jedem Konzept Synonyme und verwandte Begriffe („Homeoffice“, „Telearbeit“, „mobiles Arbeiten“) und verknüpfe Konzepte mit AND, Alternativen mit OR. Viele Bibliotheksdatenbanken erlauben außerdem die Phrasensuche in Anführungszeichen. Bei deutschen Komposita lohnt sich oft auch die Trunkierung, etwa mit einem Sternchen.</p>
<h2>Typische Fehler</h2>
<ul>
<li>Wörter wählen, die häufig, aber allgemein sind.</li>
<li>Nur Einzelwörter nehmen, obwohl das Konzept eine Wortgruppe ist.</li>
<li>Schlagwörter der Autoren übernehmen, ohne den Text selbst zu prüfen.</li>
</ul>
<h2>Tools, die helfen</h2>
<p>Unser kostenloser <a href="/de/text-zusammenfassen/">Online-Zusammenfasser</a> zeigt neben den Kernsätzen die häufigsten bedeutungstragenden Wörter. Die App Text Summary für iPhone und iPad liefert zu jeder Summary und jedem Highlight eine kurze Liste von Keywords, praktisch für Karteikarten und Tags. In beiden Fällen gilt: Prüfe die Liste – Tools bevorzugen häufige Begriffe, und das wichtigste Konzept ist nicht immer das am häufigsten wiederholte.</p>""",
     faq=[
        ("Was ist der Unterschied zwischen Schlüsselwort und Thema?", "Das Thema ist der allgemeine Gegenstand; Schlüsselwörter sind die konkreten Begriffe und Konzepte, mit denen der Text ihn behandelt."),
        ("Wie viele Schlüsselwörter braucht ein wissenschaftlicher Artikel?", "Zeitschriften verlangen meist etwa vier bis sechs. Die genaue Zahl steht in den Autorenrichtlinien."),
        ("Können Schlüsselwörter Wortgruppen sein?", "Ja. Kurze Wortgruppen wie „Anpassung an den Klimawandel“ sind oft genauer als Einzelwörter."),
     ],
     related=["how-to-write-an-abstract", "lecture-notes", "note-taking-methods"]),
]

PAGES += [
dict(key="how-to-write-an-abstract", kind="k3", lang="de", path="/de/ratgeber/abstract-schreiben/", emoji="\U0001F9FE",
     title="Abstract schreiben: Aufbau, Länge und Beispiel",
     desc="Abstract schreiben für Paper, Abschlussarbeit oder Konferenz: Aufbau, übliche Länge (150–250 Wörter), informativ vs. deskriptiv, Beispiel und Fehler.",
     h1="Ein Abstract schreiben",
     intro="Ein Abstract ist eine kurze, eigenständige Zusammenfassung deiner eigenen Forschung oder Arbeit. Oft ist es der einzige Teil, den Leute lesen – es muss also klar sagen, was du gemacht hast, was herauskam und warum es wichtig ist.",
     body="""<h2>Was ein Abstract ist (und was nicht)</h2>
<p>Ein Abstract fasst deine gesamte Arbeit zusammen: Ziel, Methode, Ergebnisse und Fazit. Es ist keine Einleitung, kein Teaser und keine Themenliste. Leser, Gutachter und Literaturdatenbanken entscheiden anhand des Abstracts, ob deine Arbeit relevant ist – es muss also ohne Verweise auf den Volltext für sich allein stehen.</p>
<h2>Zwei Haupttypen</h2>
<div class="table-scroll"><table>
<tr><th>Typ</th><th>Was er leistet</th><th>Üblich in</th></tr>
<tr><td>Informativ</td><td>Nennt Ziel, Methoden, Hauptergebnisse und Schlussfolgerungen</td><td>Natur- und Sozialwissenschaften, den meisten Forschungsartikeln</td></tr>
<tr><td>Deskriptiv</td><td>Beschreibt, was die Arbeit behandelt, ohne Ergebnisse</td><td>Manchen geisteswissenschaftlichen Arbeiten, kurzen Berichten</td></tr>
</table></div>
<p>Viele Zeitschriften nutzen außerdem <b>strukturierte Abstracts</b> mit festen Überschriften wie Hintergrund, Methoden, Ergebnisse und Schlussfolgerungen.</p>
<h2>Ein Aufbau in vier Teilen</h2>
<ol class="checks">
<li><b>Ziel (1–2 Sätze):</b> das Problem und deine Forschungsfrage oder Zielsetzung.</li>
<li><b>Methode (1–2 Sätze):</b> was du gemacht hast – Design, Daten, Teilnehmende, Material.</li>
<li><b>Ergebnisse (2–3 Sätze):</b> die Hauptbefunde, wo sinnvoll mit zentralen Zahlen.</li>
<li><b>Fazit (1–2 Sätze):</b> was die Ergebnisse bedeuten und warum sie wichtig sind, gegebenenfalls mit einer wichtigen Einschränkung.</li>
</ol>
<h2>Länge</h2>
<p>Abstracts umfassen meist <b>150–250 Wörter</b>, doch die Vorgaben schwanken stark zwischen Zeitschriften, Konferenzen und Hochschulen, und bei manchen Abschlussarbeiten ist mehr erlaubt. Prüfe immer die genaue Vorgabe und nutze vor der Abgabe einen <a href="/de/woerter-zaehlen/">Wortzähler</a>.</p>
<div class="example"><b>Beispiel</b><p><i>Abstract (erfundene Studie):</i> „Kurze Pausen beim Lernen werden oft empfohlen, doch zu ihrem Zeitpunkt gibt es wenig Evidenz. Wir ließen 120 Studierende zwei 60-minütige Leseaufgaben bearbeiten, einmal mit einer 5-minütigen Pause zur Halbzeit und einmal ohne, in zufälliger Reihenfolge. Das Textverständnis wurde nach jeder Sitzung mit einem Test aus 20 Fragen gemessen. Nach der Sitzung mit Pause waren die Ergebnisse besser (im Mittel 15,2 vs. 13,9 richtige Antworten). Da die Studie nur eine Aufgabenart in einem Setting untersuchte, sollte künftige Forschung prüfen, ob der Effekt auch für andere Fächer und Pausenlängen gilt. Eine kurze Pause zur Halbzeit könnte ein einfacher Weg sein, das Verständnis bei langen Lesesitzungen zu unterstützen.“</p></div>
<h2>Tipps für ein gutes Abstract</h2>
<ul>
<li><b>Schreib es zuletzt,</b> wenn die Arbeit fertig ist, damit es zu deinen tatsächlichen Ergebnissen passt.</li>
<li><b>Beginne mit dem Problem,</b> nicht mit allgemeinem Hintergrund.</li>
<li><b>Sei konkret:</b> „die Werte stiegen um 9 %“ schlägt „die Werte stiegen deutlich“.</li>
<li><b>Verwende Schlüsselwörter,</b> nach denen Leser suchen, besonders in den ersten Sätzen. Siehe <a href="/de/ratgeber/schluesselwoerter-finden/">Schlüsselwörter finden</a>.</li>
<li><b>Vermeide</b> Quellenverweise, unerklärte Abkürzungen, Abbildungen und Informationen, die nicht in der Arbeit stehen.</li>
<li>Prüfe die Konventionen deines Fachs zur Zeitform; oft stehen Methoden und Ergebnisse in der Vergangenheit und Schlussfolgerungen im Präsens.</li>
</ul>
<h2>Typische Fehler</h2>
<ul>
<li>Die Hälfte des Abstracts für Hintergrund verwenden.</li>
<li>Ergebnisse ankündigen („wir werden zeigen ...“), statt sie zu nennen.</li>
<li>Behauptungen, die stärker sind, als die Daten hergeben.</li>
<li>Die Wortgrenze überschreiten.</li>
</ul>
<h2>Kann KI helfen?</h2>
<p>Du kannst einen fast fertigen Entwurf deiner eigenen Arbeit in einen Zusammenfasser wie Text Summary einfügen, um zu sehen, was Leser mitnehmen könnten – ist das Highlight nicht dein Hauptergebnis, betont deine Arbeit es vielleicht nicht deutlich genug. Das Abstract solltest du aber selbst schreiben: Es muss präzise sein, und viele Zeitschriften und Hochschulen haben Regeln zu KI-generiertem Text, die eine Offenlegung verlangen oder ihn verbieten. Füge nie vertrauliche oder unveröffentlichte Daten in ein Tool ein, das deine Einrichtung nicht freigegeben hat.</p>""",
     faq=[
        ("Wie lang ist ein Abstract?", "Meist 150–250 Wörter, aber es gilt immer die Vorgabe deiner Zeitschrift, Konferenz oder Hochschule."),
        ("Ist ein Abstract dasselbe wie eine Zusammenfassung?", "Es ist eine besondere Art der Zusammenfassung: vom Autor selbst über die eigene Arbeit geschrieben, nach den Konventionen von Fach und Publikation."),
        ("Gehören Quellenangaben in ein Abstract?", "Meist nicht. Ein Abstract sollte ohne Verweise für sich allein stehen."),
        ("Wann schreibe ich das Abstract?", "Zuletzt, wenn die Arbeit und ihre Ergebnisse feststehen."),
     ],
     related=["research-paper", "how-long-should-a-summary-be", "researchers"]),

dict(key="tldr-meaning", kind="k3", lang="de", path="/de/ratgeber/tldr-bedeutung/", emoji="\U0001F4AC",
     title="TL;DR Bedeutung: Was es heißt und wie man es nutzt",
     desc="TL;DR Bedeutung erklärt: wofür es steht, woher es kommt, wie du es höflich in E-Mails und Posts verwendest und wie ein TL;DR aussieht, das wirklich hilft.",
     h1="Was bedeutet TL;DR?",
     intro="TL;DR steht für „too long; didn’t read“, also „zu lang; nicht gelesen“. Ursprünglich Internet-Slang, kennzeichnet es heute meist eine kurze Zusammenfassung eines längeren Textes – in Posts, E-Mails und Dokumenten.",
     body="""<h2>Die zwei Verwendungen</h2>
<p><b>Als Reaktion:</b> Jemand antwortet auf einen langen Beitrag mit „tl;dr“ und meint damit, dass er ihn nicht gelesen hat, weil er zu lang war. Das kann abwertend wirken.</p>
<p><b>Als Kennzeichnung:</b> Die Verfasserin setzt „TL;DR:“ vor eine Zusammenfassung ihres eigenen Textes in ein, zwei Sätzen, damit Leser den Punkt schnell erfassen. Das ist heute die häufigere und nützlichere Verwendung – so begegnet sie dir in E-Mails, Forenbeiträgen, Dokumentationen und Projekt-Updates.</p>
<h2>Schreibweisen und Varianten</h2>
<ul>
<li>TL;DR, TLDR, tl;dr und TL:DR sind alle gebräuchlich. TL;DR mit Semikolon ist schriftlich am häufigsten.</li>
<li>Manche schreiben „TL;DR-Version“ oder nutzen Alternativen wie „Kurz gesagt“, „Zusammenfassung“ oder „Das Wichtigste in Kürze“.</li>
<li>In formellen oder beruflichen Texten ist „Zusammenfassung“ oder „Fazit“ oft die sicherere Wahl als TL;DR.</li>
</ul>
<h2>Wohin damit?</h2>
<p>Entweder <b>oben</b> (am hilfreichsten: Leser können dort aufhören, wenn ihnen das reicht) oder <b>unten</b> (üblich bei langen Posts, als Abschluss). In beruflichen E-Mails ist eine Zusammenfassung oben meist am besten.</p>
<h2>So schreibst du ein gutes TL;DR</h2>
<ol class="checks">
<li>Nenne den Hauptpunkt oder das Ergebnis, nicht das Thema. „TL;DR: Wir verschieben den Launch auf Mai“ schlägt „TL;DR: ein Update zum Launch“.</li>
<li>Nenne die nötige Handlung, falls es eine gibt: „Bitte das Budget bis Freitag freigeben.“</li>
<li>Bleib bei ein oder zwei Sätzen, idealerweise unter etwa 40 Wörtern.</li>
<li>Bleib genau – es darf den Volltext weder übertreiben noch seinen Sinn verändern.</li>
<li>Schreib es nach dem Haupttext, damit es widerspiegelt, was du tatsächlich geschrieben hast.</li>
</ol>
<div class="example"><b>Beispiel</b><p><i>Original (erfundener Post, gekürzt):</i> „Ich habe diesen Sommer drei Arten getestet, meine Balkontomaten zu gießen: täglich von Hand, mit einem Tropfbewässerungsset und mit selbstbewässernden Töpfen. Das Tropfset verbrauchte am wenigsten Wasser, war aber zweimal verstopft. Gießen von Hand ging, war bei Hitzewellen aber mühsam. Die selbstbewässernden Töpfe brachten das gleichmäßigste Wachstum und mussten nur alle paar Tage nachgefüllt werden.“</p><p><i>TL;DR:</i> Selbstbewässernde Töpfe waren für meine Balkontomaten am besten – gleichmäßiges Wachstum bei wenig Aufwand –, während das Tropfset Wasser sparte, aber verstopfte.</p></div>
<h2>TL;DR im Vergleich zu anderen Formen</h2>
<div class="table-scroll"><table>
<tr><th>Form</th><th>Typischer Kontext</th><th>Länge</th></tr>
<tr><td>TL;DR</td><td>Posts, Chats, informelle E-Mails</td><td>1–2 Sätze</td></tr>
<tr><td>Management Summary</td><td>Geschäftsberichte</td><td>Bis zu einer Seite</td></tr>
<tr><td>Abstract</td><td>Wissenschaftliche Artikel</td><td>Oft 150–250 Wörter</td></tr>
<tr><td>Key Takeaways / Kernaussagen</td><td>Artikel, Präsentationen</td><td>3–5 Stichpunkte</td></tr>
</table></div>
<h2>Umgangsformen</h2>
<p>Deiner eigenen langen Nachricht ein TL;DR voranzustellen, ist rücksichtsvoll. Auf die Nachricht eines anderen mit „tl;dr“ zu antworten, kann unhöflich wirken; wenn du eine Zusammenfassung brauchst, bitte freundlich darum oder biete selbst eine an und frag nach, ob du alles richtig verstanden hast.</p>
<h2>Wo dir TL;DR begegnet</h2>
<p>Neben Forenbeiträgen und Chats findest du TL;DR in Projektdokumentationen, Pull Requests, Produkt-Updates und Newslettern. Manche nutzen es auch in langen Social-Media-Posts oder Blogartikeln, entweder als kurzer Kasten oben oder als Zeile am Ende. Wo auch immer es steht, die Regel ist dieselbe: Das TL;DR soll eiligen Lesern den Punkt und eine etwaige nötige Handlung vermitteln, ohne dass sie den Rest lesen müssen.</p>
<h2>Schnell zum TL;DR</h2>
<p>Wenn du einen langen Artikel hast und nur den Kern willst, funktioniert das Highlight in der App Text Summary auf iPhone und iPad ganz ähnlich wie ein TL;DR: eine Zeile mit dem wichtigsten Punkt, dazu eine längere Summary und Keywords. Prüfe es an der Quelle, bevor du es weitergibst.</p>""",
     faq=[
        ("Wofür steht TL;DR?", "Für „too long; didn’t read“, also „zu lang; nicht gelesen“. Es wird als Reaktion auf einen langen Text verwendet oder – nützlicher – als Kennzeichnung einer kurzen Zusammenfassung."),
        ("Ist TL;DR unhöflich?", "Jemandem mit „tl;dr“ zu antworten, kann es sein. Der eigenen langen Nachricht ein TL;DR hinzuzufügen, gilt dagegen meist als hilfreich."),
        ("Darf ich TL;DR in einer beruflichen E-Mail verwenden?", "In lockeren Arbeitsumgebungen ja. In formellen Zusammenhängen ist „Zusammenfassung“ oder „Fazit“ meist die bessere Wahl."),
     ],
     related=["email", "how-long-should-a-summary-be", "extractive-vs-abstractive"]),

dict(key="note-taking-methods", kind="k3", lang="de", path="/de/ratgeber/mitschreibmethoden/", emoji="\U0001F4DD",
     title="5 Mitschreibmethoden: Cornell, Gliederung, Mindmap & mehr",
     desc="Fünf Mitschreibmethoden im Vergleich – Cornell, Gliederung, Mindmap, Tabelle und Satzmethode – und wie aus deinen Notizen Zusammenfassungen zum Lernen werden.",
     h1="Mitschreibmethoden im Vergleich",
     intro="Wie du mitschreibst, bestimmt, wie leicht sich deine Notizen später zusammenfassen und wiederholen lassen. Hier sind fünf bekannte Methoden, wofür sie jeweils taugen und wie aus Notizen nützliche Zusammenfassungen werden.",
     body="""<h2>1. Die Cornell-Methode</h2>
<p>Die an der Cornell University entwickelte Methode teilt eine Seite in drei Bereiche: eine breite <b>Notizspalte</b> rechts, eine schmale <b>Stichwortspalte</b> links und einen <b>Zusammenfassungsbereich</b> unten. Während der Vorlesung oder Lektüre schreibst du rechts mit. Danach ergänzt du links Fragen oder Stichwörter und schreibst unten eine kurze Zusammenfassung. Zum Wiederholen deckst du die Notizen ab und beantwortest die Stichwörter aus dem Gedächtnis.</p>
<p><b>Am besten für:</b> die meisten Fächer, besonders wenn du Selbsttest und Zusammenfassung gleich eingebaut haben willst.</p>
<h2>2. Die Gliederungsmethode</h2>
<p>Hauptthemen links, Unterthemen und Details eingerückt darunter. Das ist schnell lesbar und ergibt eine klare Hierarchie.</p>
<p><b>Am besten für:</b> gut strukturierte Vorlesungen und Lehrbücher. <b>Weniger gut für:</b> schnelle Diskussionen, die zwischen Themen springen.</p>
<h2>3. Mapping (Mindmaps, Concept-Maps)</h2>
<p>Beginne mit dem zentralen Thema in der Mitte und verzweige zu verwandten Gedanken, die du miteinander verbindest. Concept-Maps beschriften die Verbindungen („verursacht“, „ist Teil von“).</p>
<p><b>Am besten für:</b> Themen, bei denen Zusammenhänge zählen, Brainstorming und visuelle Lerntypen.</p>
<h2>4. Die Tabellenmethode</h2>
<p>Eine Tabelle mit Spalten für Kategorien, die du vorher kennst – etwa Theorien, wichtige Vertreter, Stärken und Schwächen.</p>
<p><b>Am besten für:</b> den Vergleich mehrerer Dinge nach denselben Merkmalen.</p>
<h2>5. Die Satzmethode</h2>
<p>Jeder neue Gedanke bekommt eine eigene nummerierte Zeile oder einen kurzen Satz. Das ist einfach und erfasst viel, muss aber hinterher geordnet werden.</p>
<p><b>Am besten für:</b> schnelle Inhalte, deren Struktur du nicht vorhersehen kannst.</p>
<h2>Schneller Vergleich</h2>
<div class="table-scroll"><table>
<tr><th>Methode</th><th>Tempo beim Mitschreiben</th><th>Leicht zu wiederholen</th><th>Zusammenfassung eingebaut</th></tr>
<tr><td>Cornell</td><td>Mittel</td><td>Hoch</td><td>Ja</td></tr>
<tr><td>Gliederung</td><td>Mittel</td><td>Hoch</td><td>Nein</td></tr>
<tr><td>Mapping</td><td>Mittel</td><td>Mittel</td><td>Teilweise (die Mitte)</td></tr>
<tr><td>Tabelle</td><td>Schnell, wenn vorbereitet</td><td>Hoch bei Vergleichen</td><td>Nein</td></tr>
<tr><td>Satzmethode</td><td>Schnell</td><td>Niedrig, bis geordnet</td><td>Nein</td></tr>
</table></div>
<h2>Von Hand oder getippt?</h2>
<p>Beides funktioniert. Tippen ist schneller, verleitet aber dazu, wörtlich mitzuschreiben; manche Studien deuten darauf hin, dass Menschen, die von Hand mitschreiben, den Stoff stärker verarbeiten, weil sie beim Schreiben verdichten müssen. Egal wie: Entscheidend ist, Gedanken in eigene Worte zu fassen, statt alles abzuschreiben.</p>
<h2>Von Notizen zur Zusammenfassung</h2>
<ol class="checks">
<li>Geh deine Notizen innerhalb eines Tages durch.</li>
<li>Fülle Lücken und kläre unklare Abkürzungen.</li>
<li>Schreib die Leitfrage oder das Thema oben hin.</li>
<li>Fasse unten in wenigen Sätzen zusammen, wie bei der Cornell-Methode.</li>
<li>Ergänze Fragen und Stichwörter zum Selbsttest.</li>
</ol>
<div class="example"><b>Beispiel</b><p><i>Originalnotizen (erfunden, Satzmethode):</i> „1. Wasserkreislauf = ständige Bewegung des Wassers. 2. Verdunstung aus Meeren, Seen. 3. Kondensation bildet Wolken. 4. Niederschlag – Regen, Schnee. 5. Sammlung in Flüssen, Grundwasser, zurück ins Meer.“</p><p><i>Zusammenfassung:</i> Im Wasserkreislauf bewegt sich Wasser ständig durch Verdunstung, Kondensation zu Wolken, Niederschlag und Sammlung, bevor es ins Meer zurückfließt.</p></div>
<h2>Wo eine App passt</h2>
<p>Wenn du deine Notizen tippst, kannst du sie auf iPhone oder iPad in Text Summary einfügen, bekommst Summary, Highlight und Keywords und nutzt die Keywords als Stichwörter zum Selbsttest. Das Ergebnis wird mit Datum in „Summary Records“ gespeichert. Deine eigene Zusammenfassung bleibt das beste Lernwerkzeug; die Fassung der App dient zum Vergleichen und Lückenfüllen. Mehr dazu unter <a href="/de/zusammenfassen/vorlesungsmitschrift/">Vorlesungsmitschrift zusammenfassen</a>.</p>""",
     faq=[
        ("Welche Mitschreibmethode ist die beste?", "Die eine beste gibt es nicht. Cornell ist ein starker Allrounder; die Gliederung passt zu strukturierten Inhalten, Mapping zu vernetzten Gedanken, die Tabelle zu Vergleichen."),
        ("Soll ich von Hand oder am Laptop mitschreiben?", "Beides funktioniert, wenn du Gedanken in eigenen Worten verdichtest. Vermeide es, alles wörtlich abzutippen."),
        ("Wie oft sollte ich meine Notizen wiederholen?", "Kurz nach der Vorlesung und dann in wachsenden Abständen, etwa nach ein paar Tagen und nach einer Woche."),
     ],
     related=["lecture-notes", "students", "how-to-find-keywords"]),

dict(key="check-ai-summaries", kind="k3", lang="de", path="/de/ratgeber/ki-zusammenfassungen-pruefen/", emoji="✅",
     title="KI-Zusammenfassung prüfen: Checkliste für mehr Genauigkeit",
     desc="KI-Zusammenfassungen können Nuancen übersehen oder Details erfinden. Mit dieser Checkliste prüfst du Fakten, Zahlen, Zitate, Zuordnung und Ton am Originaltext.",
     h1="Eine KI-Zusammenfassung prüfen",
     intro="KI-Zusammenfasser sparen Zeit, können aber wichtige Bedingungen weglassen, Gedanken vermischen oder Dinge behaupten, die nie in der Quelle standen. Ein paar Minuten Prüfung fangen die meisten Probleme ab, bevor sie in deinen Notizen, deiner Hausarbeit oder deinem Postfach landen.",
     body="""<h2>Warum KI-Zusammenfassungen danebenliegen</h2>
<p>Abstraktive KI-Zusammenfasser erzeugen neuen Text auf Basis von Mustern, die sie aus riesigen Textmengen gelernt haben. Meist ist das Ergebnis eine faire Verdichtung, doch typische Fehlerarten sind:</p>
<ul>
<li><b>Auslassung:</b> Eine Ausnahme, eine Einschränkung oder die Gegenseite eines Arguments fehlt.</li>
<li><b>Übertreibung:</b> Aus „kann senken“ wird „senkt“, aus einer Korrelation eine Ursache.</li>
<li><b>Falsche Zuordnung:</b> Die Ansicht eines Kritikers erscheint als die des Autors, oder ein Zitat wird der falschen Person zugeschrieben.</li>
<li><b>Zahlenfehler:</b> falsche Werte, Einheiten, Daten oder Zeiträume.</li>
<li><b>Erfindung:</b> flüssige Aussagen, die schlicht nicht in der Quelle stehen, oft Halluzinationen genannt.</li>
<li><b>Verlorener Ton:</b> Ironie, Humor oder Unsicherheit werden zu neutralen Aussagen plattgebügelt.</li>
</ul>
<h2>Die Checkliste</h2>
<ol class="checks">
<li><b>Kernaussage:</b> Entspricht der zentrale Punkt der Zusammenfassung der These des Autors? Suche den Satz in der Quelle, der ihn stützt.</li>
<li><b>Zahlen und Daten:</b> Prüfe jeden Wert am Original, einschließlich Einheiten und Zeiträumen.</li>
<li><b>Namen und Zitate:</b> Stimmen Personen, Organisationen und zitierte Worte exakt?</li>
<li><b>Vorbehalte:</b> Sind „könnte“, „manche“, „vorläufig“ oder „in dieser Stichprobe“ erhalten geblieben?</li>
<li><b>Zuordnung:</b> Werden Aussagen weiterhin denen zugeschrieben, die sie gemacht haben?</li>
<li><b>Ausgewogenheit:</b> Wenn die Quelle mehrere Sichtweisen darstellt, tut es die Zusammenfassung auch?</li>
<li><b>Nichts Zusätzliches:</b> Lässt sich jede Aussage in der Quelle wiederfinden? Lösche oder prüfe alles, was nicht dasteht.</li>
<li><b>Zweckmäßigkeit:</b> Passen Länge und Detailgrad zu dem, wofür du sie verwenden willst?</li>
</ol>
<div class="example"><b>Beispiel</b><p><i>Original (erfunden):</i> „In einem kleinen Pilotprojekt an zwei Schulen lasen Lernende, die das neue Leseprogramm nutzten, im Halbjahr etwas mehr Bücher als die übrigen. Die Forschenden weisen darauf hin, dass sich die Schulen freiwillig gemeldet haben und sich von anderen unterscheiden könnten.“</p><p><i>Fehlerhafte Zusammenfassung im KI-Stil:</i> „Das neue Leseprogramm bringt Schüler dazu, mehr Bücher zu lesen.“<br><i>Korrigierte Zusammenfassung:</i> In einem kleinen Pilotprojekt an zwei Schulen lasen Lernende mit dem Leseprogramm etwas mehr Bücher, wobei die freiwillig teilnehmenden Schulen nicht unbedingt typisch sind.</p></div>
<h2>Schnelle Techniken</h2>
<ul>
<li><b>Durchsuche die Quelle</b> mit der Suchfunktion von Browser oder App nach Schlüsselbegriffen und Zahlen aus der Zusammenfassung.</li>
<li><b>Lies Fazit und Einschränkungen</b> des Originals – die Teile, die KI am häufigsten verkürzt.</li>
<li><b>Vergleiche mit einer extraktiven Zusammenfassung.</b> Unser kostenloser <a href="/de/text-zusammenfassen/">Online-Zusammenfasser</a> zeigt die Kernsätze im Wortlaut der Quelle; betont die KI-Zusammenfassung etwas, das in diesen Sätzen nicht vorkommt, schau genauer hin.</li>
<li><b>Frag dich, was fehlt</b> – nicht nur, ob das Vorhandene stimmt.</li>
</ul>
<h2>Wann Prüfen besonders wichtig ist</h2>
<div class="table-scroll"><table>
<tr><th>Wenig Risiko</th><th>Hohes Risiko</th></tr>
<tr><td>Entscheiden, ob man einen Artikel liest</td><td>Alles, was du zitierst oder abgibst</td></tr>
<tr><td>Persönliche Erinnerungen</td><td>Gesundheits-, Rechts- oder Finanzinformationen</td></tr>
<tr><td>Den Kern eines Newsletters erfassen</td><td>Zusammenfassungen für Kollegen oder Kunden</td></tr>
</table></div>
<p>Bei hohem Risiko liest du die relevanten Teile des Originals selbst, und bei gesundheitlichen, rechtlichen oder finanziellen Entscheidungen fragst du eine qualifizierte Fachperson.</p>
<h2>Text Summary mit Bedacht nutzen</h2>
<p>Text Summary liefert dir auf iPhone oder iPad zu jedem eingefügten Text eine Summary, ein Highlight und Keywords. Die Keywords sind ein schneller erster Check – fehlt ein wichtiges Konzept aus dem Original, hat die Zusammenfassung es womöglich übersprungen. Nutze die Checkliste oben, bevor du dich auf ein Ergebnis verlässt, zitiere die Originalquelle statt der Zusammenfassung und halte dich an die KI-Regeln deiner Schule, Hochschule oder deines Arbeitgebers.</p>""",
     faq=[
        ("Sind KI-Zusammenfassungen zuverlässig?", "Oft nützlich, aber nicht garantiert korrekt. Prüfe wichtige Fakten, Zahlen, Zitate und Schlussfolgerungen an der Quelle."),
        ("Was ist eine KI-Halluzination in einer Zusammenfassung?", "Eine flüssige Aussage, die nicht vom Quelltext gedeckt ist – etwa eine erfundene Zahl oder ein Fazit, das der Autor nie gezogen hat."),
        ("Darf ich eine KI-Zusammenfassung zitieren?", "Zitiere das Originalwerk, das du zusammengefasst hast. Manche Hochschulen verlangen zusätzlich, dass du KI-Unterstützung offenlegst."),
     ],
     related=["extractive-vs-abstractive", "summarize-without-plagiarism", "research-paper"]),

dict(key="summarize-without-plagiarism", kind="k3", lang="de", path="/de/ratgeber/ohne-plagiat-zusammenfassen/", emoji="\U0001F6E1️",
     title="Ohne Plagiat zusammenfassen: ein praktischer Leitfaden",
     desc="So fasst du eine Quelle ohne Plagiat zusammen: aus dem Verständnis schreiben, Patchwriting vermeiden, korrekt zitieren und KI-Tools im Rahmen der Regeln nutzen.",
     h1="Zusammenfassen ohne Plagiat",
     intro="Fremde Arbeiten zusammenzufassen ist im wissenschaftlichen und beruflichen Schreiben legitim und erwünscht – solange die Worte deine sind und die Anerkennung beim Urheber bleibt. Mit diesen Gewohnheiten bleiben deine Zusammenfassungen klar auf der richtigen Seite.",
     body="""<h2>Was gilt bei einer Zusammenfassung als Plagiat?</h2>
<p>Plagiat heißt, fremde Worte oder Gedanken als eigene auszugeben. Bei Zusammenfassungen passiert das meist auf drei Arten:</p>
<ul>
<li><b>Keine Quellenangabe:</b> die Gedanken einer Quelle zusammenfassen, ohne sie zu nennen.</li>
<li><b>Übernommener Wortlaut:</b> Formulierungen oder Sätze ohne Anführungszeichen übernehmen, selbst wenn die Quelle genannt ist.</li>
<li><b>Patchwriting:</b> den Satzbau des Originals beibehalten und Synonyme einsetzen.</li>
</ul>
<p>Je nach Hochschule kann auch das Einreichen KI-generierter Texte als eigene Leistung gegen die Regeln guter wissenschaftlicher Praxis verstoßen.</p>
<h2>Eine Methode, die Abschreiben verhindert</h2>
<ol class="checks">
<li><b>Lesen, bis du verstehst.</b> Was du nicht erklären kannst, kannst du nicht in eigenen Worten zusammenfassen.</li>
<li><b>Notizen in eigenen Worten machen</b> und jede wörtlich übernommene Formulierung mit Anführungszeichen und Seitenzahl kennzeichnen.</li>
<li><b>Die Quelle schließen</b> und die Zusammenfassung aus Notizen und Gedächtnis schreiben.</li>
<li><b>Mit dem Original vergleichen</b> – auf Genauigkeit und auf versehentliche Anklänge an den Wortlaut.</li>
<li><b>Die Quelle angeben</b> im vorgeschriebenen Stil, im Text und im Literaturverzeichnis.</li>
</ol>
<h2>Patchwriting oder echte Zusammenfassung</h2>
<div class="example"><b>Beispiel</b><p><i>Original (erfunden):</i> „Gemeinschaftsgärten können Nachbarschaften stärken, indem sie den Bewohnern einen gemeinsamen Ort bieten, an dem sie sich treffen, zusammenarbeiten und stolz auf ihre Umgebung sein können.“</p><p><i>Patchwriting (vermeiden):</i> Gemeinschaftsgärten können Wohnviertel festigen, indem sie den Anwohnern einen geteilten Ort geben, an dem sie zusammenkommen, kooperieren und stolz auf ihr Umfeld sein können.<br><i>Echte Zusammenfassung:</i> Laut der Autorin bringen Gemeinschaftsgärten Nachbarn zusammen.</p></div>
<p>Die Patchwriting-Fassung folgt dem Original Wort für Wort. Die Zusammenfassung verdichtet den Gedanken und formuliert ihn in neuer Struktur, mit Zuordnung.</p>
<h2>Zusammenfassungen belegen</h2>
<div class="table-scroll"><table>
<tr><th>Situation</th><th>Was zu tun ist</th></tr>
<tr><td>Eine ganze Quelle zusammenfassen</td><td>Autor und Jahr (oder die Entsprechung deines Zitierstils) nennen und die Quelle ins Literaturverzeichnis aufnehmen</td></tr>
<tr><td>Einen bestimmten Abschnitt zusammenfassen</td><td>Seiten- oder Abschnittsangabe ergänzen, wenn dein Stil es empfiehlt</td></tr>
<tr><td>Eine prägnante Formulierung behalten</td><td>In Anführungszeichen setzen und belegen</td></tr>
<tr><td>Allgemeinwissen</td><td>Allgemein bekannte Fakten brauchen meist keinen Beleg; im Zweifel belegen</td></tr>
</table></div>
<h2>Redeeinleitende Wendungen helfen</h2>
<p>Wendungen wie „Müller argumentiert, dass ...“ oder „Laut dem Bericht ...“ machen klar, welche Gedanken aus der Quelle stammen, und lassen deinen eigenen Beitrag besser erkennen. Nutze sie am Anfang und erinnere die Leser in längeren Zusammenfassungen regelmäßig daran – im Deutschen hilft dabei auch der Konjunktiv der indirekten Rede.</p>
<h2>KI-Tools und wissenschaftliche Redlichkeit</h2>
<ul>
<li>Prüfe vor dem Einsatz von KI-Zusammenfassern für bewertete Arbeiten die Regeln deines Kurses oder deiner Hochschule.</li>
<li>Ist KI-Nutzung erlaubt, halte dich an etwaige Offenlegungspflichten.</li>
<li>Zitiere für die Gedanken die Originalquelle, nicht das Zusammenfassungs-Tool.</li>
<li>Prüfe die Zusammenfassung an der Quelle – für Fehler bist du verantwortlich.</li>
<li>Denk daran, dass Plagiatssoftware und Lehrkräfte Texte bemerken können, die nicht nach dir klingen.</li>
</ul>
<h2>Wo Text Summary hineinpasst</h2>
<p>Text Summary auf iPhone und iPad soll dir helfen, Texte schnell zu verstehen: Text einfügen und Summary, Highlight und Keywords erhalten. So genutzt – um die Kernaussage zu erfassen, bevor du aus deinen Notizen deine eigene Zusammenfassung schreibst – unterstützt die App das Lernen. Ihr Ergebnis in bewertete Arbeiten zu kopieren, ist womöglich nicht erlaubt; halte dich an die Regeln deiner Einrichtung. Siehe auch <a href="/de/ratgeber/unterschied-zusammenfassung-paraphrase/">Unterschied Zusammenfassung und Paraphrase</a>.</p><p>Wenn du unsicher bist, ob etwas einen Beleg braucht, frag deine Lehrkraft oder schau in die Richtlinien deiner Hochschule zur guten wissenschaftlichen Praxis; zu viel zu belegen ist selten ein Problem, zu wenig oft schon.</p>
""",
     faq=[
        ("Muss ich eine Zusammenfassung belegen, wenn ich eigene Worte verwendet habe?", "Ja. Die Worte sind deine, die Gedanken aber stammen aus der Quelle – ein Beleg ist daher nötig."),
        ("Was ist Patchwriting?", "Eine Passage umschreiben, indem man Wörter durch Synonyme ersetzt und den Satzbau beibehält. Viele Hochschulen werten das als Plagiat."),
        ("Kann Plagiatssoftware KI-Zusammenfassungen erkennen?", "Manche Tools versuchen es, mit unterschiedlicher Zuverlässigkeit. Unabhängig davon gelten die KI-Regeln deiner Hochschule."),
     ],
     related=["summary-vs-paraphrase", "check-ai-summaries", "students"]),
]
