# -*- coding: utf-8 -*-
"""French content pages for summarytext.app (26 pages: k1, k2, k3)."""

PAGES = []

# ---------------------------------------------------------------- k1: que résumer
PAGES += [
dict(key="article", kind="k1", lang="fr", path="/fr/resumer/article/", emoji="\U0001F4F0",
     title="Comment résumer un article : la méthode pas à pas",
     desc="Résumer un article en cinq étapes : trouver la thèse, repérer les idées clés, couper les exemples et rédiger un résumé court et fidèle avec vos propres mots.",
     h1="Comment résumer un article",
     intro="Un bon résumé d’article dit en quelques lignes ce que le texte défend et pourquoi. Voici une méthode fiable pour les articles de magazine, les billets de blog, les tribunes et les articles explicatifs en ligne.",
     body="""<h2>Commencez par lire pour saisir l’essentiel</h2>
<p>Lisez l’article une première fois du début à la fin sans prendre de notes. Votre seul objectif à ce stade est de répondre à une question : <b>que cherche à me dire l’auteur ?</b> Le titre et les intertitres aident, mais ils sont écrits pour attirer le clic : ne considérez pas d’office le titre comme la thèse. Cherchez la phrase, souvent dans les premiers paragraphes ou dans la conclusion, où l’auteur énonce directement son idée principale.</p>
<h2>Une méthode en cinq étapes</h2>
<ol class="checks">
<li><b>Identifiez la thèse.</b> Notez-la en une phrase, avec vos propres mots.</li>
<li><b>Repérez les idées secondaires.</b> Pour chaque partie ou groupe de paragraphes, notez la seule idée qu’il apporte. La plupart des articles en comptent trois à cinq.</li>
<li><b>Séparez les affirmations des preuves.</b> Statistiques, citations et anecdotes appuient une idée ; c’est l’idée elle-même qui a sa place dans le résumé.</li>
<li><b>Notez la conclusion.</b> L’auteur recommande-t-il quelque chose, fait-il une prévision ou laisse-t-il une question ouverte ?</li>
<li><b>Rédigez et resserrez.</b> Réunissez thèse, idées secondaires et conclusion en un paragraphe, puis supprimez chaque mot qui n’apporte rien.</li>
</ol>
<h2>Ce qu’il faut garder et ce qu’il faut couper</h2>
<div class="table-scroll"><table>
<tr><th>À garder</th><th>À couper</th></tr>
<tr><td>L’argument ou le constat principal</td><td>Les anecdotes et les accroches d’introduction</td></tr>
<tr><td>Les raisons clés et les preuves les plus importantes</td><td>Les exemples répétés qui illustrent la même idée</td></tr>
<tr><td>La conclusion ou la recommandation de l’auteur</td><td>Les longues citations et le contexte que vous connaissez déjà</td></tr>
<tr><td>L’auteur et le support, si vous devez le citer</td><td>Votre propre avis (sauf si vous rédigez une réponse)</td></tr>
</table></div>
<h2>Quelle longueur pour le résumé d’un article ?</h2>
<p>Dans la plupart des cas, visez <b>environ 10 à 25 % de l’original</b>. Un article de fond de 1 500 mots peut devenir un résumé de 150 à 300 mots, tandis qu’une note pour vous-même peut tenir en deux ou trois phrases. Si une consigne fixe un nombre de mots, c’est elle qui prime. Utilisez un <a href="/fr/compteur-de-mots/">compteur de mots</a> pour comparer votre brouillon à la source.</p>
<div class="example"><b>Exemple</b><p><i>Original (extrait) :</i> « Plusieurs villes de la région remplacent l’asphalte des cours d’école par des arbres, du gazon et de petits potagers. Les enseignants constatent que les élèves sont plus calmes après la récréation, et les mairies indiquent que ces espaces verts absorbent les fortes pluies qui inondaient autrefois les rues voisines. Les travaux coûtent plus cher au départ, mais leurs défenseurs estiment qu’ils sont rentabilisés grâce à un entretien moindre et à moins de réparations après inondation. »</p><p><i>Résumé :</i> Certaines villes transforment les cours d’école goudronnées en espaces verts, ce qui semble apaiser les élèves et limiter les inondations ; malgré un coût initial plus élevé, leurs partisans attendent des économies à long terme.</p></div>
<h2>Erreurs fréquentes</h2>
<ul>
<li><b>Résumer paragraphe par paragraphe.</b> Vous obtenez une copie raccourcie, pas un résumé. Regroupez plutôt les idées.</li>
<li><b>Glisser votre avis.</b> Des mots comme « de façon convaincante » ou « à tort » relèvent de la critique, pas du résumé.</li>
<li><b>Recopier des formules.</b> Si vous gardez les mots exacts de l’auteur, mettez-les entre guillemets et citez-les.</li>
<li><b>Oublier la conclusion.</b> Le lecteur veut savoir où aboutit l’argument.</li>
<li><b>Se tromper de chiffres.</b> Revérifiez chaque statistique conservée dans l’article.</li>
</ul>
<h2>Utiliser une appli pour un premier jet</h2>
<p>Si vous avez une pile d’articles à parcourir, collez-les un par un dans Text Summary sur votre iPhone ou iPad. Vous obtenez un court Summary, un Highlight avec le point le plus important et quelques Keywords, ce qui aide à décider quels articles méritent une lecture attentive. Prenez ce résultat comme point de départ : comparez-le à l’article, corrigez ce qui manque de nuance et rédigez la version finale avec vos mots si vous devez la rendre.</p>""",
     faq=[
        ("Combien de phrases doit compter le résumé d’un article ?", "Pour un article court, trois à cinq phrases suffisent généralement à couvrir la thèse, les principales idées et la conclusion. Un texte plus long peut demander un ou deux paragraphes."),
        ("Faut-il mentionner le nom de l’auteur ?", "Oui si le résumé sera partagé ou noté. Une ouverture classique : Dans « Titre » (Publication, année), l’auteur soutient que…"),
        ("Peut-on mettre des citations dans un résumé ?", "Avec parcimonie. Un résumé doit être surtout rédigé avec vos mots ; si une formule est essentielle, citez-la exactement et indiquez la source."),
        ("Quelle différence entre résumer et faire la critique d’un article ?", "Le résumé rapporte ce que dit l’article de façon neutre. La critique évalue en plus la manière dont il le dit."),
     ],
     related=["how-to-write-a-summary", "news-story", "how-long-should-a-summary-be"]),

dict(key="research-paper", kind="k1", lang="fr", path="/fr/resumer/article-scientifique/", emoji="\U0001F52C",
     title="Comment résumer un article scientifique sans rater l’essentiel",
     desc="Résumer un article scientifique : lire dans le bon ordre, saisir question, méthode, résultats et limites, puis rédiger un résumé clair et fidèle à l’étude.",
     h1="Comment résumer un article scientifique",
     intro="Les articles scientifiques suivent une structure prévisible, ce qui les rend plus faciles à résumer une fois qu’on sait où chercher. L’astuce consiste à saisir la question, la méthode, le résultat principal et ses limites sans se noyer dans les détails.",
     body="""<h2>Lisez dans un ordre plus malin</h2>
<p>Inutile de lire un article de la première à la dernière ligne. Pour le résumer, cet ordre fait gagner du temps :</p>
<ol>
<li><b>Titre et abstract</b> : le résumé des auteurs eux-mêmes. Utile, mais rédigé pour présenter le travail sous son meilleur jour.</li>
<li><b>Dernier paragraphe de l’introduction</b> : c’est là qu’est généralement posée la question de recherche ou l’hypothèse.</li>
<li><b>Figures et tableaux</b> : les résultats essentiels s’y trouvent souvent.</li>
<li><b>Discussion et conclusion</b> : ce que les auteurs pensent que signifient les résultats, et les limites qu’ils reconnaissent.</li>
<li><b>Méthode</b> : lisez-en assez pour connaître le protocole, l’échantillon et les mesures.</li>
</ol>
<h2>Les cinq éléments de tout résumé d’article</h2>
<ol class="checks">
<li><b>Question :</b> quel problème l’étude traite-t-elle, et pourquoi est-ce important ?</li>
<li><b>Méthode :</b> de quel type d’étude s’agit-il (expérience, enquête, cohorte, revue, modèle), sur qui ou sur quoi, et à quelle échelle ?</li>
<li><b>Résultats principaux :</b> les constats clés, avec les chiffres les plus importants si nécessaire.</li>
<li><b>Interprétation :</b> ce que les auteurs concluent de ces résultats.</li>
<li><b>Limites :</b> taille de l’échantillon, faiblesses du protocole ou questions ouvertes qui influent sur la confiance et la portée des conclusions.</li>
</ol>
<h2>Distinguez résultats et affirmations</h2>
<p>Une erreur courante consiste à reprendre l’affirmation la plus forte des auteurs comme s’il s’agissait du résultat. « L’intervention a amélioré les résultats aux tests d’une marge faible mais significative dans une académie » est un résultat. « L’intervention transforme l’apprentissage » est une interprétation. Un résumé rigoureux rapporte les deux et indique clairement ce qui relève de l’un ou de l’autre. Méfiez-vous en particulier du vocabulaire causal : une étude corrélationnelle ne peut pas montrer qu’une chose en cause une autre, même si la discussion le laisse entendre.</p>
<div class="example"><b>Exemple</b><p><i>Original (extrait d’abstract inventé) :</i> « Nous avons interrogé 412 étudiants de première année sur leur sommeil et leurs notes pendant un semestre. Ceux qui déclaraient dormir moins de six heures les soirs de semaine avaient une moyenne inférieure à ceux qui dormaient sept heures ou plus, même en tenant compte de la charge de cours. Les données étant déclaratives et observationnelles, nous ne pouvons pas déterminer si le manque de sommeil cause de moins bonnes notes. »</p><p><i>Résumé :</i> Dans une enquête d’un semestre auprès de 412 étudiants de première année, un sommeil plus court en semaine est associé à de moins bonnes notes, mais le caractère déclaratif et observationnel de l’étude ne permet pas d’établir de lien de cause à effet.</p></div>
<h2>Longueur et format</h2>
<p>Pour un état de l’art ou une bibliographie commentée, le résumé d’un article fait souvent <b>100 à 200 mots</b>. Pour vos propres notes, un format structuré fonctionne bien : une ligne chacune pour la question, la méthode, les résultats, la conclusion et les limites, plus la référence complète. Si vous devez rédiger l’abstract de votre propre travail, consultez <a href="/fr/guides/rediger-un-abstract/">comment rédiger un abstract</a>.</p>
<h2>Erreurs à éviter</h2>
<ul>
<li>Recopier l’abstract et l’appeler résumé : c’est la présentation des auteurs, pas la vôtre.</li>
<li>Omettre l’échantillon ou le contexte, qui indiquent jusqu’où les résultats s’appliquent.</li>
<li>Arrondir ou mal reporter les chiffres. Reprenez-les directement dans les tableaux.</li>
<li>Ignorer la partie consacrée aux limites.</li>
</ul>
<h2>Quand un résumé par IA aide</h2>
<p>Quand vous triez des dizaines d’articles, coller l’abstract et la discussion dans Text Summary vous donne rapidement un Summary, un Highlight et des Keywords pour chacun, ce qui aide à distinguer le pertinent du hors-sujet. Pour tout ce que vous citerez, revenez à l’article lui-même : les résumés par IA peuvent brouiller la frontière entre résultats et spéculation, et se tromper sur les chiffres.</p>""",
     faq=[
        ("Puis-je simplement utiliser l’abstract comme résumé ?", "Non. L’abstract reprend les mots et le cadrage des auteurs. Le réutiliser sans guillemets est du plagiat, et il insiste rarement sur les limites."),
        ("Faut-il inclure des statistiques dans le résumé d’un article ?", "Gardez le ou les deux chiffres qui portent le résultat principal, comme la taille de l’échantillon et l’effet, et recopiez-les exactement."),
        ("Comment résumer un article que je ne comprends pas entièrement ?", "Concentrez-vous sur la question, le protocole et la conclusion en langage simple, cherchez les termes clés et notez ce dont vous n’êtes pas sûr au lieu de deviner."),
     ],
     related=["how-to-write-an-abstract", "researchers", "check-ai-summaries"]),

dict(key="book-chapter", kind="k1", lang="fr", path="/fr/resumer/chapitre-de-livre/", emoji="\U0001F4D6",
     title="Comment résumer un chapitre de livre : roman et essai",
     desc="Résumer un chapitre de livre pour un cours ou des révisions : quoi suivre dans un roman ou un essai, quelle longueur viser et un modèle simple à réutiliser.",
     h1="Comment résumer un chapitre de livre",
     intro="Les résumés de chapitres transforment un long livre en un support que l’on révise en quelques minutes. L’approche diffère pour un roman et un ouvrage documentaire, mais dans les deux cas il s’agit de saisir ce qui change et pourquoi c’est important.",
     body="""<h2>Avant de commencer</h2>
<p>Sachez pourquoi vous résumez. Un résumé de chapitre pour réviser un examen doit contenir les notions et les arguments clés ; pour un club de lecture, l’intrigue et les personnages ; pour un enseignant, parfois les deux, avec des éléments du texte à l’appui. Parcourez le titre du chapitre, les intertitres ainsi que le premier et le dernier paragraphe avant une lecture attentive : ils donnent souvent le cadre de tout le chapitre.</p>
<h2>Résumer un texte de fiction</h2>
<p>Pour un roman ou une nouvelle, concentrez-vous sur <b>ce qui se passe et ce qui change</b> :</p>
<ul>
<li><b>Événements :</b> les deux à quatre moments qui font avancer l’histoire. Laissez de côté les scènes d’ambiance.</li>
<li><b>Personnages :</b> qui intervient, et comment évoluent leur situation, leurs relations ou leur compréhension.</li>
<li><b>Cadre :</b> seulement s’il change ou compte pour les événements.</li>
<li><b>Conflit et tournant :</b> quel problème apparaît ou se résout ?</li>
<li><b>Thèmes ou motifs :</b> une ligne sur les idées développées, si votre cours demande une analyse.</li>
</ul>
<p>Rédigez au présent (« Mara découvre la lettre ») : c’est l’usage pour parler d’une œuvre littéraire.</p>
<h2>Résumer un ouvrage documentaire</h2>
<p>Pour un manuel, un livre d’histoire, de sciences ou d’économie, concentrez-vous sur <b>l’argumentation</b> :</p>
<ul>
<li>L’idée principale ou l’objectif du chapitre.</li>
<li>Les notions clés et la façon dont l’auteur les définit.</li>
<li>Les principales preuves ou exemples : un ou deux, pas tous.</li>
<li>Le lien avec le chapitre précédent et la transition vers le suivant.</li>
</ul>
<h2>Un modèle réutilisable</h2>
<ol class="checks">
<li><b>Chapitre et pages :</b> numéro, titre, pages.</li>
<li><b>Idée principale :</b> une phrase.</li>
<li><b>Événements ou idées clés :</b> trois à cinq puces.</li>
<li><b>Termes, noms ou citations importants :</b> avec le numéro de page.</li>
<li><b>Pourquoi c’est important :</b> une phrase qui relie le chapitre à l’ensemble du livre.</li>
</ol>
<div class="example"><b>Exemple</b><p><i>Original (passage inventé) :</i> « Tomas s’était promis de ne plus retourner au port. Mais quand l’alerte tempête passa à la radio et que sa sœur ne répondit pas au téléphone, il prit la vieille camionnette et roula sous la pluie, devant la boulangerie fermée et l’école déserte, jusqu’à apercevoir son bateau toujours amarré au bout de la jetée. »</p><p><i>Résumé :</i> Malgré sa promesse, Tomas retourne au port en pleine tempête pour retrouver sa sœur, dont le bateau est toujours à la jetée.</p></div>
<h2>Quelle longueur ?</h2>
<p>Un résumé de chapitre pour des fiches de révision compte généralement <b>150 à 300 mots</b>, soit environ une demi-page. Si vous résumez tout un livre chapitre par chapitre, gardez chaque résumé court pour que l’ensemble reste lisible. Voir <a href="/fr/guides/longueur-d-un-resume/">quelle longueur pour un résumé</a> pour d’autres repères.</p>
<h2>Erreurs fréquentes</h2>
<ul>
<li>Raconter chaque scène dans l’ordre au lieu de choisir les plus importantes.</li>
<li>Oublier les numéros de page, dont vous aurez besoin pour vos dissertations.</li>
<li>Confondre ce que pense un personnage avec ce que défend l’auteur.</li>
<li>Faire de l’analyse quand la consigne ne demande qu’un résumé, ou l’inverse.</li>
</ul>
<h2>Utiliser une appli</h2>
<p>Si vous avez des notes tapées ou une version numérique d’un chapitre que vous avez le droit d’utiliser, vous pouvez la coller dans Text Summary pour obtenir rapidement un Summary, un Highlight et des Keywords pour vos révisions. Vérifiez le résultat avec le livre : les résumés de fiction par IA peuvent passer à côté de l’ironie, des sous-entendus ou de qui a dit quoi. Gardez vos propres notes pour tout ce que vous rendrez.</p>""",
     faq=[
        ("Un résumé de chapitre doit-il contenir des citations ?", "En général, pas plus d’une citation courte et importante, avec le numéro de page. Le reste doit être rédigé avec vos mots."),
        ("Quel temps utiliser pour résumer une fiction ?", "Le présent est l’usage pour décrire ce qui se passe dans une œuvre littéraire, en français comme en anglais."),
        ("Comment résumer un chapitre très long ?", "Découpez-le en parties, écrivez une phrase par partie, puis réunissez et resserrez ces phrases en un paragraphe."),
     ],
     related=["students", "lecture-notes", "how-to-write-a-summary"]),

dict(key="essay", kind="k1", lang="fr", path="/fr/resumer/essai/", emoji="✍️",
     title="Comment résumer un essai : thèse, arguments, conclusion",
     desc="Résumer un essai clairement : identifier la thèse, suivre chaque argument, couper les exemples et rédiger un résumé neutre, à la bonne longueur et au bon ton.",
     h1="Comment résumer un essai",
     intro="Un essai s’organise autour d’une thèse et d’un enchaînement d’arguments, ce qui donne à votre résumé un squelette tout prêt. Votre travail consiste à montrer ce squelette clairement et de façon neutre, en beaucoup moins de mots.",
     body="""<h2>Trouvez d’abord la thèse</h2>
<p>La thèse est l’affirmation centrale de l’essai. Dans les essais d’étudiants et universitaires, elle apparaît souvent à la fin de l’introduction ; dans les essais plus longs ou plus littéraires, elle peut se construire lentement et ne devenir explicite qu’à la fin. Demandez-vous : <b>si l’auteur ne pouvait dire qu’une phrase, laquelle serait-ce ?</b> Écrivez cette phrase avec vos mots avant toute autre chose.</p>
<h2>Suivez le fil de l’argumentation</h2>
<p>La plupart des essais avancent par une série d’arguments qui soutiennent chacun la thèse. Les phrases d’ouverture des paragraphes sont le meilleur guide. Notez chaque raison principale en quelques mots et observez comment l’auteur traite les <b>contre-arguments</b> : un bon résumé signale si l’essai examine un point de vue opposé et comment il y répond.</p>
<h2>Étape par étape</h2>
<ol class="checks">
<li>Lisez tout l’essai une fois sans prendre de notes.</li>
<li>Soulignez la thèse et la phrase d’idée de chaque paragraphe.</li>
<li>Écrivez chaque idée principale avec vos mots, une ligne chacune.</li>
<li>Notez la conclusion : reformule-t-elle, prolonge-t-elle ou nuance-t-elle la thèse ?</li>
<li>Rédigez un paragraphe : auteur et titre, thèse, idées principales, conclusion.</li>
<li>Coupez les exemples, les questions rhétoriques et les répétitions.</li>
<li>Relisez l’essai une dernière fois pour vérifier que vous n’en avez pas changé le sens.</li>
</ol>
<h2>Gardez un ton neutre</h2>
<p>Un résumé rapporte, il ne juge pas. Employez des verbes introducteurs qui décrivent fidèlement ce que fait l’auteur : <i>soutient, affirme, suggère, explique, interroge, conclut</i>. Évitez les termes évaluatifs comme <i>brillamment</i> ou <i>ne parvient pas à</i>, sauf si la consigne demande une réponse ou une critique. Attribuez régulièrement les idées (« l’auteur estime que… ») pour que le lecteur ne confonde jamais les vues de l’essai avec les vôtres.</p>
<div class="example"><b>Exemple</b><p><i>Original (extrait inventé) :</i> « On défend souvent les devoirs à la maison comme un moyen d’acquérir de la discipline. Pourtant, chez les plus jeunes, de longs devoirs peuvent empiéter sur la lecture plaisir, le jeu et le temps en famille, qui enseignent eux aussi la maîtrise de soi. Les écoles devraient donc limiter les devoirs des élèves du primaire à des tâches courtes et ciblées, et réserver les projets autonomes plus longs aux élèves plus âgés. »</p><p><i>Résumé :</i> L’auteur soutient que l’école primaire devrait limiter les devoirs à des tâches courtes et ciblées, car les longs devoirs prennent du temps sur des activités qui développent aussi la discipline, et réserver les projets plus ambitieux aux élèves plus âgés.</p></div>
<h2>Longueur</h2>
<p>Le résumé d’un essai classique tient souvent en <b>un paragraphe de 100 à 250 mots</b>, soit environ 10 à 25 % de l’original. Un résumé en une phrase est aussi utile : il vous oblige à formuler précisément la thèse et sa raison principale. Pour plus de détails, voir <a href="/fr/guides/longueur-d-un-resume/">quelle longueur pour un résumé</a>.</p>
<h2>Erreurs à éviter</h2>
<ul>
<li>Commencer par le contexte au lieu de la thèse.</li>
<li>Énumérer tous les exemples donnés par l’auteur.</li>
<li>Recopier des phrases en changeant quelques mots : c’est encore trop proche de la source. Voir <a href="/fr/guides/resumer-sans-plagier/">résumer sans plagier</a>.</li>
<li>Ajouter vos propres contre-arguments.</li>
</ul>
<h2>Essayez avec l’appli</h2>
<p>L’essai sur l’éducation présenté sur notre page d’accueil est un exemple réel : Text Summary l’a transformé en un paragraphe de Summary, un Highlight d’une ligne et quelques Keywords. Ce type de résultat permet de vérifier votre propre lecture : si le Highlight de l’appli diffère de la thèse que vous avez repérée, relisez l’essai pour comprendre pourquoi. Pour un travail noté, rédigez votre propre résumé et respectez les règles de votre établissement sur les outils d’IA.</p>""",
     faq=[
        ("Où se trouve la thèse dans un essai ?", "Le plus souvent à la fin de l’introduction, mais parfois dans la conclusion ou répartie sur le début. Cherchez l’affirmation que chaque paragraphe soutient."),
        ("Un résumé peut-il contenir mon avis ?", "Pas un résumé pur. Si la consigne demande un résumé suivi d’une réponse, gardez le résumé neutre et donnez votre avis dans une partie distincte."),
        ("Quels verbes utiliser pour résumer un essai ?", "Des verbes introducteurs neutres comme soutenir, expliquer, suggérer, maintenir, reconnaître et conclure."),
     ],
     related=["how-to-write-a-summary", "summary-vs-paraphrase", "students"]),

dict(key="news-story", kind="k1", lang="fr", path="/fr/resumer/article-de-presse/", emoji="\U0001F5DE️",
     title="Comment résumer un article de presse : la méthode QQOQCP",
     desc="Résumer un article de presse en deux ou trois phrases grâce au QQOQCP et à la pyramide inversée, en gardant exacts les faits, les sources et les chiffres.",
     h1="Comment résumer un article de presse",
     intro="Les articles d’actualité sont écrits pour que les faits les plus importants arrivent en premier, ce qui en fait les textes les plus faciles à résumer. La difficulté est de rester exact et de distinguer ce qui s’est passé de ce que les gens en disent.",
     body="""<h2>Tirez parti de la pyramide inversée</h2>
<p>La plupart des articles d’actualité suivent la <b>pyramide inversée</b> : l’essentiel dans le premier ou les deux premiers paragraphes, puis les détails, citations et contexte par ordre d’importance décroissant. Le chapô ou le premier paragraphe contient donc souvent l’essentiel de votre résumé. Lisez-le attentivement, puis parcourez la suite à la recherche de ce qui le modifie ou le nuance.</p>
<h2>Répondez au QQOQCP</h2>
<div class="table-scroll"><table>
<tr><th>Question</th><th>Ce qu’il faut chercher</th></tr>
<tr><td><b>Qui ?</b></td><td>Les personnes, organisations ou lieux concernés</td></tr>
<tr><td><b>Quoi ?</b></td><td>L’événement, la décision ou le constat</td></tr>
<tr><td><b>Quand ?</b></td><td>La date ou la période</td></tr>
<tr><td><b>Où ?</b></td><td>Le lieu</td></tr>
<tr><td><b>Pourquoi ?</b></td><td>La cause ou la raison avancée, et qui l’avance</td></tr>
<tr><td><b>Comment ?</b></td><td>Comment c’est arrivé ou comment cela fonctionnera</td></tr>
</table></div>
<p>Tous les articles ne répondent pas aux six questions. Si le « pourquoi » est inconnu ou contesté, dites-le plutôt que de combler le vide.</p>
<h2>Faits et propos rapportés</h2>
<p>Le bon journalisme attribue les affirmations : « selon la police », « d’après le ministère », « les détracteurs estiment ». Conservez cette attribution dans votre résumé. Écrire « la réforme réduira les coûts » quand l’article dit « le gouvernement affirme que la réforme réduira les coûts » transforme une affirmation en fait. C’est l’erreur la plus fréquente dans les résumés d’actualité, qu’ils soient écrits par un humain ou par une IA.</p>
<div class="example"><b>Exemple</b><p><i>Original (article inventé) :</i> « Le conseil municipal a voté mardi, par 7 voix contre 2, la fermeture de la rue principale aux voitures le samedi de juin à septembre. Les élus estiment que ce changement aidera les commerces locaux et rendra le centre plus sûr pour les piétons. Certains commerçants se sont opposés au projet, craignant que les clients venant en voiture des villages voisins ne se détournent. »</p><p><i>Résumé :</i> Mardi, le conseil municipal a voté par 7 voix contre 2 la piétonnisation de la rue principale les samedis d’été, au nom des commerces et des piétons, mais certains commerçants craignent de perdre les clients venant en voiture.</p></div>
<h2>Quelle longueur ?</h2>
<p>Le résumé d’un article d’actualité tient généralement en <b>une à trois phrases</b>, souvent moins de 60 mots. Dans une revue de presse couvrant plusieurs sujets, une phrase par article avec un lien vers la source est la norme. Pour un long reportage ou une analyse, utilisez plutôt la méthode du <a href="/fr/resumer/article/">résumé d’article</a>.</p>
<h2>Liste de vérification avant de partager</h2>
<ol class="checks">
<li>Chiffres, dates et noms correspondent exactement à l’article.</li>
<li>Les affirmations sont attribuées à leur auteur.</li>
<li>Les deux parties sont mentionnées si l’article rapporte un désaccord.</li>
<li>Vous indiquez la source et la date : l’actualité évolue vite.</li>
<li>L’angle du titre n’a pas remplacé ce que l’article rapporte réellement.</li>
</ol>
<h2>Erreurs fréquentes</h2>
<ul>
<li>Résumer le titre au lieu de l’article.</li>
<li>Supprimer des nuances comme « provisoire », « estimé » ou « présumé ».</li>
<li>Mélanger des informations tirées d’autres articles que vous avez lus.</li>
</ul>
<h2>Résumer plusieurs articles à la fois</h2>
<p>Si vous suivez un sujet qui évolue ou préparez une revue de presse quotidienne, résumez d’abord chaque article séparément, puis rassemblez-les. Notez ce qui est nouveau dans chaque mise à jour, quels détails antérieurs ont été corrigés et sur quoi les médias divergent. Classez la revue par importance pour votre lecteur plutôt que par heure de publication, et gardez un lien et une date pour chaque élément afin que chacun puisse vérifier la source.</p>
<h2>Utiliser une appli</h2>
<p>Pour rattraper rapidement de longs articles, collez le texte dans Text Summary afin d’obtenir un Summary, un Highlight et des Keywords, puis écoutez-le avec le bouton de lecture à voix haute pendant que vous faites autre chose. Avant de transmettre quoi que ce soit, vérifiez les noms, chiffres et attributions dans l’article original.</p>""",
     faq=[
        ("Qu’est-ce que le chapô d’un article de presse ?", "Le texte d’ouverture, placé sous le titre, qui contient normalement les faits essentiels : qui, quoi, quand et où."),
        ("Jusqu’à quel point un résumé d’actualité peut-il être court ?", "Une phrase suffit souvent pour un article factuel simple, à condition qu’elle réponde exactement à qui, quoi et quand."),
        ("Faut-il reprendre les citations de l’article ?", "En général, reformulez-les en indiquant qui parle. Ne citez mot pour mot que si la formulation exacte fait elle-même l’actualité."),
     ],
     related=["article", "tldr-meaning", "check-ai-summaries"]),
]

PAGES += [
dict(key="email", kind="k1", lang="fr", path="/fr/resumer/email/", emoji="\U0001F4E7",
     title="Comment résumer un e-mail ou un long fil de discussion",
     desc="Résumer un long e-mail ou un fil confus : dégager décisions, actions, responsables et échéances, puis rédiger un récapitulatif court que l’on lira vraiment.",
     h1="Comment résumer un e-mail ou un fil d’e-mails",
     intro="Les longs e-mails et les fils en « répondre à tous » cachent les rares éléments qui comptent : ce qui a été décidé, ce que vous devez faire et pour quand. Un bon résumé d’e-mail fait ressortir exactement cela, dans un format lisible en dix secondes.",
     body="""<h2>Ce que le lecteur attend d’un résumé d’e-mail</h2>
<p>Que vous rattrapiez un fil pour vous-même ou que vous le transfériez à un collègue qui n’était pas en copie, les questions sont presque toujours les mêmes :</p>
<ul>
<li><b>De quoi s’agit-il ?</b> Une ligne de contexte.</li>
<li><b>Qu’a-t-on décidé ?</b> Accords, validations, refus.</li>
<li><b>Qu’est-ce qui reste en suspens ?</b> Les questions encore sans réponse.</li>
<li><b>Qui doit faire quoi, et pour quand ?</b> Les actions, avec responsables et échéances.</li>
</ul>
<h2>Comment résumer un long fil</h2>
<ol class="checks">
<li><b>Lisez du message le plus ancien au plus récent.</b> Les fils s’affichent souvent du plus récent au plus ancien, mais les décisions se construisent dans le temps.</li>
<li><b>Repérez les changements de position.</b> Si l’échéance est passée de vendredi à lundi, seule la dernière valeur compte, mais signalez qu’elle a changé.</li>
<li><b>Relevez les actions</b> au fil de la lecture, avec le nom de la personne qui s’y est engagée.</li>
<li><b>Ignorez les formules de politesse,</b> les signatures, le texte cité en double et les réponses du type « merci ! ».</li>
<li><b>Rédigez le récapitulatif</b> selon la structure ci-dessous.</li>
</ol>
<h2>Un format de récapitulatif efficace</h2>
<div class="table-scroll"><table>
<tr><th>Rubrique</th><th>Contenu</th></tr>
<tr><td>Contexte</td><td>Une phrase : le sujet et pourquoi il compte maintenant</td></tr>
<tr><td>Décisions</td><td>Liste à puces de ce qui a été convenu</td></tr>
<tr><td>Actions</td><td>Tâche – responsable – échéance</td></tr>
<tr><td>Questions ouvertes</td><td>Ce qui attend encore une réponse, et de qui</td></tr>
</table></div>
<p>Placez l’élément le plus important en premier. Si vous résumez pour un responsable, commencez par la décision qu’il doit prendre.</p>
<div class="example"><b>Exemple</b><p><i>Original (fil inventé, condensé) :</i> « Peut-on décaler l’atelier client au 14 ? / Le 14 me va mais la salle est réservée, on le fait en visio ? / La visio, c’est parfait, j’envoie une nouvelle invitation. / Merci de partager aussi les slides mises à jour d’ici jeudi pour que le service juridique les relise. »</p><p><i>Résumé :</i> L’atelier client a lieu en visio le 14 ; Sam envoie la nouvelle invitation, et les slides mises à jour sont attendues jeudi pour relecture juridique.</p></div>
<h2>Mettre un résumé en tête de vos propres e-mails</h2>
<p>Si vous écrivez de longs e-mails, aidez vos lecteurs en commençant par un résumé de deux lignes, parfois intitulé <b>TL;DR</b> ou « En bref ». Énoncez d’abord la demande ou la conclusion, puis les détails en dessous. Voir <a href="/fr/guides/tldr-signification/">ce que signifie TL;DR et comment l’utiliser</a>.</p>
<h2>Erreurs fréquentes</h2>
<ul>
<li>Rapporter une décision prise au début puis annulée ensuite.</li>
<li>Des actions sans responsable nommé : elles ont tendance à ne jamais être faites.</li>
<li>Inclure des informations confidentielles en transférant un résumé à un groupe plus large.</li>
<li>Faire un résumé aussi long que le fil.</li>
</ul>
<h2>Un mot sur la confidentialité</h2>
<p>Avant de coller des e-mails professionnels dans un outil en ligne ou une appli d’IA, vérifiez la politique de votre organisation concernant le partage d’informations internes ou clients. Retirez si possible les noms, adresses et données sensibles.</p>
<h2>Résumer pour quelqu’un qui découvre le fil</h2>
<p>Quand vous transférez un long fil à un collègue qui n’était pas en copie, n’écrivez pas simplement « voir ci-dessous ». Ajoutez trois ou quatre lignes au-dessus des messages transférés : pourquoi vous l’impliquez, ce qui a déjà été décidé et ce que vous attendez précisément de lui. Ce petit résumé lui évite souvent de lire quarante messages et de rouvrir des décisions déjà prises.</p>
<h2>Utiliser une appli</h2>
<p>Pour les longues newsletters ou les messages que vous avez le droit de traiter, collez le texte dans Text Summary sur votre iPhone ou iPad pour obtenir un Summary, un Highlight et des Keywords, puis copiez le résultat dans votre réponse ou vos notes. Vérifiez toujours les noms, dates et engagements dans l’e-mail original avant d’agir.</p>""",
     faq=[
        ("Quelle longueur pour le résumé d’un e-mail ?", "Assez court pour être lu sans défiler : en général deux à six lignes ou quelques puces."),
        ("Que mettre en premier dans un récapitulatif d’e-mails ?", "La décision ou la demande qui compte le plus pour le lecteur, suivie des actions avec responsables et échéances."),
        ("Peut-on coller des e-mails professionnels dans un outil d’IA ?", "Cela dépend des règles de votre employeur. Consultez d’abord la politique interne et retirez les informations personnelles ou confidentielles."),
     ],
     related=["meeting-notes", "professionals", "tldr-meaning"]),

dict(key="meeting-notes", kind="k1", lang="fr", path="/fr/resumer/notes-de-reunion/", emoji="\U0001F5D2️",
     title="Comment résumer des notes de réunion (avec modèle)",
     desc="Transformez des notes de réunion en compte rendu clair : décisions, actions, responsables, échéances et questions ouvertes, avec un modèle simple à réutiliser.",
     h1="Comment résumer des notes de réunion",
     intro="Les notes de réunion sont souvent un fouillis de demi-phrases, d’apartés et de décisions enfouies au milieu. Un bon compte rendu les transforme en un document court qui dit à chacun ce qui a été convenu et ce qui se passe ensuite.",
     body="""<h2>À quoi sert un compte rendu de réunion</h2>
<p>Personne n’a besoin d’une transcription. Les participants veulent la confirmation de ce qu’ils ont accepté ; les absents veulent savoir ce qui a changé et s’ils ont de nouvelles tâches. Votre résumé doit se lire en moins d’une minute et renvoyer chacun au travail sans ambiguïté.</p>
<h2>Un modèle réutilisable</h2>
<ol class="checks">
<li><b>Réunion :</b> intitulé, date, participants.</li>
<li><b>Objet :</b> une phrase sur la raison de la réunion.</li>
<li><b>Décisions clés :</b> chacune en une phrase claire.</li>
<li><b>Actions :</b> tâche, responsable, échéance.</li>
<li><b>Questions ouvertes / points en attente :</b> sujets abordés mais non tranchés.</li>
<li><b>Prochaine réunion :</b> date et points reportés à l’ordre du jour.</li>
</ol>
<h2>Passer des notes brutes au résumé</h2>
<p><b>Faites-le vite.</b> Rédigez le résumé dans les heures qui suivent, tant que vous vous rappelez ce que signifient vos abréviations.</p>
<p><b>Triez, ne racontez pas.</b> Parcourez vos notes en pensant à trois surligneurs : décisions, actions et questions ouvertes. Tout le reste (le déroulé de la discussion, qui a parlé en premier) peut généralement disparaître.</p>
<p><b>Rendez les décisions explicites.</b> Les réunions se terminent souvent sur un consensus flou. Formulez-le de façon concrète (« Nous lançons le pilote avec deux équipes en mars ») pour que quiconque n’est pas d’accord puisse le dire tout de suite.</p>
<p><b>Chaque action a un seul responsable.</b> « Le marketing se penche dessus » n’est pas une action. « Priya rédige le brief d’ici le 10 mai » en est une.</p>
<div class="example"><b>Exemple</b><p><i>Notes originales (inventées) :</i> « budget – dépassement T3 sur déplacements, env. 12 % / validé : gel des déplacements hors clients jusqu’à sept. / Leo met à jour la politique / Ana demande pour conf. en août – pas tranché / prochain point dans 2 sem. »</p><p><i>Résumé :</i> Après un dépassement d’environ 12 % au T3, les déplacements hors clients sont gelés jusqu’en septembre ; Leo met à jour la politique de déplacement, et la demande pour la conférence d’août sera tranchée au point prévu dans deux semaines.</p></div>
<h2>Longueur et format</h2>
<p>La plupart des comptes rendus tiennent sur <b>une demi-page</b>. Les puces valent mieux que les paragraphes, car chacun cherche son propre nom. Mettez en gras le nom des responsables dans les actions. Envoyez le résumé à tous les participants et à toute personne concernée par les décisions.</p>
<h2>Erreurs fréquentes</h2>
<ul>
<li>Détailler la discussion mais laisser les décisions implicites.</li>
<li>Attribuer des tâches à des groupes plutôt qu’à des personnes.</li>
<li>Oublier les échéances, ou écrire « au plus vite ».</li>
<li>Inclure des remarques sensibles qui devaient rester dans la salle.</li>
<li>L’envoyer plusieurs jours après, quand plus personne ne se souvient du contexte.</li>
</ul>
<h2>Résumer des transcriptions</h2>
<p>Si votre outil de visioconférence produit une transcription, les mêmes règles s’appliquent, avec plus de bruit. Cherchez des expressions comme « on est d’accord », « on part sur », « tu peux », « d’ici vendredi » ou « prochaine étape » pour trouver vite les décisions et les actions. Vérifiez les règles de votre organisation avant de confier une transcription à un service externe.</p>
<h2>Utiliser une appli</h2>
<p>Si vous tapez vos notes sur votre téléphone ou disposez d’une transcription que vous avez le droit d’utiliser, collez-la dans Text Summary pour obtenir rapidement un Summary, un Highlight avec le résultat principal et quelques Keywords. Ajoutez ensuite vous-même les actions et les responsables : cela demande un jugement humain et doit être confirmé avec les personnes concernées. Vos résultats restent datés dans Summary Records, ce qui permet de retrouver facilement les réunions précédentes.</p>""",
     faq=[
        ("Quelle différence entre un procès-verbal et un compte rendu de réunion ?", "Le procès-verbal est un document officiel, parfois obligatoire, qui peut consigner propositions et votes. Le compte rendu est un récapitulatif plus court et informel, centré sur les décisions et les actions."),
        ("Qui doit rédiger le compte rendu ?", "Idéalement une personne désignée avant le début de la réunion, pour qu’elle prenne des notes en pensant déjà au résumé."),
        ("Faut-il citer tous ceux qui ont pris la parole ?", "En général non. Listez les participants une fois, et ne nommez quelqu’un que s’il porte une action ou a pris une décision."),
     ],
     related=["email", "report", "professionals"]),

dict(key="report", kind="k1", lang="fr", path="/fr/resumer/rapport/", emoji="\U0001F4CA",
     title="Comment résumer un rapport et rédiger une note de synthèse",
     desc="Résumer un rapport professionnel ou technique et rédiger une synthèse : constats d’abord, chiffres clés, recommandations et ce dont les décideurs ont besoin.",
     h1="Comment résumer un rapport",
     intro="Les rapports sont écrits pour des lecteurs qui n’ont pas le temps de les lire. Que vous résumiez le rapport de quelqu’un d’autre ou rédigiez la synthèse (executive summary) du vôtre, l’objectif est le même : donner d’abord aux décideurs les constats et les recommandations.",
     body="""<h2>Deux situations</h2>
<p><b>Résumer un rapport que vous avez reçu</b>, par exemple une étude sectorielle ou l’analyse d’un cabinet de conseil, consiste à en extraire ce qui compte pour votre équipe. <b>Rédiger la synthèse de votre propre rapport</b> consiste à produire une vue d’ensemble autonome sur laquelle on pourrait agir sans lire le reste. Les techniques se recoupent, mais la seconde doit se suffire à elle-même.</p>
<h2>Trouvez vite l’essentiel</h2>
<ol>
<li><b>Lisez d’abord la synthèse existante, la conclusion et les recommandations</b> : elles montrent où va le rapport.</li>
<li><b>Vérifiez l’objet et le périmètre</b> dans l’introduction : à quelle question répond le rapport, pour qui et sur quelle période ?</li>
<li><b>Parcourez les titres, graphiques et tableaux</b> pour repérer les résultats clés.</li>
<li><b>Lisez rapidement la méthodologie</b> pour savoir quel poids accorder aux constats.</li>
</ol>
<h2>Ce que contient une note de synthèse</h2>
<ol class="checks">
<li><b>Objet :</b> la question ou le problème traité par le rapport.</li>
<li><b>Constats clés :</b> trois à cinq, chacun en une phrase, avec les chiffres les plus importants.</li>
<li><b>Conclusions :</b> ce que signifient ces constats.</li>
<li><b>Recommandations :</b> ce qu’il faut faire, par qui, et avec quels moyens.</li>
<li><b>Risques ou limites :</b> tout ce qui pourrait changer la conclusion.</li>
</ol>
<p>Commencez par la réponse. Les décideurs veulent connaître l’essentiel dès le premier paragraphe, pas après le contexte.</p>
<h2>Longueur</h2>
<p>Une note de synthèse tient couramment sur <b>une page ou moins</b>, souvent environ 5 à 10 % du rapport complet. Le résumé d’un rapport externe pour votre équipe peut être encore plus court : un paragraphe et quelques puces avec les références de pages.</p>
<div class="example"><b>Exemple</b><p><i>Original (extrait de rapport inventé) :</i> « Les demandes au support client ont augmenté de 34 % sur un an, principalement en raison de questions de facturation après le lancement du nouveau format de facture en mars. Le délai moyen de première réponse est passé de 4 à 9 heures. Un pilote consistant à placer un lien vers la FAQ facturation directement dans les factures a réduit les demandes liées à la facturation d’environ un cinquième en six semaines. »</p><p><i>Résumé :</i> Les demandes au support ont augmenté de 34 %, surtout sur la facturation après le changement de factures en mars, et le délai de réponse a plus que doublé ; un lien vers la FAQ dans les factures a réduit ces demandes d’environ un cinquième lors d’un pilote de six semaines, ce qui justifie d’envisager un déploiement complet.</p></div>
<h2>Présenter les chiffres</h2>
<ul>
<li>Recopiez les chiffres exactement, avec leurs unités et leurs périodes.</li>
<li>Arrondissez de façon cohérente, et écrivez « environ » quand vous arrondissez.</li>
<li>Préférez une comparaison parlante (« a doublé », « +34 % sur un an ») à une liste de chiffres bruts.</li>
<li>Conservez les réserves du rapport : estimations, petits échantillons et projections doivent être signalés comme tels.</li>
</ul>
<h2>Erreurs fréquentes</h2>
<ul>
<li>Rédiger une introduction au lieu d’un résumé : le contexte n’est pas un constat.</li>
<li>Ajouter des informations absentes du rapport.</li>
<li>Reléguer la recommandation à la fin.</li>
<li>Employer un jargon que le lecteur visé ne connaît pas.</li>
</ul>
<h2>Résumer un rapport pour votre équipe</h2>
<p>Quand le rapport vient de l’extérieur, ajoutez une ligne sur sa pertinence : ce qu’il implique pour les projets ou les décisions de votre équipe. Indiquez l’éditeur, la date et les références de pages pour que vos collègues puissent vérifier les détails eux-mêmes.</p>
<h2>Utiliser une appli pour un premier passage</h2>
<p>Pour les longs rapports que vous avez le droit de soumettre à un outil, coller les sections une à une dans Text Summary vous donne rapidement un Summary, un Highlight et des Keywords pour chaque partie, ce qui aide à voir la structure d’ensemble avant d’écrire. Ne l’utilisez que comme brouillon : vérifiez chaque chiffre dans le rapport et ajoutez vous-même les recommandations et le contexte dont vos lecteurs ont besoin.</p>""",
     faq=[
        ("Une note de synthèse est-elle la même chose qu’une introduction ?", "Non. L’introduction présente le rapport ; la synthèse le condense en entier, constats et recommandations compris."),
        ("Quand rédiger la note de synthèse ?", "En dernier, une fois le rapport terminé, pour qu’elle reflète les constats définitifs."),
        ("Une note de synthèse doit-elle contenir des graphiques ?", "Généralement non, mais un chiffre clé simple peut aider si la synthèse dépasse une page."),
     ],
     related=["professionals", "meeting-notes", "how-long-should-a-summary-be"]),

dict(key="lecture-notes", kind="k1", lang="fr", path="/fr/resumer/notes-de-cours/", emoji="\U0001F393",
     title="Comment résumer ses notes de cours pour bien réviser",
     desc="Résumer ses notes de cours en fiches de révision : quand le faire, quoi garder, comment ajouter questions et mots-clés, et comment réviser efficacement.",
     h1="Comment résumer ses notes de cours",
     intro="Des notes de cours brutes servent rarement un mois plus tard. Les résumer peu après le cours transforme des points épars en un ensemble compact d’idées à partir duquel on peut vraiment réviser.",
     body="""<h2>Pourquoi résumer ses notes fonctionne</h2>
<p>Réécrire ses notes sous forme condensée oblige à décider ce qui compte et comment les idées s’articulent. C’est justement cet effort qui est utile : c’est une forme de traitement actif qui aide généralement à mieux retenir que la simple relecture de pages surlignées. Un résumé vous donne aussi un document court à revoir avant les examens, au lieu de cinquante pages de notes.</p>
<h2>Quand résumer</h2>
<p>Idéalement <b>dans les 24 heures</b> qui suivent le cours, tant que vous pouvez encore combler les trous de mémoire. Un court résumé après chaque cours est bien plus facile que de résumer tout un semestre la semaine précédant l’examen.</p>
<h2>Étape par étape</h2>
<ol class="checks">
<li><b>Comblez d’abord les manques.</b> Complétez les points à moitié notés grâce aux diapositives, au manuel ou aux notes d’un camarade.</li>
<li><b>Trouvez la question centrale du cours.</b> Qu’est-ce que le sujet du jour cherchait à expliquer ? Écrivez-le en haut.</li>
<li><b>Regroupez les points sous trois à cinq titres.</b> Un cours peut s’éparpiller ; votre résumé, non.</li>
<li><b>Gardez à l’identique les définitions, exemples clés et formules</b> : c’est ce que les examens évaluent.</li>
<li><b>Coupez</b> les répétitions, les blagues, les annonces administratives et ce que vous maîtrisez déjà.</li>
<li><b>Ajoutez des questions.</b> Transformez chaque titre en une question à laquelle vous pourriez répondre de mémoire.</li>
<li><b>Listez les mots-clés</b> en bas pour une révision rapide.</li>
</ol>
<h2>Des formats qui fonctionnent bien</h2>
<div class="table-scroll"><table>
<tr><th>Format</th><th>Idéal pour</th></tr>
<tr><td>Page façon Cornell (indices, notes, résumé)</td><td>La plupart des matières ; auto-évaluation intégrée</td></tr>
<tr><td>Plan à puces</td><td>Cours structurés et riches en faits</td></tr>
<tr><td>Carte conceptuelle</td><td>Sujets où les relations comptent</td></tr>
<tr><td>Résumé d’un paragraphe + mots-clés</td><td>Révision hebdomadaire rapide</td></tr>
</table></div>
<p>Plus de détails dans <a href="/fr/guides/methodes-de-prise-de-notes/">méthodes de prise de notes</a>.</p>
<div class="example"><b>Exemple</b><p><i>Notes originales (inventées) :</i> « offre/demande – prix ↑ → demande ↓ (la plupart des biens) / exceptions ? luxe ? / élasticité = à quel point la demande réagit / inélastique ex. alimentation de base, médicaments / élastique ex. repas au restaurant / prof : question probable sur l’élasticité à l’exam »</p><p><i>Résumé :</i> La demande baisse généralement quand les prix augmentent, et l’élasticité mesure l’intensité de cette réaction : les biens essentiels comme l’alimentation de base et les médicaments sont inélastiques, tandis que les dépenses facultatives comme les repas au restaurant sont élastiques.</p></div>
<h2>Erreurs fréquentes</h2>
<ul>
<li>Recopier ses notes au propre sans les condenser.</li>
<li>Abandonner les définitions au profit d’impressions générales.</li>
<li>Ne jamais s’auto-évaluer : un résumé qu’on se contente de relire est bien moins efficace.</li>
<li>Attendre la semaine des examens.</li>
</ul>
<h2>Faire de vos résumés un outil de révision</h2>
<p>Un résumé n’aide que si vous l’utilisez. Une fois par semaine, cachez votre résumé et essayez d’expliquer chaque titre à voix haute ou sur une feuille blanche, puis vérifiez ce qui vous a échappé. Avant les examens, réunissez les résumés hebdomadaires en une vue d’ensemble par thème et notez les liens entre les thèmes. Répartir ces courtes révisions sur plusieurs semaines fonctionne généralement bien mieux que de tout relire à la fin, et vous montre tôt quels cours revoir.</p>
<h2>Travailler avec des enregistrements</h2>
<p>Si les cours sont enregistrés, servez-vous de l’enregistrement pour combler les manques et vérifier les définitions plutôt que pour tout transcrire. Notez l’horodatage des passages à revoir.</p>
<h2>Utiliser une appli</h2>
<p>Si vous tapez vos notes, les coller dans Text Summary vous donne un Summary, un Highlight avec l’idée principale du cours et une liste de Keywords : un bon point de départ pour des fiches de révision. Vos résultats restent datés dans Summary Records, vous retrouvez donc le résumé de chaque semaine. Vérifiez que les définitions et formules sont toujours exactes, et ajoutez vos propres questions : c’est en faisant cette partie vous-même que vous apprenez.</p>""",
     faq=[
        ("Quelle longueur pour le résumé d’un cours ?", "Environ une page ou moins par cours. S’il dépasse la moitié de vos notes d’origine, continuez à condenser."),
        ("Faut-il résumer les diapositives ou mes propres notes ?", "Les deux : les diapositives pour l’exactitude, vos notes pour ce que l’enseignant a souligné ou expliqué à l’oral."),
        ("Est-ce utile de résumer si j’ai déjà les diapositives ?", "Oui. Les diapositives sont le plan de l’enseignant ; résumer vous oblige à comprendre et relier les idées vous-même."),
     ],
     related=["note-taking-methods", "students", "how-to-find-keywords"]),

dict(key="terms-and-conditions", kind="k1", lang="fr", path="/fr/resumer/conditions-generales/", emoji="\U0001F4DC",
     title="Comment lire et résumer des conditions générales (CGU)",
     desc="Lire et résumer des CGU, CGV ou une politique de confidentialité : quelles sections vérifier d’abord et quoi noter. Conseils généraux, pas juridiques.",
     h1="Comment lire et résumer des conditions générales",
     intro="Rares sont ceux qui lisent des conditions d’utilisation en entier, mais un résumé ciblé des passages qui vous concernent ne prend que quelques minutes. Voici des conseils de lecture généraux pour vous aider à comprendre un document, pas un avis juridique.",
     body="""<h2>Important : ceci n’est pas un conseil juridique</h2>
<p>Un résumé de conditions générales, que vous l’écriviez vous-même ou qu’un outil le produise, n’est qu’une aide à la lecture. C’est le texte complet qui s’applique, et les lois diffèrent d’un pays à l’autre. Pour les contrats aux conséquences financières ou juridiques réelles (bail, contrat de travail, prêt), lisez le document en entier et adressez-vous à un professionnel qualifié si quelque chose n’est pas clair.</p>
<h2>Où regarder en premier</h2>
<p>Les conditions d’utilisation reprennent souvent les mêmes intitulés de sections. Utilisez la fonction de recherche de votre navigateur pour y accéder directement :</p>
<div class="table-scroll"><table>
<tr><th>Section</th><th>Ce qu’il faut noter</th></tr>
<tr><td>Paiement, renouvellement, résiliation</td><td>Mode de facturation, renouvellement automatique ou non, comment et quand résilier, remboursements</td></tr>
<tr><td>Données et confidentialité</td><td>Ce qui est collecté, à quoi cela sert, si c’est partagé ou vendu, comment le supprimer</td></tr>
<tr><td>Vos contenus</td><td>Les droits que vous accordez sur ce que vous publiez</td></tr>
<tr><td>Modification des conditions</td><td>Si elles peuvent changer sans préavis et comment vous êtes informé</td></tr>
<tr><td>Résiliation du compte</td><td>Quand votre compte peut être fermé, ce que deviennent vos données</td></tr>
<tr><td>Litiges</td><td>Où et comment les désaccords sont traités</td></tr>
</table></div>
<h2>Une méthode pour résumer</h2>
<ol class="checks">
<li>Notez la date et la version du document : les conditions changent.</li>
<li>Lisez les sections ci-dessus et écrivez une ligne pour chacune, en langage simple.</li>
<li>Cherchez des mots comme <i>automatiquement, frais, tiers, partager, conserver, renoncer, résilier</i>.</li>
<li>Signalez tout ce qui vous surprend ou que vous n’auriez pas attendu.</li>
<li>Listez les questions auxquelles le texte ne vous a pas permis de répondre.</li>
</ol>
<div class="example"><b>Exemple</b><p><i>Original (clause inventée) :</i> « Votre abonnement est renouvelé automatiquement à la fin de chaque période de facturation, sauf résiliation au moins 24 heures avant la fin de la période. La résiliation prend effet à la fin de la période en cours, et les sommes déjà versées ne sont pas remboursables, sauf lorsque la loi l’exige. »</p><p><i>Résumé :</i> L’abonnement se renouvelle automatiquement sauf résiliation au moins un jour avant la fin de la période ; résilier empêche le renouvellement suivant mais ne rembourse pas la période en cours, sauf obligation légale.</p></div>
<h2>Conseils pour un langage simple</h2>
<ul>
<li>Traduisez les longues phrases juridiques en « vous pouvez / vous ne pouvez pas / ils peuvent / ils vont ».</li>
<li>Gardez les conditions : « sauf », « à l’exception de » et « au moins 24 heures » changent complètement le sens.</li>
<li>Ne faites pas disparaître les exceptions en résumant : ce sont souvent les éléments les plus importants.</li>
<li>Citez la formulation exacte de tout ce sur quoi vous pourriez devoir vous appuyer plus tard.</li>
</ul>
<h2>Erreurs fréquentes</h2>
<ul>
<li>Se fier à un résumé plutôt qu’au texte complet quand les enjeux sont importants.</li>
<li>Ne pas voir que les conditions renvoient à une politique de confidentialité ou à une grille tarifaire distincte.</li>
<li>Résumer une version obsolète.</li>
</ul>
<h2>Comparer deux services</h2>
<p>Si vous hésitez entre plusieurs applis ou services, résumez les mêmes sections pour chacun dans un petit tableau : prix et renouvellement, résiliation, partage des données et suppression du compte. Les différences sautent aux yeux quand les résumés sont côte à côte, et vous ne revenez au texte complet que pour les points décisifs.</p>
<h2>Utiliser une appli</h2>
<p>Coller une longue section dans Text Summary peut vous donner un Summary, un Highlight et des Keywords pour vous orienter avant une lecture attentive. Les résumés par IA peuvent omettre des exceptions et des conditions, qui sont souvent l’essentiel dans un texte juridique : confirmez toujours tout détail important dans la formulation originale.</p>""",
     faq=[
        ("Puis-je me fier à un résumé de conditions générales ?", "Seulement pour vous orienter. C’est le texte complet qui s’applique ; pour un engagement important, lisez-le en entier ou demandez un avis professionnel."),
        ("Quelle partie des conditions compte le plus ?", "Pour la plupart des gens : paiement et résiliation, données et confidentialité, et les droits que vous cédez sur vos contenus."),
        ("Comment suivre les modifications des conditions ?", "Gardez une copie ou notez la date et la version au moment où vous acceptez, et lisez les avis de mise à jour quand ils arrivent."),
     ],
     related=["check-ai-summaries", "professionals", "how-to-find-keywords"]),
]

# ---------------------------------------------------------------- k2: pour qui
PAGES += [
dict(key="students", kind="k2", lang="fr", path="/fr/pour-qui/etudiants/", emoji="\U0001F392",
     title="Résumer pour les étudiants : réviser vite, retenir mieux",
     desc="Comment les élèves et étudiants utilisent le résumé pour lire plus vite, mieux réviser et rédiger : techniques, conseils d’examen et usage responsable de l’IA.",
     h1="Le résumé pour les étudiants",
     intro="Savoir résumer est l’une des compétences les plus utiles pour étudier : cela aide à venir à bout des listes de lecture, à préparer les examens et à mieux rédiger. Voici comment bien s’en servir, avec ou sans IA.",
     body="""<h2>Là où le résumé aide le plus</h2>
<ul>
<li><b>Listes de lecture :</b> un court résumé après chaque article ou chapitre vous évite de tout relire pour vous en souvenir.</li>
<li><b>Révisions :</b> condenser les notes d’un semestre en quelques pages montre ce que vous savez et ce qui vous manque.</li>
<li><b>Dissertations et recherches :</b> résumer vos sources facilite énormément la comparaison des auteurs et la construction d’un argument.</li>
<li><b>Travail de groupe :</b> un résumé partagé met rapidement tout le monde au même niveau.</li>
</ul>
<h2>Résumer pour apprendre, pas seulement pour raccourcir</h2>
<p>L’apprentissage vient de l’effort : décider ce qui compte et le dire avec vos mots. Quelques habitudes rendent cet effort payant :</p>
<ol class="checks">
<li><b>Fermez d’abord le livre.</b> Après une section, écrivez ce dont vous vous souvenez, puis vérifiez et corrigez.</li>
<li><b>Écrivez avec vos mots.</b> Si vous n’arrivez pas à reformuler une idée, c’est probablement que vous ne l’avez pas encore comprise.</li>
<li><b>Ajoutez des questions.</b> Transformez chaque idée principale en question et testez-vous plus tard.</li>
<li><b>Gardez les définitions et formules exactes :</b> ce sont les détails que les examens récompensent.</li>
<li><b>Révisez régulièrement.</b> De courtes révisions étalées sur des jours et des semaines valent mieux qu’une seule longue séance.</li>
</ol>
<h2>Le résumé selon les matières</h2>
<div class="table-scroll"><table>
<tr><th>Matière</th><th>Centrez votre résumé sur</th></tr>
<tr><td>Sciences</td><td>Définitions, processus, causes et effets, formules</td></tr>
<tr><td>Histoire et sciences sociales</td><td>Événements, causes, conséquences, arguments et dates clés</td></tr>
<tr><td>Littérature</td><td>Intrigue, évolution des personnages, thèmes, citations clés avec pages</td></tr>
<tr><td>Langues</td><td>Idées principales, nouveau vocabulaire, expressions utiles</td></tr>
</table></div>
<div class="example"><b>Exemple</b><p><i>Original (passage de manuel inventé) :</i> « La photosynthèse a lieu principalement dans les feuilles des plantes. Grâce à l’énergie de la lumière du soleil, les chloroplastes transforment le dioxyde de carbone de l’air et l’eau du sol en glucose, que la plante utilise pour son énergie et sa croissance. De l’oxygène est libéré comme sous-produit. »</p><p><i>Résumé :</i> Lors de la photosynthèse, les plantes utilisent la lumière du soleil pour transformer le dioxyde de carbone et l’eau en glucose, source d’énergie, en libérant de l’oxygène.</p></div>
<h2>Utiliser les résumés par IA de façon responsable</h2>
<p>Les outils d’IA peuvent vous faire gagner du temps, mais ils comportent de vrais risques pour les étudiants :</p>
<ul>
<li><b>Exactitude :</b> les résumés par IA peuvent manquer des nuances, fusionner des idées ou se tromper sur des faits. Vérifiez tout ce qui est important dans la source.</li>
<li><b>Intégrité académique :</b> rendre un résumé écrit par une IA comme votre propre travail peut enfreindre le règlement de votre établissement. Lisez les consignes de votre cours et demandez en cas de doute.</li>
<li><b>Citation :</b> citez la source originale que vous avez résumée, pas l’outil. Certains établissements demandent aussi de déclarer l’usage de l’IA.</li>
<li><b>Apprentissage :</b> si l’IA fait tout le travail de résumé, vous sautez l’étape qui vous fait retenir.</li>
</ul>
<p>Un bon compromis : rédigez d’abord votre propre résumé, puis comparez-le à celui d’une IA pour voir ce qui vous a échappé, ou utilisez un résumé par IA pour choisir quelles lectures approfondir.</p>
<h2>La place de Text Summary</h2>
<p>Sur iPhone ou iPad, collez un texte à lire ou vos notes tapées dans Text Summary et touchez « Summarize text ». Le résultat vous donne un paragraphe de Summary, un Highlight avec l’idée principale et quelques Keywords : un moyen rapide de vérifier votre compréhension ou de préparer des fiches de révision. Les résultats restent datés dans Summary Records, vous retrouvez donc facilement les résumés de tout un semestre. Pour obtenir rapidement les phrases clés sans l’appli, essayez le <a href="/fr/resumer-un-texte/">résumeur en ligne</a> gratuit.</p>""",
     faq=[
        ("Utiliser un résumeur, est-ce tricher ?", "S’en servir pour comprendre un texte est généralement acceptable ; rendre son résultat comme votre propre travail ne l’est souvent pas. Ce sont les règles de votre établissement qui tranchent : consultez-les."),
        ("Comment citer un texte que j’ai résumé ?", "Citez l’auteur et l’œuvre originale selon les normes demandées, exactement comme pour une paraphrase."),
        ("Quelle est la meilleure façon de réviser à partir de résumés ?", "Testez-vous avec des questions tirées de vos résumés plutôt que de simplement les relire, et étalez les révisions sur plusieurs jours."),
        ("Quelle longueur pour mes fiches de résumé ?", "Assez courtes pour être revues rapidement : environ une page par cours ou par chapitre est un bon objectif."),
     ],
     related=["lecture-notes", "summarize-without-plagiarism", "note-taking-methods"]),

dict(key="researchers", kind="k2", lang="fr", path="/fr/pour-qui/chercheurs/", emoji="\U0001F9EA",
     title="Le résumé pour les chercheurs : un état de l’art plus simple",
     desc="Comment les chercheurs utilisent le résumé pour trier les articles, construire un état de l’art et organiser leurs notes, et où l’IA aide ou échoue.",
     h1="Le résumé pour les chercheurs",
     intro="Faire de la recherche, c’est lire bien plus qu’on ne peut retenir. Une habitude de résumé régulière transforme ces lectures en une ressource consultable et réutilisable pour vos états de l’art, projets et articles.",
     body="""<h2>Des résumés à trois niveaux</h2>
<p>Tous les articles ne méritent pas le même effort. Beaucoup de chercheurs travaillent par couches :</p>
<div class="table-scroll"><table>
<tr><th>Étape</th><th>Résumé</th><th>Objectif</th></tr>
<tr><td>Tri</td><td>Une ou deux phrases</td><td>Décider si un article est pertinent</td></tr>
<tr><td>Notes de lecture</td><td>Résumé structuré, 100 à 200 mots</td><td>Saisir question, méthode, résultats, limites</td></tr>
<tr><td>Synthèse</td><td>Résumés thématiques transversaux</td><td>Comparer les résultats, repérer les lacunes, construire un argument</td></tr>
</table></div>
<h2>Une fiche structurée pour chaque article</h2>
<ol class="checks">
<li>Référence complète et identifiant stable, comme un DOI.</li>
<li>Question ou objectif de recherche.</li>
<li>Protocole, échantillon et contexte.</li>
<li>Résultats principaux, avec les chiffres clés recopiés exactement.</li>
<li>Conclusions des auteurs.</li>
<li>Limites : celles qu’ils signalent et celles que vous voyez.</li>
<li>Lien avec votre projet, en une ligne.</li>
<li>Mots-clés ou tags pour retrouver la fiche plus tard.</li>
</ol>
<p>Les deux derniers points sont ceux que l’on saute le plus souvent, et que l’on regrette le plus souvent d’avoir sautés. Voir <a href="/fr/resumer/article-scientifique/">comment résumer un article scientifique</a> pour une méthode complète.</p>
<h2>Des résumés à la synthèse</h2>
<p>Un état de l’art n’est pas une liste de résumés. Une fois que vous avez des notes sur de nombreux articles, regroupez-les par thème, méthode ou résultat et rédigez un résumé par groupe : où les études concordent, où elles divergent, et pourquoi elles pourraient différer (échantillon, mesures, contexte). Vos résumés individuels sont la matière première ; la synthèse est votre contribution.</p>
<div class="example"><b>Exemple</b><p><i>Original (résultats inventés de trois études) :</i> « L’étude A a montré qu’une appli de lecture améliorait le vocabulaire d’enfants de 9 ans sur 8 semaines. L’étude B n’a trouvé aucune différence chez des enfants de 12 ans sur 4 semaines. L’étude C, menée auprès d’adultes, n’a constaté de progrès que chez les participants utilisant l’appli chaque jour. »</p><p><i>Résumé de synthèse :</i> Les résultats sur les applis de lecture sont contrastés : les progrès apparaissent chez les plus jeunes, avec une utilisation plus longue ou une pratique quotidienne, ce qui suggère que l’âge et l’exposition comptent peut-être plus que l’appli elle-même.</p></div>
<h2>Où les résumés par IA aident, et où ils échouent</h2>
<p><b>Utiles :</b> trier de longues listes de résultats de recherche, saisir l’essentiel d’un article hors de votre domaine, produire un premier jet de note que vous corrigez ensuite, extraire des mots-clés pour l’indexation.</p>
<p><b>Risqués :</b> rapporter des chiffres exacts, distinguer résultats et spéculation, restituer les réserves méthodologiques, et tout ce où une nuance subtile change le sens. Les résumés par IA peuvent aussi affirmer avec assurance des choses que l’article ne dit pas. Ne citez jamais un article sur la seule base d’un résumé.</p>
<p>Vérifiez les règles de votre établissement, de votre financeur et des revues visées concernant l’IA, et ne collez jamais de données non publiées, confidentielles ou relatives à des participants dans des outils externes.</p>
<h2>Garder des résumés faciles à retrouver</h2>
<p>Un résumé introuvable est un travail perdu. Stockez chaque note avec sa référence, idéalement dans un gestionnaire de références ou un système de notes unique et consultable, et utilisez des tags cohérents pour les thèmes, méthodes et populations. Ajoutez la date de lecture et précisez si vous avez lu l’article en entier ou seulement trié. Quand vous revenez sur un sujet des mois plus tard, ces métadonnées vous disent aussitôt quels résumés sont fiables et lesquels demandent de rouvrir l’article.</p>
<h2>La place de Text Summary</h2>
<p>Pour un premier passage rapide sur téléphone ou tablette, collez un abstract, une discussion ou vos propres notes dans Text Summary. Vous obtenez un Summary, un Highlight avec le point central et des Keywords qui peuvent devenir des tags dans votre gestionnaire de références. Summary Records conserve chaque résultat avec sa date. Considérez-les comme des aides au tri et vérifiez tout dans l’article avant de l’intégrer à vos écrits.</p>""",
     faq=[
        ("Quel niveau de détail pour mes notes de lecture ?", "Assez pour ne pas avoir à rouvrir l’article afin d’en citer correctement le résultat principal : en général 100 à 200 mots selon une structure fixe."),
        ("Les résumés par IA peuvent-ils remplacer la lecture de l’article ?", "Pas pour ce que vous citez ou sur quoi vous vous appuyez. Ils ne servent qu’au tri et à l’orientation."),
        ("Comment organiser mes résumés pour un état de l’art ?", "Attribuez à chacun des tags de thèmes et de méthodes, puis regroupez-les pour comparer les résultats plutôt que de décrire les articles un par un."),
     ],
     related=["research-paper", "how-to-write-an-abstract", "check-ai-summaries"]),

dict(key="professionals", kind="k2", lang="fr", path="/fr/pour-qui/professionnels/", emoji="\U0001F4BC",
     title="Résumer au travail : rapports, e-mails et réunions",
     desc="Comment les professionnels gagnent du temps grâce au résumé : briefer un manager, récapituler une réunion, digérer un rapport et écrire des e-mails lus.",
     h1="Le résumé pour les professionnels",
     intro="Au travail, la personne capable de dire clairement ce qui compte fait gagner du temps à tout le monde. Le résumé vous aide à digérer plus vite rapports et fils de discussion, et rend vos propres points d’étape et e-mails bien plus faciles à exploiter pour les autres.",
     body="""<h2>Là où le résumé est rentable au travail</h2>
<ul>
<li><b>Informer sa hiérarchie :</b> managers et clients veulent l’essentiel d’abord. Un résumé de trois lignes décide souvent si votre document plus long sera lu.</li>
<li><b>Réunions :</b> un récapitulatif clair des décisions et des actions évite de refaire des réunions. Voir <a href="/fr/resumer/notes-de-reunion/">résumer des notes de réunion</a>.</li>
<li><b>E-mails :</b> résumer un long fil pour un collègue qui vient d’arriver lui fait gagner une demi-heure. Voir <a href="/fr/resumer/email/">résumer des e-mails</a>.</li>
<li><b>Rapports et études :</b> transformer un rapport sectoriel de 40 pages en une demi-page que votre équipe lira.</li>
<li><b>Passation :</b> un résumé de l’état d’avancement d’un projet est le document le plus précieux à laisser avant de partir en congé.</li>
</ul>
<h2>Commencez par l’essentiel</h2>
<p>De nombreux guides de rédaction professionnelle recommandent de placer la conclusion ou la demande en premier, ce qu’on appelle parfois BLUF, « bottom line up front ». Comparez :</p>
<div class="table-scroll"><table>
<tr><th>Noyé</th><th>L’essentiel d’abord</th></tr>
<tr><td>« À la suite de notre analyse des données du T2 pour l’ensemble des régions, et après plusieurs échanges avec les responsables commerciaux, nous avons relevé un certain nombre de tendances… »</td><td>« Recommandation : transférer 15 % du budget événementiel vers les campagnes en ligne. Les données du T2 montrent que les prospects en ligne ont converti deux fois plus souvent, pour un coût moindre. »</td></tr>
</table></div>
<h2>Une structure rapide pour tout résumé professionnel</h2>
<ol class="checks">
<li><b>L’essentiel :</b> la conclusion, la décision attendue ou la demande.</li>
<li><b>Pourquoi :</b> deux ou trois faits clés qui l’appuient.</li>
<li><b>La suite :</b> actions, responsables, dates.</li>
<li><b>Pour en savoir plus :</b> lien ou pièce jointe pour le détail.</li>
</ol>
<div class="example"><b>Exemple</b><p><i>Original (point d’étape inventé) :</i> « Cette semaine, nous avons terminé les tests du nouveau parcours de paiement sur Android et relevé deux petits problèmes d’affichage, tous deux corrigés. Les tests iOS ont commencé mercredi et sont à peu près à moitié faits. Le prestataire de paiement a confirmé que son environnement de test sera en maintenance lundi ; nous avons donc décalé la dernière série de tests à mardi. »</p><p><i>Résumé :</i> Le paiement est dans les temps : les tests Android sont terminés et corrigés, iOS est à mi-parcours, et la dernière série de tests passe de lundi à mardi à cause de la maintenance du prestataire.</p></div>
<h2>Conseils pour des résumés que l’on lit</h2>
<ul>
<li>Écrivez pour un lecteur. Que doit-il décider ou faire ?</li>
<li>Donnez des chiffres avec leur contexte (« +12 % par rapport au trimestre précédent »), pas des chiffres bruts.</li>
<li>Supprimez le jargon que votre lecteur ne partage pas.</li>
<li>Tenez sur un écran.</li>
</ul>
<h2>Les résumés par IA au travail</h2>
<p>L’IA peut vous fournir rapidement un premier jet de résumé, mais vous restez responsable de ce que vous envoyez. Vérifiez chiffres, noms et engagements dans la source, et respectez la politique de votre organisation sur les documents qui peuvent être collés dans des outils externes : les données clients, personnelles et confidentielles ne le peuvent souvent pas.</p>
<h2>Le résumé dans les présentations</h2>
<p>Le même principe vaut pour les slides. Ouvrez sur une diapositive qui énonce la conclusion et la recommandation, puis servez-vous des suivantes comme preuves. Si un dirigeant n’a que cinq minutes, cette première diapositive est toute votre présentation : assurez-vous qu’elle se suffit à elle-même, et terminez par un bref récapitulatif des décisions et des prochaines étapes.</p>
<h2>La place de Text Summary</h2>
<p>Quand vous avez un long article, une partie de rapport ou une newsletter à lire entre deux réunions, collez-le dans Text Summary sur votre iPhone ou iPad. Le Summary, le Highlight et les Keywords vous donnent l’essentiel en quelques secondes, le bouton de lecture à voix haute vous permet d’écouter en déplacement, et Summary Records conserve les résultats avec leur date. Reformulez le résultat avec vos mots avant de le partager.</p>""",
     faq=[
        ("Que signifie BLUF ?", "Bottom line up front, « l’essentiel d’abord » : commencez par la conclusion, la recommandation ou la demande, puis donnez les détails."),
        ("Quelle longueur pour un résumé destiné à mon manager ?", "Idéalement lisible en moins d’une minute : quelques lignes ou puces, avec un lien vers le document complet."),
        ("Puis-je coller des documents de l’entreprise dans des outils d’IA ?", "Seulement si la politique de votre organisation l’autorise. En cas de doute, demandez, et retirez les informations confidentielles."),
     ],
     related=["report", "email", "meeting-notes"]),

dict(key="writers", kind="k2", lang="fr", path="/fr/pour-qui/auteurs/", emoji="\U0001F58B️",
     title="Le résumé pour les auteurs : synopsis, pitch, 4e de couverture",
     desc="Comment auteurs et blogueurs utilisent le résumé : pitch en une ligne, synopsis, quatrième de couverture, meta description, notes de recherche et relecture.",
     h1="Le résumé pour les auteurs",
     intro="Les auteurs résument sans cesse : pour pitcher une histoire, condenser leurs recherches, écrire une quatrième de couverture ou une meta description, ou vérifier qu’un brouillon dit bien ce qu’il veut dire. Chaque usage demande un type de résumé légèrement différent.",
     body="""<h2>Les résumés dont les auteurs ont besoin</h2>
<div class="table-scroll"><table>
<tr><th>Type</th><th>Longueur habituelle</th><th>Objectif</th></tr>
<tr><td>Logline ou pitch en une ligne</td><td>Une phrase</td><td>Dire de quoi parle l’œuvre et pourquoi elle intéresse</td></tr>
<tr><td>Synopsis</td><td>Souvent une à deux pages pour un roman, mais suivez les consignes de chaque agent ou éditeur</td><td>Montrer toute l’histoire, fin comprise</td></tr>
<tr><td>Quatrième de couverture</td><td>Environ 100 à 200 mots</td><td>Accrocher le lecteur sans dévoiler la fin</td></tr>
<tr><td>Chapô d’article</td><td>Une ou deux phrases</td><td>Dire au lecteur ce que l’article va lui apporter</td></tr>
<tr><td>Meta description</td><td>Environ 150 à 160 caractères</td><td>Résumer une page web dans les résultats de recherche</td></tr>
</table></div>
<p>Notez la différence entre synopsis et quatrième de couverture : le synopsis révèle tout, y compris la fin ; la quatrième de couverture vend la prémisse et garde le dénouement secret.</p>
<h2>Résumez votre propre brouillon</h2>
<p>L’un des meilleurs tests de relecture consiste à écrire un court résumé de votre brouillon <b>sans le regarder</b>. Si vous peinez, le texte n’a peut-être pas encore de centre clair. Comparez ensuite le résumé au brouillon : chaque partie doit servir l’idée que vous venez de noter. Celles qui ne le font pas sont candidates à la coupe.</p>
<p>Autre test utile : passez votre brouillon dans un résumeur et regardez ce qui en ressort. Si le Highlight ou les phrases clés ne correspondent pas à ce que vous pensez être le sujet de votre texte, vos lecteurs risquent eux aussi de passer à côté.</p>
<h2>Le résumé pour la documentation</h2>
<ol class="checks">
<li>Résumez chaque source avec vos mots au fil de la lecture, avec la référence complète.</li>
<li>Signalez clairement les citations exactes pour ne jamais les confondre plus tard avec votre paraphrase.</li>
<li>Notez les numéros de page ou les URL et la date de consultation.</li>
<li>Écrivez une ligne sur la place de la source dans votre texte.</li>
</ol>
<p>Séparer citations et résumés dès le départ est le moyen le plus simple d’éviter le plagiat involontaire. Voir <a href="/fr/guides/resumer-sans-plagier/">résumer sans plagier</a>.</p>
<div class="example"><b>Exemple</b><p><i>Original (prémisse inventée) :</i> « Après la mort de son grand-père, une ingénieure du son hérite de sa collection de vieilles bandes magnétiques et découvre que l’une d’elles a enregistré une conversation sur l’incendie qui a détruit le moulin de la ville cinquante ans plus tôt, un incendie que tout le monde croyait accidentel. »</p><p><i>Pitch en une ligne :</i> Une ingénieure du son trouve, dans la collection de son grand-père disparu, une bande laissant penser que le célèbre incendie du moulin de sa ville n’avait rien d’un accident.</p></div>
<h2>Conseils pour des résumés serrés</h2>
<ul>
<li>Employez des noms concrets et des verbes actifs ; coupez d’abord les adjectifs.</li>
<li>Nommez le conflit ou la question centrale.</li>
<li>Pour un pitch, dites ce qui est en jeu.</li>
<li>Comptez : utilisez un <a href="/fr/compteur-de-mots/">compteur de mots et de caractères</a> quand la limite est stricte.</li>
</ul>
<h2>Résumer des entretiens et des sources</h2>
<p>Après un entretien, rédigez un court résumé tant que c’est frais : les trois choses les plus importantes que la personne a dites, les faits à vérifier et les meilleures citations directes avec leur horodatage. Indiquez clairement quelles lignes sont des citations et lesquelles sont votre paraphrase. Cela accélère la rédaction et vous protège d’une citation déformée plus tard.</p>
<h2>La place de Text Summary</h2>
<p>Collez un brouillon, la transcription d’un entretien ou des notes de recherche dans Text Summary sur iPhone ou iPad pour voir un Summary, un Highlight et des Keywords. Le Highlight permet de vérifier facilement si votre idée principale ressort, et les Keywords peuvent suggérer des tags ou des termes de recherche. Utilisez l’appli comme un miroir, pas comme un prête-plume : votre pitch et votre quatrième de couverture doivent toujours vous ressembler.</p>""",
     faq=[
        ("Quelle différence entre un synopsis et une quatrième de couverture ?", "Le synopsis résume toute l’histoire, fin comprise, en général pour des agents ou des éditeurs. La quatrième de couverture est un texte promotionnel qui accroche le lecteur sans rien dévoiler."),
        ("Quelle longueur pour une meta description ?", "Les moteurs de recherche affichent généralement environ 150 à 160 caractères : visez un résumé complet dans cette fourchette."),
        ("En quoi le résumé aide-t-il à réviser un texte ?", "Si vous ne parvenez pas à résumer votre brouillon en une ou deux phrases, son propos manque peut-être de clarté ; les parties qui ne servent pas ce résumé peuvent souvent disparaître."),
     ],
     related=["tldr-meaning", "summary-vs-paraphrase", "how-to-find-keywords"]),

dict(key="teachers", kind="k2", lang="fr", path="/fr/pour-qui/enseignants/", emoji="\U0001F34E",
     title="Enseigner le résumé : activités et conseils pour les profs",
     desc="Comment enseigner le résumé : activités en classe, grille d’évaluation simple, étayages selon le niveau, et comment parler des résumeurs par IA aux élèves.",
     h1="Le résumé pour les enseignants",
     intro="Résumer est une compétence centrale de lecture et d’écriture, souvent plus difficile pour les élèves qu’on ne le pense. Ces idées vous aident à l’enseigner pas à pas et à parler honnêtement des résumeurs par IA avec vos élèves.",
     body="""<h2>Pourquoi les élèves peinent à résumer</h2>
<p>Les élèves recopient souvent des phrases, gardent tous les détails, ajoutent leur avis ou passent complètement à côté de l’idée principale. Derrière ces erreurs se cachent deux compétences : <b>identifier ce qui compte</b> et <b>le reformuler avec d’autres mots</b>. Les travailler séparément aide.</p>
<h2>Activités en classe</h2>
<ol class="checks">
<li><b>Le gros titre :</b> les élèves écrivent un titre de huit mots maximum pour un paragraphe. Cela les oblige à trouver l’idée principale.</li>
<li><b>Le résumé qui rétrécit :</b> résumer un texte en 50 mots, puis 25, puis 10. Discutez de ce qui a été coupé à chaque étape.</li>
<li><b>Garder, couper, fusionner :</b> donnez un paragraphe et faites classer chaque phrase comme essentielle, secondaire ou supprimable.</li>
<li><b>Qui-Voulait-Mais-Alors-Finalement :</b> une trame classique pour les récits qui guide les plus jeunes à travers personnage, but, problème, solution et dénouement.</li>
<li><b>Texte caché :</b> les élèves lisent, ferment le livre, écrivent ce dont ils se souviennent, puis vérifient et corrigent.</li>
<li><b>Comparer des résumés :</b> montrez deux ou trois résumés du même texte et laissez les élèves juger lequel est le meilleur et pourquoi.</li>
</ol>
<h2>Une grille d’évaluation simple</h2>
<div class="table-scroll"><table>
<tr><th>Critère</th><th>Résumé réussi</th></tr>
<tr><td>Idée principale</td><td>Énonce le point central avec exactitude, dès le début</td></tr>
<tr><td>Idées essentielles</td><td>Contient les points importants, pas les détails secondaires</td></tr>
<tr><td>Reformulation</td><td>Paraphrasé ; toute citation est signalée et référencée</td></tr>
<tr><td>Neutralité</td><td>Pas d’avis personnel ; idées attribuées à l’auteur</td></tr>
<tr><td>Concision</td><td>Respecte la longueur demandée, sans répétition</td></tr>
</table></div>
<div class="example"><b>Exemple</b><p><i>Original (texte de classe inventé) :</i> « Les abeilles sont importantes pour de nombreuses cultures. En allant de fleur en fleur pour butiner le nectar, elles transportent le pollen dont les plantes ont besoin pour produire des fruits et des graines. Quand le nombre d’abeilles diminue, les agriculteurs peuvent avoir de moins bonnes récoltes. »</p><p><i>Modèle de résumé d’élève :</i> Les abeilles aident les cultures en transportant le pollen d’une fleur à l’autre, donc moins d’abeilles peut signifier de moins bonnes récoltes.</p></div>
<h2>Parler des résumeurs par IA</h2>
<p>Vos élèves croiseront des résumeurs par IA, qu’ils soient autorisés en classe ou non. Quelques pistes de discussion utiles :</p>
<ul>
<li><b>Rendez la règle explicite</b> pour chaque tâche : autorisé, autorisé à condition de le déclarer, ou interdit.</li>
<li><b>Analysez ensemble un résultat d’IA.</b> Faites comparer un résumé par IA à la source pour repérer ce qui manque, est déformé ou ajouté. Cela développe exactement le jugement qu’exige un résumé.</li>
<li><b>Évaluez la démarche</b> autant que le produit : annotations, brouillons et réflexions montrent la compréhension.</li>
<li><b>Parlez de la citation :</b> l’auteur original reste toujours la source, quel que soit l’outil utilisé.</li>
</ul>
<h2>Différencier</h2>
<p>Pour les plus jeunes ou les lecteurs moins assurés, proposez des débuts de phrases (« Le texte parle surtout de… », « L’auteur explique que… ») et des textes plus courts et bien structurés. Pour les élèves avancés, utilisez des textes argumentatifs avec contre-arguments, ou demandez des résumés d’une longueur imposée.</p>
<h2>Faire un retour sur les résumés</h2>
<p>Un retour ciblé fonctionne mieux que de relever chaque erreur. Demandez aux élèves de souligner leur phrase d’idée principale et vérifiez-la d’abord ; si elle est fausse, le reste le sera aussi. Surlignez ensuite les formules recopiées et les opinions qui se sont glissées. Faire réécrire un résumé à partir de vos remarques apprend davantage que d’en faire écrire plusieurs nouveaux.</p>
<h2>La place de Text Summary</h2>
<p>Sur iPhone ou iPad, Text Summary produit un Summary, un Highlight et des Keywords à partir de n’importe quel texte collé. Ce résultat en trois parties peut servir de support en classe : le Highlight correspond-il à l’idée principale trouvée par vos élèves ? Les Keywords sont-ils les bons ? Utilisé pour comparer et discuter, il soutient la compétence au lieu de la remplacer. Respectez les règles de votre établissement sur l’usage des outils d’IA par les élèves.</p>""",
     faq=[
        ("À quel âge les élèves peuvent-ils apprendre à résumer ?", "Le simple fait de raconter à nouveau commence tôt ; le résumé structuré de textes documentaires s’enseigne souvent en fin d’école primaire et s’affine au collège et au lycée."),
        ("Comment éviter que les élèves recopient des phrases ?", "Faites-leur écrire le résumé texte caché, puis vérifier l’exactitude ensuite."),
        ("Faut-il autoriser les résumeurs par IA ?", "Cela dépend de la politique de votre établissement et de vos objectifs d’apprentissage. Être explicite pour chaque tâche est plus efficace qu’une règle générale."),
     ],
     related=["how-to-write-a-summary", "check-ai-summaries", "students"]),
]

PAGES += [
dict(key="language-learners", kind="k2", lang="fr", path="/fr/pour-qui/apprenants-en-langues/", emoji="\U0001F30D",
     title="Le résumé pour apprendre une langue : lire et écrire mieux",
     desc="Comment les apprenants en langues utilisent le résumé pour lire des textes plus longs, enrichir leur vocabulaire et écrire en anglais, avec conseils par niveau.",
     h1="Le résumé pour les apprenants en langues",
     intro="Résumer est un exercice redoutablement efficace quand on apprend une langue : il réunit compréhension écrite, vocabulaire et expression écrite en une seule tâche. C’est aussi un type d’épreuve courant dans de nombreux examens de langue.",
     body="""<h2>Pourquoi le résumé aide à apprendre</h2>
<ul>
<li><b>Compréhension :</b> on ne peut pas résumer ce qu’on n’a pas compris ; le résumé montre donc honnêtement où sont les lacunes.</li>
<li><b>Vocabulaire :</b> reformuler des idées oblige à employer des synonymes et de nouvelles structures.</li>
<li><b>Expression écrite :</b> un résumé est un exercice d’écriture court et ciblé, avec un modèle clair : le texte original.</li>
<li><b>Examens :</b> de nombreux examens de langue et concours d’entrée à l’université comportent un résumé ou une tâche combinant lecture et écriture.</li>
</ul>
<h2>Une méthode pour les apprenants</h2>
<ol class="checks">
<li><b>Choisissez le bon texte.</b> Un peu au-dessus de votre niveau, assez court pour être lu deux fois.</li>
<li><b>Première lecture : le sens global.</b> Sans dictionnaire. De quoi parle le texte ?</li>
<li><b>Deuxième lecture : les détails.</b> Ne cherchez que les mots nécessaires pour comprendre les idées principales.</li>
<li><b>Trouvez l’idée principale</b> et écrivez-la en une phrase simple.</li>
<li><b>Rédigez le résumé</b> texte fermé, avec des phrases dont vous êtes sûr.</li>
<li><b>Comparez et corrigez.</b> Vérifiez le sens avec le texte et la grammaire avec un enseignant, un partenaire ou un ouvrage de référence.</li>
<li><b>Tenez une liste de vocabulaire</b> des nouveaux mots et expressions que vous avez employés.</li>
</ol>
<h2>Expressions utiles pour résumer en anglais</h2>
<div class="table-scroll"><table>
<tr><th>Objectif</th><th>Expressions</th></tr>
<tr><td>Présenter le texte</td><td>The article / text is about… ; In this essay, the author…</td></tr>
<tr><td>Rapporter des idées</td><td>The author argues / explains / suggests / points out that…</td></tr>
<tr><td>Ajouter un point</td><td>She also notes that… ; In addition, …</td></tr>
<tr><td>Opposer</td><td>However, … ; On the other hand, …</td></tr>
<tr><td>Conclure</td><td>The author concludes that… ; Overall, the text shows…</td></tr>
</table></div>
<div class="example"><b>Exemple</b><p><i>Original (texte inventé) :</i> « Beaucoup pensent qu’apprendre une langue à l’âge adulte est presque impossible. En réalité, les adultes apprennent souvent la grammaire et le vocabulaire plus vite que les enfants au début, car ils peuvent utiliser des stratégies et étudier de façon volontaire. Les enfants ont surtout un avantage pour la prononciation sur le long terme. »</p><p><i>Résumé :</i> Le texte explique que les adultes peuvent bien apprendre une langue et progressent souvent plus vite que les enfants au début, même si les enfants acquièrent en général une meilleure prononciation à long terme.</p></div>
<h2>Conseils par niveau</h2>
<p><b>Débutant :</b> résumez des textes très courts en deux ou trois phrases simples. Reprendre quelques mots du texte est acceptable à ce stade.</p>
<p><b>Intermédiaire :</b> essayez de reformuler la plupart des idées, utilisez des mots de liaison et respectez une limite de mots.</p>
<p><b>Avancé :</b> résumez avec exactitude des textes argumentatifs, avec des verbes introducteurs neutres et sans avis personnel.</p>
<h2>Erreurs fréquentes des apprenants</h2>
<ul>
<li>Traduire mot à mot dans sa tête au lieu de penser au sens.</li>
<li>Recopier de longues expressions parce qu’elles sonnent juste, ce qui masque ce que vous avez vraiment compris.</li>
<li>Ajouter des opinions avec « I think », qui n’ont pas leur place dans un résumé.</li>
<li>Oublier les mots de liaison, si bien que le résumé ressemble à une liste.</li>
<li>Écrire trop : choisissez les idées principales, puis arrêtez-vous et vérifiez votre grammaire.</li>
</ul>
<h2>Utiliser une appli pour vérifier</h2>
<p>L’interface de l’appli Text Summary est en anglais. Après avoir écrit votre propre résumé en anglais, vous pouvez coller le texte anglais original dans l’appli et comparer votre version avec son Summary, son Highlight et ses Keywords. Avez-vous trouvé la même idée principale ? Les Keywords contiennent-ils des mots que vous devriez apprendre ? Le bouton de lecture à voix haute vous permet aussi d’écouter le résumé, ce qui aide pour la compréhension orale et la prononciation. Faites d’abord votre propre résumé : c’est là que l’apprentissage a lieu.</p>""",
     faq=[
        ("Faut-il résumer dans ma langue maternelle ou en anglais ?", "Pour pratiquer, écrivez dans la langue que vous apprenez. Résumer un texte anglais en français peut aider à vérifier la compréhension, mais c’est une autre compétence."),
        ("Puis-je reprendre des mots de l’original ?", "Au niveau débutant, un peu de reprise est acceptable. En progressant, essayez de reformuler en ne gardant que les termes clés sans synonyme simple."),
        ("À quelle fréquence pratiquer le résumé ?", "Un court résumé plusieurs fois par semaine développe la compétence plus vite qu’une seule longue séance."),
     ],
     related=["summary-vs-paraphrase", "how-to-write-a-summary", "how-to-find-keywords"]),
]

# ---------------------------------------------------------------- k3: guides
PAGES += [
dict(key="how-to-write-a-summary", kind="k3", lang="fr", path="/fr/guides/comment-faire-un-resume/", emoji="\U0001F9ED",
     title="Comment faire un résumé : 7 étapes et un exemple",
     desc="Comment faire un résumé en sept étapes claires : trouver l’idée principale, repérer les points clés, reformuler avec vos mots et vérifier. Exemple et erreurs.",
     h1="Comment faire un résumé",
     intro="Un résumé reformule, de façon brève et fidèle, l’idée principale et les points clés d’un texte avec vos propres mots. La méthode ci-dessous fonctionne pour presque tout, de l’article de presse au chapitre de manuel.",
     body="""<h2>Ce qui fait un bon résumé</h2>
<p>Un bon résumé est <b>fidèle</b> (il ne change pas le sens), <b>complet</b> (il couvre l’idée principale et les principaux arguments), <b>concis</b> (sans exemples, répétitions ni détails secondaires), <b>neutre</b> (sans opinion personnelle) et rédigé avec <b>vos propres mots</b>. Il doit être compréhensible pour quelqu’un qui n’a pas lu l’original.</p>
<h2>Sept étapes</h2>
<ol class="checks">
<li><b>Connaissez votre objectif et votre limite.</b> À qui s’adresse le résumé, et quelle longueur peut-il avoir ?</li>
<li><b>Lisez le texte en entier une fois</b> pour le comprendre dans son ensemble. Ne prenez pas encore de notes.</li>
<li><b>Trouvez l’idée principale.</b> Demandez-vous : quelle est la seule chose que l’auteur veut me faire comprendre ? Écrivez-la en une phrase.</li>
<li><b>Repérez les points clés.</b> Relisez et marquez les idées qui soutiennent l’idée principale, généralement une par partie ou groupe de paragraphes.</li>
<li><b>Écrivez sans regarder.</b> Fermez le texte et écrivez l’idée principale suivie des points clés, avec vos mots. Cela évite de recopier.</li>
<li><b>Retravaillez longueur et fluidité.</b> Supprimez le non-essentiel, regroupez les points liés et ajoutez des mots de liaison.</li>
<li><b>Vérifiez avec la source.</b> Chaque affirmation est-elle exacte ? Avez-vous ajouté quelque chose qui n’y est pas ? Les formules exactes sont-elles entre guillemets et référencées ?</li>
</ol>
<h2>Comment commencer un résumé</h2>
<p>Pour un résumé scolaire ou formel, une phrase d’ouverture courante nomme l’auteur, le titre et l’idée principale :</p>
<ul>
<li>« Dans <i>Titre</i>, Auteur soutient que… »</li>
<li>« Dans son article <i>Titre</i> (année), Auteur explique comment… »</li>
<li>« Ce rapport d’Organisation constate que… »</li>
</ul>
<p>Pour des notes ou un résumé informel, commencez simplement par l’idée principale.</p>
<h2>Ce qu’il faut laisser de côté</h2>
<div class="table-scroll"><table>
<tr><th>À couper en général</th><th>Pourquoi</th></tr>
<tr><td>Exemples, histoires, anecdotes</td><td>Ils illustrent une idée ; gardez l’idée</td></tr>
<tr><td>Répétitions</td><td>L’auteur peut dire la même chose de plusieurs façons</td></tr>
<tr><td>Statistiques détaillées</td><td>Ne gardez que le chiffre qui porte le constat</td></tr>
<tr><td>Longues citations</td><td>Paraphrasez ; ne citez que ce qui ne peut être reformulé</td></tr>
<tr><td>Votre avis</td><td>Il a sa place dans une réponse ou une critique, pas dans un résumé</td></tr>
</table></div>
<div class="example"><b>Exemple</b><p><i>Original (passage inventé) :</i> « Les bibliothèques ne sont plus seulement des lieux où l’on emprunte des livres. Beaucoup prêtent désormais des outils, offrent un accès gratuit à Internet et proposent des ateliers sur tout, de la candidature à un emploi à la programmation. Pour les personnes sans ordinateur à la maison, la bibliothèque est parfois le seul endroit où remplir des formulaires en ligne ou chercher du travail. À mesure que les services passent en ligne, ces rôles deviennent plus importants, et non moins. »</p><p><i>Résumé :</i> Les bibliothèques ne se limitent plus au prêt de livres et offrent accès à Internet, ateliers et autres services, de plus en plus indispensables aux personnes sans ordinateur à mesure que les démarches passent en ligne.</p></div>
<h2>Erreurs fréquentes</h2>
<ul>
<li>Suivre le texte paragraphe par paragraphe et produire une copie raccourcie.</li>
<li>Changer quelques mots dans les phrases originales (trop proche de la source).</li>
<li>Manquer l’idée principale parce que le texte s’ouvre sur une anecdote.</li>
<li>Ajouter une interprétation, un jugement ou des informations extérieures.</li>
<li>Ignorer la limite de mots.</li>
</ul>
<h2>Des outils qui peuvent aider</h2>
<p>Un compteur de mots vous aide à respecter la limite, et notre <a href="/fr/resumer-un-texte/">résumeur en ligne</a> gratuit montre quelles phrases portent le plus d’information, une carte utile pour l’étape 4. Pour un nouveau premier jet par IA sur iPhone ou iPad, Text Summary renvoie un Summary, un Highlight et des Keywords ; comparez-le au vôtre et vérifiez-le avec la source. Si le résumé est destiné à un cours, respectez les règles de votre établissement sur les outils d’IA.</p>""",
     faq=[
        ("Comment trouver l’idée principale d’un texte ?", "Regardez le titre, l’introduction et la conclusion, et demandez-vous ce que chaque paragraphe soutient. Essayez de la formuler en une phrase."),
        ("Un résumé peut-il contenir des citations ?", "Une courte citation est acceptable si elle est essentielle et référencée, mais l’essentiel d’un résumé doit être rédigé avec vos mots."),
        ("Un résumé doit-il avoir une conclusion ?", "Il doit inclure la conclusion de l’auteur. Il n’a pas besoin d’un paragraphe de conclusion personnel."),
        ("Quel temps employer ?", "Le présent est l’usage pour rapporter ce que dit un texte : l’auteur soutient, l’étude montre."),
     ],
     related=["how-long-should-a-summary-be", "summary-vs-paraphrase", "summarize-without-plagiarism"]),

dict(key="summary-vs-paraphrase", kind="k3", lang="fr", path="/fr/guides/difference-resume-paraphrase/", emoji="\U0001F501",
     title="Différence entre résumé, paraphrase et citation (exemples)",
     desc="Résumé ou paraphrase : définition de chacun, longueur, quand les utiliser et comment les citer, avec des exemples côte à côte et un tableau comparatif rapide.",
     h1="Résumé ou paraphrase (et citation) : quelle différence ?",
     intro="Résumer, paraphraser et citer sont les trois façons d’utiliser les idées d’autrui dans vos écrits. Elles diffèrent par la longueur, la formulation et l’objectif, et toutes trois exigent une référence.",
     body="""<h2>La réponse courte</h2>
<p>Un <b>résumé</b> condense les idées principales d’un texte entier, ou d’une grande partie, en une version beaucoup plus courte et avec vos mots. Une <b>paraphrase</b> reformule un passage précis avec vos mots, à un niveau de détail comparable : elle est donc souvent à peu près aussi longue que l’original. Une <b>citation</b> reproduit les mots exacts entre guillemets.</p>
<h2>Comparaison côte à côte</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Résumé</th><th>Paraphrase</th><th>Citation</th></tr>
<tr><td>Porte sur</td><td>Les idées principales d’un texte ou d’une partie</td><td>Un passage ou une idée</td><td>Les mots exacts</td></tr>
<tr><td>Longueur</td><td>Bien plus court que l’original</td><td>À peu près la même longueur</td><td>Identique</td></tr>
<tr><td>Formulation</td><td>La vôtre</td><td>La vôtre</td><td>Celle de l’auteur, entre guillemets</td></tr>
<tr><td>Détail</td><td>Points principaux seulement</td><td>Toutes les idées du passage</td><td>Tout</td></tr>
<tr><td>Référence nécessaire ?</td><td>Oui</td><td>Oui</td><td>Oui, souvent avec le numéro de page</td></tr>
</table></div>
<h2>Le même passage de trois façons</h2>
<div class="example"><b>Exemple</b><p><i>Original (inventé) :</i> « Le télétravail a donné à de nombreux salariés plus de maîtrise sur leurs horaires, mais il a aussi brouillé la frontière entre travail et maison. Sans trajet pour marquer la fin de la journée, certains se surprennent à consulter leurs messages tard le soir, ce qui peut rendre le repos plus difficile. »</p><p><i>Résumé :</i> Le télétravail apporte de la souplesse mais peut rendre la déconnexion plus difficile.</p></div>
<p><b>Paraphrase :</b> Travailler depuis chez soi permet à beaucoup de choisir quand ils travaillent, mais peut aussi mêler vie professionnelle et vie privée. Faute de trajet de retour pour clore la journée, certains salariés continuent de lire leurs messages professionnels le soir et ont du mal à récupérer.</p>
<p><b>Citation :</b> L’auteur note que le télétravail « a aussi brouillé la frontière entre travail et maison ».</p>
<h2>Quand utiliser quoi</h2>
<ul>
<li><b>Résumez</b> quand vous avez besoin de l’essentiel d’une source : pour le contexte, un état de l’art ou pour comparer des auteurs.</li>
<li><b>Paraphrasez</b> quand une idée ou une explication précise compte et que vous voulez la détailler avec votre propre voix.</li>
<li><b>Citez</b> quand la formulation exacte importe : une définition, une formule frappante ou un passage que vous analysez.</li>
</ul>
<p>La plupart des écrits universitaires reposent surtout sur le résumé et la paraphrase, les citations étant employées avec parcimonie.</p>
<h2>Le « patchwriting », piège fréquent</h2>
<p>Remplacer quelques mots par des synonymes en gardant la structure de la phrase d’origine n’est pas une paraphrase. On parle parfois de <b>patchwriting</b> (ou de rapiéçage), et de nombreux établissements le considèrent comme du plagiat, même avec une référence. Une vraie paraphrase change à la fois les mots et la structure. Le moyen le plus sûr de l’éviter est de fermer la source, d’écrire à partir de ce que vous avez compris, puis de comparer votre version à l’original. Plus de détails dans <a href="/fr/guides/resumer-sans-plagier/">comment résumer sans plagier</a>.</p>
<h2>Faut-il citer les deux ?</h2>
<p>Oui. Résumer ou paraphraser change les mots, pas la propriété des idées. Citez l’auteur original selon les normes exigées par votre cours ou votre publication. Certaines normes, comme APA, recommandent d’indiquer la page pour une paraphrase quand c’est utile, et l’exigent pour une citation.</p>
<h2>La place des outils</h2>
<p>Text Summary sur iPhone et iPad est un outil de résumé, pas de paraphrase : il condense votre texte en un court Summary, un Highlight et des Keywords. Si vous utilisez un résultat d’IA dans votre travail, vérifiez-le avec la source, citez l’original et respectez les règles de votre établissement sur l’IA.</p>""",
     faq=[
        ("Une paraphrase est-elle plus courte que l’original ?", "Pas forcément. Une paraphrase garde toutes les idées du passage, elle est donc souvent à peu près de la même longueur. C’est le résumé qui est plus court."),
        ("Faut-il citer la source d’un résumé ?", "Oui. Chaque fois que vous utilisez les idées de quelqu’un d’autre, résumées, paraphrasées ou citées, il faut une référence."),
        ("Changer quelques mots suffit-il pour paraphraser ?", "Non. Remplacer des synonymes en gardant la structure, c’est du patchwriting, qui peut être considéré comme du plagiat."),
     ],
     related=["summarize-without-plagiarism", "how-to-write-a-summary", "essay"]),

dict(key="how-long-should-a-summary-be", kind="k3", lang="fr", path="/fr/guides/longueur-d-un-resume/", emoji="\U0001F4CF",
     title="Quelle longueur pour un résumé ? Nombre de mots et règles",
     desc="Quelle longueur pour un résumé ? Des repères par type de texte, du résumé en une phrase à la note de synthèse et à l’abstract, et comment raccourcir ou étoffer.",
     h1="Quelle longueur doit faire un résumé ?",
     intro="Il n’existe pas de longueur unique, mais il y a des repères fiables. La bonne longueur dépend du texte original, de votre objectif et surtout de la limite qu’on vous a donnée.",
     body="""<h2>Règle n° 1 : la limite imposée l’emporte toujours</h2>
<p>Si votre enseignant, éditeur, revue ou plateforme fixe une longueur, respectez-la. Tout ce qui suit sert de repère quand aucune limite n’est fixée.</p>
<h2>La règle générale</h2>
<p>Un repère courant veut qu’un résumé représente environ <b>10 à 25 % de l’original</b>. Les textes courts se situent plutôt dans le haut de la fourchette (impossible de résumer un paragraphe de 200 mots en 20 mots sans perdre de sens), tandis que les textes longs comme les livres ou les rapports peuvent être résumés dans une proportion bien plus faible.</p>
<h2>Longueurs habituelles par type</h2>
<div class="table-scroll"><table>
<tr><th>Type de résumé</th><th>Longueur habituelle</th></tr>
<tr><td>Résumé en une phrase ou TL;DR</td><td>15 à 40 mots</td></tr>
<tr><td>Résumé d’un article d’actualité</td><td>1 à 3 phrases</td></tr>
<tr><td>Résumé d’un article ou d’un essai</td><td>Un paragraphe, environ 100 à 250 mots</td></tr>
<tr><td>Fiche sur un article scientifique</td><td>100 à 200 mots</td></tr>
<tr><td>Abstract universitaire</td><td>Souvent 150 à 250 mots ; suivez la revue ou l’établissement</td></tr>
<tr><td>Résumé de chapitre</td><td>150 à 300 mots</td></tr>
<tr><td>Note de synthèse</td><td>Généralement une page ou moins, souvent environ 5 à 10 % du rapport</td></tr>
<tr><td>Compte rendu de réunion</td><td>Une demi-page de puces</td></tr>
</table></div>
<p>Utilisez notre <a href="/fr/compteur-de-mots/">compteur de mots</a> pour comparer votre résumé à l’original.</p>
<h2>L’objectif change la longueur</h2>
<ul>
<li><b>Décider s’il faut lire un texte :</b> une ou deux phrases.</li>
<li><b>Fiches de révision :</b> assez de détails pour répondre aux questions d’examen sans l’original.</li>
<li><b>Informer quelqu’un :</b> aussi court que possible tout en lui permettant d’agir.</li>
<li><b>État de l’art :</b> variable ; les études clés ont plus de place que les études périphériques.</li>
</ul>
<h2>Si votre résumé est trop long</h2>
<ol class="checks">
<li>Supprimez exemples et anecdotes.</li>
<li>Fusionnez les points qui disent des choses proches.</li>
<li>Coupez le contexte que le lecteur connaît déjà.</li>
<li>Remplacez les tournures par un seul mot (« en raison du fait que » devient « car »).</li>
<li>Retirez les précautions oratoires et le remplissage (« il est intéressant de noter que »).</li>
</ol>
<h2>S’il est trop court</h2>
<p>Vérifiez que vous avez inclus chaque argument majeur, la conclusion de l’auteur et toute nuance importante. Un résumé qui n’énonce que le sujet (« Cet article parle de politique climatique ») est une description, pas un résumé.</p>
<div class="example"><b>Exemple</b><p><i>Original (inventé, environ 70 mots) :</i> « Les réunions en marchant gagnent du terrain dans certaines entreprises. Au lieu de s’asseoir dans une salle de réunion, deux ou trois collègues discutent d’un sujet en marchant dehors. Leurs adeptes affirment qu’on s’y sent plus détendu, qu’on parle plus librement et que le mouvement aide à réfléchir. Le format convient moins aux grands groupes, aux réunions qui nécessitent écrans ou documents, ou aux collègues à mobilité réduite. »</p><p><i>Résumé (environ 30 mots) :</i> Les réunions en marchant peuvent rendre les petites discussions plus détendues et ouvertes, mais conviennent mal aux grands groupes, aux sujets nécessitant des documents ou aux collègues à mobilité réduite.</p></div>
<h2>La longueur en phrases</h2>
<p>Si vous raisonnez en phrases plutôt qu’en mots, un schéma utile consiste à écrire une phrase pour l’idée principale, une par argument clé et une pour la conclusion. Pour un article typique avec trois arguments clés, cela donne un résumé de cinq phrases, en général la bonne taille pour des notes, des e-mails et des devoirs courts. Si un argument demande deux phrases pour être clair, ce n’est pas grave ; évitez simplement d’ajouter des exemples pour remplir.</p>
<h2>Utiliser une appli</h2>
<p>Text Summary sur iPhone et iPad rédige un court paragraphe de Summary et un Highlight d’une ligne, ce qui vous donne deux longueurs à la fois : le Highlight sert de version en une phrase et le Summary de paragraphe. Si vous devez respecter un nombre de mots précis, retouchez le résultat, vérifiez-le avec un compteur et contrôlez le contenu avec l’original.</p>""",
     faq=[
        ("Combien de mots pour résumer un article de 1 000 mots ?", "En général environ 100 à 250 mots, sauf si une limite vous a été donnée."),
        ("Un résumé peut-il tenir en une phrase ?", "Oui. Un résumé en une phrase qui énonce l’idée principale et la raison clé est utile pour des notes, des e-mails et des TL;DR."),
        ("Un résumé dépasse-t-il parfois 25 % de l’original ?", "Parfois, pour des textes très courts ou très denses. S’il approche la moitié, vous êtes sans doute en train de paraphraser plutôt que de résumer."),
     ],
     related=["how-to-write-a-summary", "tldr-meaning", "how-to-write-an-abstract"]),

dict(key="extractive-vs-abstractive", kind="k3", lang="fr", path="/fr/guides/resume-extractif-ou-abstractif/", emoji="\U0001F916",
     title="Résumé extractif ou abstractif : les différences expliquées",
     desc="Résumé extractif ou abstractif, expliqué simplement : fonctionnement de chaque méthode d’IA, exemples, forces, faiblesses et quel type de résumeur utiliser.",
     h1="Résumé extractif ou abstractif",
     intro="Les résumeurs automatiques fonctionnent selon deux grandes approches : ils sélectionnent des phrases existantes du texte, ou ils en écrivent de nouvelles. Connaître la différence aide à choisir le bon outil et à repérer ses erreurs typiques.",
     body="""<h2>Le résumé extractif</h2>
<p>Un résumeur <b>extractif</b> sélectionne les phrases les plus importantes de l’original et les assemble, généralement dans leur ordre d’origine. Il n’écrit rien de nouveau. Les méthodes classiques notent les phrases selon des critères comme la fréquence de leurs mots dans le texte, leur position ou leur ressemblance avec les autres phrases, puis gardent les mieux classées.</p>
<p>Notre <a href="/fr/resumer-un-texte/">résumeur en ligne</a> gratuit est extractif : il classe les phrases selon les mots importants qu’elles contiennent et fonctionne entièrement dans votre navigateur.</p>
<h2>Le résumé abstractif</h2>
<p>Un résumeur <b>abstractif</b> génère un nouveau texte qui exprime les idées principales, à la manière d’une personne. Les résumeurs abstractifs modernes reposent sur de grands modèles de langage entraînés sur d’immenses quantités de texte. Ils peuvent fusionner des idées venant de différentes parties d’un document, reformuler et simplifier.</p>
<p>L’appli Text Summary pour iPhone et iPad est abstractive : son IA rédige un nouveau Summary avec d’autres mots et ajoute un Highlight et des Keywords.</p>
<h2>Comparaison</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Extractif</th><th>Abstractif</th></tr>
<tr><td>Résultat</td><td>Phrases originales, sélectionnées</td><td>Nouvelles phrases, générées</td></tr>
<tr><td>Formulation</td><td>Identique à la source</td><td>Reformulée</td></tr>
<tr><td>Lisibilité</td><td>Peut sembler hachée ou manquer de contexte</td><td>En général fluide et cohérente</td></tr>
<tr><td>Erreur typique</td><td>Manque les idées réparties sur plusieurs phrases ; renvois orphelins comme « cela »</td><td>Peut affirmer ce que la source ne dit pas, ou gommer des nuances</td></tr>
<tr><td>Traçabilité</td><td>Facile : chaque phrase figure dans la source</td><td>Plus difficile : nécessite une vérification avec la source</td></tr>
<tr><td>Calcul</td><td>Léger ; peut tourner dans un navigateur</td><td>Plus lourd ; utilise généralement de grands modèles d’IA</td></tr>
</table></div>
<div class="example"><b>Exemple</b><p><i>Original (inventé) :</i> « Le musée fermera pour travaux en janvier. Le chantier comprend une nouvelle toiture et une meilleure régulation climatique des salles. Pendant la fermeture, une partie de la collection voyagera dans des musées partenaires. Le musée prévoit de rouvrir au printemps suivant. »</p><p><i>Extractif :</i> « Le musée fermera pour travaux en janvier. Le musée prévoit de rouvrir au printemps suivant. »<br><i>Abstractif :</i> Le musée ferme de janvier au printemps suivant pour refaire sa toiture et améliorer la régulation climatique, et prête entre-temps une partie de sa collection à des musées partenaires.</p></div>
<h2>Lequel utiliser ?</h2>
<ul>
<li><b>Choisissez l’extractif</b> quand vous avez besoin d’une formulation exacte que vous pouvez citer et retrouver, quand le texte est bien structuré, ou quand la confidentialité compte et que vous voulez un traitement sur votre propre appareil.</li>
<li><b>Choisissez l’abstractif</b> quand vous voulez un paragraphe lisible, une idée clé unique ou le résumé d’un contenu peu structuré comme des notes ou des transcriptions.</li>
</ul>
<h2>Le problème des hallucinations</h2>
<p>Les systèmes abstractifs peuvent produire des affirmations fluides mais non étayées par la source, qu’on appelle souvent des <b>hallucinations</b>. Elles peuvent être minimes (un chiffre erroné, deux noms confondus) ou plus graves (une conclusion que l’auteur n’a jamais tirée). Les résumés extractifs évitent le contenu inventé mais peuvent tout de même induire en erreur en omettant le contexte. Dans tous les cas, vérifiez les détails importants dans l’original. Voir <a href="/fr/guides/verifier-un-resume-ia/">comment vérifier un résumé par IA</a>.</p>
<h2>Les approches hybrides</h2>
<p>De nombreux systèmes combinent les deux : ils repèrent d’abord les passages les plus pertinents, puis génèrent un résumé à partir d’eux. En tant que lecteur, vous pouvez faire de même à la main : utiliser les phrases clés pour localiser le cœur d’un texte, puis rédiger ou générer un résumé à partir de celui-ci.</p><p>Quelle que soit la méthode, c’est le texte original qui fait foi : les résumés vous aident à décider quoi lire attentivement, ils ne remplacent pas la lecture.</p>
""",
     faq=[
        ("Le résumé façon ChatGPT est-il extractif ou abstractif ?", "Les résumés produits par de grands modèles de langage sont abstractifs : ils génèrent un nouveau texte au lieu de recopier des phrases."),
        ("Quel type est le plus exact ?", "Le résumé extractif n’invente jamais de formulation mais peut omettre le contexte ; l’abstractif se lit mieux mais peut introduire des erreurs. Les deux doivent être vérifiés pour un usage important."),
        ("Un résumé extractif peut-il être du plagiat ?", "Ses phrases sont recopiées mot pour mot : si vous les utilisez dans votre propre travail, elles doivent être mises entre guillemets et référencées."),
     ],
     related=["check-ai-summaries", "tldr-meaning", "how-to-write-a-summary"]),

dict(key="how-to-find-keywords", kind="k3", lang="fr", path="/fr/guides/trouver-des-mots-cles/", emoji="\U0001F511",
     title="Comment trouver les mots-clés d’un texte : 6 méthodes",
     desc="Trouver les mots-clés d’un texte : six méthodes pratiques pour repérer les termes clés d’un article, d’un cours ou de notes, pour résumer, réviser ou chercher.",
     h1="Comment trouver les mots-clés d’un texte",
     intro="Les mots-clés sont les quelques termes qui portent les notions centrales d’un texte. Les repérer aide à résumer, réviser, classer des documents et chercher des sources liées.",
     body="""<h2>Qu’est-ce qu’un mot-clé ?</h2>
<p>Un mot-clé est un mot ou une courte expression qui désigne une notion, une entité ou un thème central du texte : « photosynthèse », « cible d’inflation », « télétravail ». Les bons mots-clés sont précis : « apprentissage » est trop large, « répétition espacée » dit vraiment de quoi parle le texte. Ce sont généralement des noms ou des groupes nominaux.</p>
<h2>Six méthodes</h2>
<ol class="checks">
<li><b>Regardez les endroits évidents.</b> Titres, intertitres, premier et dernier paragraphes, termes en gras ou en italique, légendes des figures. Les auteurs signalent l’importance par la structure.</li>
<li><b>Repérez les répétitions.</b> Les termes auxquels l’auteur revient sans cesse sont généralement centraux. Ignorez les mots courants comme « le », « gens » ou « important ».</li>
<li><b>Trouvez les termes définis.</b> Des tournures comme « se définit comme », « désigne » ou « appelé » signalent des notions que l’auteur juge essentielles.</li>
<li><b>Faites le test du résumé.</b> Écrivez un résumé en une phrase ; les noms que vous ne pouvez pas retirer sans perdre le sens sont vos mots-clés.</li>
<li><b>Cherchez les entités nommées.</b> Personnes, organisations, lieux, théories, méthodes et produits autour desquels tourne le texte.</li>
<li><b>Utilisez les mots-clés existants.</b> Les articles scientifiques listent souvent les mots-clés des auteurs sous l’abstract. Partez-en, mais vérifiez qu’ils correspondent à ce dont vous avez besoin.</li>
</ol>
<h2>Combien de mots-clés ?</h2>
<p>Pour la plupart des textes, <b>trois à huit</b> suffisent largement. Les revues scientifiques en demandent couramment quatre à six. Au-delà de dix, vous listez probablement des sujets mentionnés en passant.</p>
<div class="example"><b>Exemple</b><p><i>Original (inventé) :</i> « Les îlots de chaleur urbains se forment quand les villes remplacent la végétation par de l’asphalte et du béton, qui absorbent la chaleur le jour et la restituent la nuit. Les centres-villes peuvent ainsi rester nettement plus chauds que les zones rurales alentour. Planter des arbres d’alignement, créer des toitures végétalisées et utiliser des revêtements plus clairs comptent parmi les moyens les plus courants de réduire ce phénomène. »</p><p><i>Résumé :</i> Les villes restent plus chaudes que les campagnes parce que les surfaces dures stockent la chaleur, mais arbres, toitures végétalisées et revêtements clairs peuvent atténuer ce phénomène.<br><i>Mots-clés :</i> îlot de chaleur urbain, asphalte et béton, arbres d’alignement, toitures végétalisées, revêtements clairs.</p></div>
<h2>À quoi servent les mots-clés</h2>
<div class="table-scroll"><table>
<tr><th>Objectif</th><th>Apport des mots-clés</th></tr>
<tr><td>Résumer</td><td>Un résumé auquel manque un terme clé a probablement manqué une idée</td></tr>
<tr><td>Réviser</td><td>Chaque mot-clé devient une fiche ou une question d’auto-évaluation</td></tr>
<tr><td>Rechercher</td><td>Combinez mots-clés et synonymes pour interroger les bases de données</td></tr>
<tr><td>Organiser</td><td>Étiquetez notes, documents et références pour les retrouver</td></tr>
<tr><td>Écrire pour le web</td><td>Montre quels termes les lecteurs pourraient rechercher</td></tr>
</table></div>
<h2>Les mots-clés pour la recherche documentaire</h2>
<p>Quand vous utilisez des mots-clés pour trouver des sources, listez les synonymes et termes associés pour chaque notion (« télétravail », « travail à distance », « travail à domicile ») et combinez les notions avec AND, les variantes avec OR. De nombreuses bases de données de bibliothèques permettent aussi de chercher une expression exacte entre guillemets.</p>
<h2>Erreurs fréquentes</h2>
<ul>
<li>Choisir des mots fréquents mais génériques.</li>
<li>Ne retenir que des mots isolés quand la notion est une expression.</li>
<li>Reprendre les mots-clés des auteurs sans vérifier le corps du texte.</li>
</ul>
<h2>Des outils qui aident</h2>
<p>Notre <a href="/fr/resumer-un-texte/">résumeur en ligne</a> gratuit liste les mots porteurs de sens les plus fréquents à côté des phrases clés. L’appli Text Summary pour iPhone et iPad renvoie une courte liste de Keywords avec chaque Summary et Highlight, pratique pour des fiches et des tags. Dans les deux cas, relisez la liste : les outils favorisent les termes fréquents, et la notion la plus importante n’est pas toujours la plus répétée.</p>""",
     faq=[
        ("Quelle différence entre un mot-clé et un thème ?", "Le thème est le sujet général ; les mots-clés sont les termes et notions précis que le texte emploie pour en parler."),
        ("Combien de mots-clés pour un article scientifique ?", "Les revues en demandent généralement quatre à six. Consultez les consignes aux auteurs pour le nombre exact."),
        ("Un mot-clé peut-il être une expression ?", "Oui. De courtes expressions comme « adaptation au climat » sont souvent plus précises que des mots isolés."),
     ],
     related=["how-to-write-an-abstract", "lecture-notes", "note-taking-methods"]),
]

PAGES += [
dict(key="how-to-write-an-abstract", kind="k3", lang="fr", path="/fr/guides/rediger-un-abstract/", emoji="\U0001F9FE",
     title="Comment rédiger un abstract : structure, longueur, exemple",
     desc="Rédiger un abstract pour un article, un mémoire ou une thèse : structure, longueur de 150 à 250 mots, types informatif et descriptif, exemple et erreurs.",
     h1="Comment rédiger un abstract",
     intro="L’abstract (ou résumé d’auteur) est un résumé court et autonome de votre propre recherche ou article. C’est souvent la seule partie que l’on lit : il doit donc dire clairement ce que vous avez fait, ce que vous avez trouvé et pourquoi c’est important.",
     body="""<h2>Ce qu’est un abstract (et ce qu’il n’est pas)</h2>
<p>Un abstract résume l’ensemble de votre travail : objectif, méthode, résultats et conclusion. Ce n’est ni une introduction, ni une accroche, ni une liste de thèmes. Lecteurs, évaluateurs et bases de données s’en servent pour juger si votre travail est pertinent : il doit donc se suffire à lui-même, sans renvoyer au texte complet.</p>
<h2>Deux grands types</h2>
<div class="table-scroll"><table>
<tr><th>Type</th><th>Ce qu’il fait</th><th>Courant en</th></tr>
<tr><td>Informatif</td><td>Présente objectif, méthodes, principaux résultats et conclusions</td><td>Sciences, sciences sociales, la plupart des articles de recherche</td></tr>
<tr><td>Descriptif</td><td>Décrit ce que couvre le travail, sans les résultats</td><td>Certains articles de sciences humaines, rapports courts</td></tr>
</table></div>
<p>De nombreuses revues utilisent aussi des <b>abstracts structurés</b> avec des rubriques fixes comme Contexte, Méthodes, Résultats et Conclusions.</p>
<h2>Une structure en quatre parties</h2>
<ol class="checks">
<li><b>Objectif (1 à 2 phrases) :</b> le problème et votre question ou objectif de recherche.</li>
<li><b>Méthode (1 à 2 phrases) :</b> ce que vous avez fait : protocole, données, participants, matériel.</li>
<li><b>Résultats (2 à 3 phrases) :</b> les principaux constats, avec les chiffres clés si besoin.</li>
<li><b>Conclusion (1 à 2 phrases) :</b> ce que signifient les résultats et pourquoi ils comptent, avec une limite importante le cas échéant.</li>
</ol>
<h2>Longueur</h2>
<p>Les abstracts font le plus souvent <b>150 à 250 mots</b>, mais les limites varient beaucoup selon les revues, les colloques et les universités, et certaines thèses autorisent davantage. Vérifiez toujours l’exigence exacte et utilisez un <a href="/fr/compteur-de-mots/">compteur de mots</a> avant de soumettre.</p>
<div class="example"><b>Exemple</b><p><i>Abstract (étude inventée) :</i> « De courtes pauses sont souvent recommandées pendant les séances d’étude, mais les données sur leur moment sont limitées. Nous avons demandé à 120 étudiants de réaliser deux tâches de lecture de 60 minutes, une fois avec une pause de 5 minutes à mi-parcours et une fois sans, dans un ordre aléatoire. La compréhension a été mesurée par un test de 20 questions après chaque séance. Les scores étaient plus élevés après la séance avec pause (moyenne de 15,2 contre 13,9 bonnes réponses). L’étude n’ayant porté que sur un seul type de tâche dans un seul contexte, de futures recherches devront vérifier si l’effet se confirme pour d’autres matières et d’autres durées de pause. Une brève pause à mi-parcours pourrait être un moyen simple de favoriser la compréhension lors de longues séances de lecture. »</p></div>
<h2>Conseils pour bien le rédiger</h2>
<ul>
<li><b>Écrivez-le en dernier,</b> une fois l’article terminé, pour qu’il corresponde à vos résultats réels.</li>
<li><b>Commencez par le problème,</b> pas par un contexte général.</li>
<li><b>Soyez précis :</b> « les scores ont progressé de 9 % » vaut mieux que « les scores ont nettement progressé ».</li>
<li><b>Employez les mots-clés</b> que les lecteurs rechercheront, surtout dans les premières phrases. Voir <a href="/fr/guides/trouver-des-mots-cles/">comment trouver des mots-clés</a>.</li>
<li><b>Évitez</b> les références bibliographiques, les abréviations non définies, les figures et les informations absentes de l’article.</li>
<li>Vérifiez les usages de temps dans votre discipline ; beaucoup emploient le passé pour la méthode et les résultats, et le présent pour les conclusions.</li>
</ul>
<h2>Erreurs fréquentes</h2>
<ul>
<li>Consacrer la moitié de l’abstract au contexte.</li>
<li>Promettre des résultats (« nous montrerons… ») au lieu de les énoncer.</li>
<li>Des affirmations plus fortes que ce que les données permettent.</li>
<li>Dépasser la limite de mots.</li>
</ul>
<h2>L’IA peut-elle aider ?</h2>
<p>Vous pouvez coller une version quasi finale de votre propre article dans un résumeur comme Text Summary pour voir ce qu’un lecteur pourrait en retenir : si le Highlight n’est pas votre résultat principal, votre article ne le met peut-être pas assez en valeur. Mais rédigez l’abstract vous-même : il doit être précis, et de nombreuses revues et universités ont des règles sur les textes générés par IA, qui exigent de le déclarer ou l’interdisent. Ne collez jamais de données confidentielles ou non publiées dans un outil que votre établissement n’a pas approuvé.</p>""",
     faq=[
        ("Quelle longueur pour un abstract ?", "En général 150 à 250 mots, mais respectez toujours la limite fixée par votre revue, votre colloque ou votre université."),
        ("Un abstract est-il la même chose qu’un résumé ?", "C’est un type de résumé particulier : écrit par l’auteur, sur son propre travail, selon les conventions d’une discipline et d’une publication."),
        ("Un abstract doit-il contenir des références ?", "En général non. Un abstract doit se suffire à lui-même, sans références."),
        ("Quand rédiger l’abstract ?", "En dernier, une fois l’article et ses résultats définitifs."),
     ],
     related=["research-paper", "how-long-should-a-summary-be", "researchers"]),

dict(key="tldr-meaning", kind="k3", lang="fr", path="/fr/guides/tldr-signification/", emoji="\U0001F4AC",
     title="TL;DR : signification et comment l’utiliser",
     desc="TL;DR, que veut dire ce sigle ? Sa signification, son origine, comment l’utiliser poliment dans un e-mail ou un post, et comment écrire un TL;DR vraiment utile.",
     h1="Que signifie TL;DR ?",
     intro="TL;DR signifie « too long; didn’t read », soit « trop long, pas lu ». Né dans l’argot d’Internet, il sert aujourd’hui largement à signaler le court résumé d’un texte plus long, dans les posts, les e-mails et les documents.",
     body="""<h2>Les deux usages</h2>
<p><b>Comme réaction :</b> quelqu’un répond « tl;dr » à un long message pour dire qu’il ne l’a pas lu parce qu’il était trop long. Cela peut paraître méprisant.</p>
<p><b>Comme étiquette :</b> l’auteur ajoute « TL;DR : » devant un résumé d’une ou deux phrases de son propre texte, pour que les lecteurs saisissent vite l’essentiel. C’est aujourd’hui l’usage le plus courant et le plus utile, celui que vous verrez dans les e-mails, les forums, la documentation et les points d’avancement de projets.</p>
<h2>Orthographe et variantes</h2>
<ul>
<li>On rencontre TL;DR, TLDR, tl;dr et TL:DR. TL;DR avec le point-virgule est le plus courant à l’écrit.</li>
<li>Certains écrivent « version TL;DR » ou utilisent des équivalents comme « En bref », « En résumé » ou « À retenir ».</li>
<li>Dans un écrit formel ou professionnel, « En résumé » ou « L’essentiel » est souvent plus sûr que TL;DR.</li>
</ul>
<h2>Où le placer</h2>
<p>Soit <b>en haut</b> (le plus utile : le lecteur peut s’arrêter là s’il n’a besoin de rien d’autre), soit <b>en bas</b> (fréquent dans les longs posts, en guise de conclusion). Dans un e-mail professionnel, un résumé en haut est généralement le meilleur choix.</p>
<h2>Comment écrire un bon TL;DR</h2>
<ol class="checks">
<li>Énoncez l’idée principale ou la conclusion, pas le sujet. « TL;DR : nous décalons le lancement à mai » vaut mieux que « TL;DR : point sur le lancement ».</li>
<li>Indiquez l’action attendue, s’il y en a une : « Merci de valider le budget d’ici vendredi. »</li>
<li>Tenez-vous-en à une ou deux phrases, idéalement moins de 40 mots environ.</li>
<li>Soyez exact : il ne doit ni survendre ni changer le sens du texte complet.</li>
<li>Écrivez-le après le texte principal, pour qu’il reflète ce que vous avez réellement écrit.</li>
</ol>
<div class="example"><b>Exemple</b><p><i>Original (post inventé, condensé) :</i> « Cet été, j’ai testé trois façons d’arroser les tomates de mon balcon : à la main tous les jours, avec un kit de goutte-à-goutte et avec des pots à réserve d’eau. Le goutte-à-goutte consommait le moins d’eau mais s’est bouché deux fois. L’arrosage à la main fonctionnait mais devenait une corvée pendant les canicules. Les pots à réserve d’eau ont donné la croissance la plus régulière et ne devaient être remplis que tous les quelques jours. »</p><p><i>TL;DR :</i> Les pots à réserve d’eau ont le mieux marché pour mes tomates de balcon, avec une croissance régulière pour peu d’effort, tandis que le goutte-à-goutte économisait l’eau mais se bouchait.</p></div>
<h2>Le TL;DR et les autres formats de résumé</h2>
<div class="table-scroll"><table>
<tr><th>Format</th><th>Contexte habituel</th><th>Longueur</th></tr>
<tr><td>TL;DR</td><td>Posts, messageries, e-mails informels</td><td>1 à 2 phrases</td></tr>
<tr><td>Note de synthèse</td><td>Rapports professionnels</td><td>Jusqu’à une page</td></tr>
<tr><td>Abstract</td><td>Articles universitaires</td><td>Souvent 150 à 250 mots</td></tr>
<tr><td>Points à retenir</td><td>Articles, présentations</td><td>3 à 5 puces</td></tr>
</table></div>
<h2>Savoir-vivre</h2>
<p>Ajouter un TL;DR à votre propre long message est une attention appréciée. Répondre « tl;dr » au message de quelqu’un d’autre peut sembler impoli ; si vous avez besoin d’un résumé, demandez-le poliment, ou proposez-en un vous-même en vérifiant que vous avez bien compris.</p>
<h2>Où l’on voit des TL;DR</h2>
<p>Au-delà des forums et des messageries, on trouve des TL;DR dans la documentation de projets, les pull requests, les annonces de mises à jour et les newsletters. Certains auteurs en placent aussi dans de longs posts sur les réseaux sociaux ou des articles de blog, sous forme d’encadré en haut ou de ligne finale. Partout, la règle est la même : le TL;DR doit permettre à un lecteur pressé de comprendre l’essentiel et l’éventuelle action attendue sans lire le reste.</p>
<h2>Obtenir rapidement un TL;DR</h2>
<p>Quand vous avez un long article et voulez l’essentiel, le Highlight de l’appli Text Summary sur iPhone et iPad fonctionne un peu comme un TL;DR : une ligne avec le point le plus important, accompagnée d’un Summary plus long et de Keywords. Vérifiez-le avec la source avant de le transmettre.</p>""",
     faq=[
        ("Que veut dire TL;DR ?", "Too long; didn’t read, « trop long, pas lu ». Le sigle sert soit de réaction à un long texte, soit, plus utilement, d’étiquette pour un court résumé."),
        ("TL;DR, est-ce impoli ?", "Répondre « tl;dr » à quelqu’un peut l’être. Ajouter un TL;DR à son propre long message est généralement perçu comme une aide."),
        ("Puis-je utiliser TL;DR dans un e-mail professionnel ?", "Dans un environnement de travail détendu, oui. Dans un contexte formel, « En résumé » ou « L’essentiel » est généralement préférable."),
     ],
     related=["email", "how-long-should-a-summary-be", "extractive-vs-abstractive"]),

dict(key="note-taking-methods", kind="k3", lang="fr", path="/fr/guides/methodes-de-prise-de-notes/", emoji="\U0001F4DD",
     title="5 méthodes de prise de notes : Cornell, plan, carte mentale…",
     desc="Comparez cinq méthodes de prise de notes (Cornell, plan, carte mentale, tableau, phrases) et apprenez à transformer vos notes en résumés utiles pour réviser.",
     h1="Les méthodes de prise de notes comparées",
     intro="Votre façon de prendre des notes détermine la facilité avec laquelle vous pourrez les résumer et les réviser. Voici cinq méthodes connues, ce à quoi chacune sert, et comment transformer vos notes en résumés utiles.",
     body="""<h2>1. La méthode Cornell</h2>
<p>Mise au point à l’université Cornell, cette méthode divise la page en trois zones : une large colonne de <b>notes</b> à droite, une colonne étroite d’<b>indices</b> à gauche et une zone de <b>résumé</b> en bas. Pendant le cours ou la lecture, vous prenez des notes à droite. Ensuite, vous ajoutez des questions ou des mots-clés dans la colonne d’indices et rédigez un court résumé en bas. Pour réviser, cachez les notes et répondez aux indices de mémoire.</p>
<p><b>Idéale pour :</b> la plupart des matières, surtout si vous voulez une auto-évaluation et des résumés intégrés.</p>
<h2>2. La méthode du plan</h2>
<p>Les thèmes principaux à gauche, les sous-thèmes et détails en retrait en dessous. Rapide à relire, elle produit une hiérarchie claire.</p>
<p><b>Idéale pour :</b> les cours et manuels bien organisés. <b>Moins adaptée à :</b> des discussions rapides qui sautent d’un sujet à l’autre.</p>
<h2>3. Les cartes (cartes mentales, cartes conceptuelles)</h2>
<p>Placez le thème central au milieu et faites partir des branches vers les idées liées, en traçant les liens entre elles. Les cartes conceptuelles étiquettent ces liens (« entraîne », « fait partie de »).</p>
<p><b>Idéales pour :</b> les sujets où les relations comptent, le remue-méninges et les apprenants visuels.</p>
<h2>4. La méthode du tableau</h2>
<p>Un tableau avec des colonnes pour des catégories connues à l’avance, par exemple théories, penseurs clés, forces et faiblesses.</p>
<p><b>Idéale pour :</b> comparer plusieurs éléments selon les mêmes critères.</p>
<h2>5. La méthode des phrases</h2>
<p>Chaque nouvelle idée a sa propre ligne numérotée ou sa courte phrase. Simple et très complète, elle demande cependant d’être réorganisée ensuite.</p>
<p><b>Idéale pour :</b> les contenus au rythme rapide dont on ne peut pas prévoir la structure.</p>
<h2>Comparaison rapide</h2>
<div class="table-scroll"><table>
<tr><th>Méthode</th><th>Rapidité en cours</th><th>Facilité de révision</th><th>Résumé intégré</th></tr>
<tr><td>Cornell</td><td>Moyenne</td><td>Élevée</td><td>Oui</td></tr>
<tr><td>Plan</td><td>Moyenne</td><td>Élevée</td><td>Non</td></tr>
<tr><td>Cartes</td><td>Moyenne</td><td>Moyenne</td><td>En partie (le centre)</td></tr>
<tr><td>Tableau</td><td>Rapide si préparé</td><td>Élevée pour comparer</td><td>Non</td></tr>
<tr><td>Phrases</td><td>Rapide</td><td>Faible tant que non organisé</td><td>Non</td></tr>
</table></div>
<h2>À la main ou au clavier ?</h2>
<p>Les deux fonctionnent. Taper est plus rapide mais incite à tout transcrire mot pour mot ; certaines études suggèrent que les personnes qui prennent des notes à la main traitent davantage le contenu, car elles doivent condenser au fur et à mesure. Quelle que soit votre méthode, l’essentiel est de formuler les idées avec vos mots plutôt que de tout recopier.</p>
<h2>Des notes au résumé</h2>
<ol class="checks">
<li>Relisez vos notes dans la journée.</li>
<li>Comblez les manques et clarifiez les abréviations obscures.</li>
<li>Écrivez la question ou le thème principal en haut.</li>
<li>Résumez en quelques phrases en bas, comme dans la méthode Cornell.</li>
<li>Ajoutez des questions et des mots-clés pour vous tester.</li>
</ol>
<div class="example"><b>Exemple</b><p><i>Notes originales (inventées, méthode des phrases) :</i> « 1. Cycle de l’eau = circulation continue de l’eau. 2. Évaporation depuis océans, lacs. 3. Condensation → nuages. 4. Précipitations : pluie, neige. 5. Ruissellement vers rivières, nappes, retour à la mer. »</p><p><i>Résumé :</i> Le cycle de l’eau fait circuler l’eau en continu par évaporation, condensation en nuages, précipitations et ruissellement, avant son retour à la mer.</p></div>
<h2>La place d’une appli</h2>
<p>Si vous tapez vos notes, vous pouvez les coller dans Text Summary sur iPhone ou iPad pour obtenir un Summary, un Highlight et des Keywords, puis utiliser les Keywords comme indices pour vous tester. Le résultat est enregistré dans Summary Records avec la date. Votre propre résumé reste le meilleur outil d’apprentissage ; servez-vous de la version de l’appli pour comparer et combler les manques. Plus de détails dans <a href="/fr/resumer/notes-de-cours/">résumer ses notes de cours</a>.</p>""",
     faq=[
        ("Quelle est la meilleure méthode de prise de notes ?", "Il n’y en a pas une seule. Cornell est une valeur sûre polyvalente ; le plan convient aux contenus structurés, les cartes aux idées liées, le tableau aux comparaisons."),
        ("Faut-il prendre des notes à la main ou sur ordinateur ?", "Les deux fonctionnent si vous condensez les idées avec vos mots. Évitez de tout taper mot pour mot."),
        ("À quelle fréquence relire ses notes ?", "Peu après le cours, puis à intervalles croissants, par exemple quelques jours puis une semaine plus tard."),
     ],
     related=["lecture-notes", "students", "how-to-find-keywords"]),

dict(key="check-ai-summaries", kind="k3", lang="fr", path="/fr/guides/verifier-un-resume-ia/", emoji="✅",
     title="Comment vérifier un résumé fait par IA : la checklist",
     desc="Un résumé par IA peut manquer des nuances ou inventer des détails. Cette checklist vous aide à vérifier faits, chiffres, citations, attributions et ton.",
     h1="Comment vérifier un résumé fait par IA",
     intro="Les résumeurs par IA font gagner du temps, mais ils peuvent omettre des conditions clés, fusionner des idées ou affirmer ce que la source n’a jamais dit. Quelques minutes de vérification suffisent à repérer la plupart des problèmes avant qu’ils n’arrivent dans vos notes, votre devoir ou votre boîte mail.",
     body="""<h2>Pourquoi les résumés par IA se trompent</h2>
<p>Les résumeurs abstractifs par IA génèrent un nouveau texte à partir de schémas appris sur d’immenses quantités d’écrits. La plupart du temps, le résultat condense fidèlement le texte, mais les erreurs typiques sont :</p>
<ul>
<li><b>L’omission :</b> oublier une exception, une limite ou l’autre côté d’un argument.</li>
<li><b>L’exagération :</b> « pourrait réduire » devient « réduit » ; une corrélation devient une cause.</li>
<li><b>La mauvaise attribution :</b> l’avis d’un détracteur est présenté comme celui de l’auteur, ou une citation est prêtée à la mauvaise personne.</li>
<li><b>Les erreurs de chiffres :</b> chiffres, unités, dates ou périodes erronés.</li>
<li><b>L’invention :</b> des affirmations fluides qui ne figurent tout simplement pas dans la source, souvent appelées hallucinations.</li>
<li><b>La perte du ton :</b> ironie, humour ou incertitude aplatis en affirmations neutres.</li>
</ul>
<h2>La checklist</h2>
<ol class="checks">
<li><b>Idée principale :</b> le point central du résumé correspond-il à la thèse de l’auteur ? Trouvez la phrase de la source qui l’appuie.</li>
<li><b>Chiffres et dates :</b> vérifiez chaque chiffre avec l’original, unités et périodes comprises.</li>
<li><b>Noms et citations :</b> personnes, organisations et mots cités sont-ils parfaitement exacts ?</li>
<li><b>Nuances :</b> les « pourrait », « certains », « provisoire » ou « dans cet échantillon » ont-ils survécu ?</li>
<li><b>Attribution :</b> les affirmations sont-elles toujours attribuées à leur auteur ?</li>
<li><b>Équilibre :</b> si la source présente plusieurs points de vue, le résumé le fait-il aussi ?</li>
<li><b>Rien en plus :</b> chaque affirmation se retrouve-t-elle dans la source ? Supprimez ou vérifiez tout ce qui n’y est pas.</li>
<li><b>Adapté à l’usage :</b> la longueur et le niveau de détail conviennent-ils à ce que vous allez en faire ?</li>
</ol>
<div class="example"><b>Exemple</b><p><i>Original (inventé) :</i> « Lors d’un petit pilote mené dans deux écoles, les élèves qui ont utilisé le nouveau programme de lecture ont lu un peu plus de livres au cours du trimestre que les autres. Les chercheurs précisent que les écoles s’étaient portées volontaires et qu’elles peuvent différer des autres. »</p><p><i>Résumé fautif, typique d’une IA :</i> « Le nouveau programme de lecture fait lire davantage de livres aux élèves. »<br><i>Résumé corrigé :</i> Lors d’un petit pilote dans deux écoles, les élèves du programme de lecture ont lu un peu plus de livres, mais ces écoles volontaires ne sont peut-être pas représentatives.</p></div>
<h2>Techniques rapides</h2>
<ul>
<li><b>Cherchez dans la source</b> les termes et chiffres clés du résumé avec la fonction de recherche de votre navigateur ou de votre appli.</li>
<li><b>Lisez la conclusion et les limites</b> de l’original : ce sont les parties que l’IA compresse le plus souvent.</li>
<li><b>Comparez avec un résumé extractif.</b> Notre <a href="/fr/resumer-un-texte/">résumeur en ligne</a> gratuit montre les phrases clés dans les mots mêmes de la source ; si le résumé par IA met en avant quelque chose que ces phrases ne disent pas, regardez de plus près.</li>
<li><b>Demandez-vous ce qui manque</b>, pas seulement si ce qui est écrit est vrai.</li>
</ul>
<h2>Quand la vérification compte le plus</h2>
<div class="table-scroll"><table>
<tr><th>Enjeu faible</th><th>Enjeu élevé</th></tr>
<tr><td>Décider de lire ou non un article</td><td>Tout ce que vous citerez ou rendrez</td></tr>
<tr><td>Pense-bêtes personnels</td><td>Informations de santé, juridiques ou financières</td></tr>
<tr><td>Saisir l’essentiel d’une newsletter</td><td>Résumés partagés avec des collègues ou des clients</td></tr>
</table></div>
<p>Pour les usages à fort enjeu, lisez vous-même les passages pertinents de l’original, et pour toute décision de santé, juridique ou financière, consultez un professionnel qualifié.</p>
<h2>Utiliser Text Summary avec discernement</h2>
<p>Text Summary vous donne un Summary, un Highlight et des Keywords pour tout texte collé sur iPhone ou iPad. Les Keywords offrent une première vérification rapide : si une notion importante de l’original manque, le résumé l’a peut-être sautée. Appliquez la checklist ci-dessus avant de vous fier à un résultat, citez la source originale plutôt que le résumé, et respectez les règles de votre établissement ou de votre employeur sur l’IA.</p>""",
     faq=[
        ("Les résumés par IA sont-ils fiables ?", "Ils sont souvent utiles mais leur exactitude n’est pas garantie. Vérifiez les faits, chiffres, citations et conclusions importants dans la source."),
        ("Qu’est-ce qu’une hallucination d’IA dans un résumé ?", "Une affirmation fluide qui n’est pas étayée par le texte source, par exemple un chiffre inventé ou une conclusion que l’auteur n’a jamais tirée."),
        ("Puis-je citer un résumé fait par IA ?", "Citez l’œuvre originale que vous avez résumée. Certains établissements exigent aussi de déclarer l’aide de l’IA."),
     ],
     related=["extractive-vs-abstractive", "summarize-without-plagiarism", "research-paper"]),

dict(key="summarize-without-plagiarism", kind="k3", lang="fr", path="/fr/guides/resumer-sans-plagier/", emoji="\U0001F6E1️",
     title="Comment résumer sans plagier : le guide pratique",
     desc="Résumer une source sans plagiat : écrire à partir de ce qu’on a compris, éviter le patchwriting, bien citer et utiliser l’IA selon les règles de votre école.",
     h1="Comment résumer sans plagier",
     intro="Résumer le travail d’autrui est légitime et attendu dans les écrits universitaires et professionnels, à condition que les mots soient les vôtres et le mérite le sien. Ces habitudes gardent vos résumés clairement du bon côté de la ligne.",
     body="""<h2>Qu’est-ce que le plagiat dans un résumé ?</h2>
<p>Plagier, c’est présenter les mots ou les idées de quelqu’un d’autre comme les siens. Dans un résumé, cela arrive le plus souvent de trois façons :</p>
<ul>
<li><b>Pas de référence :</b> résumer les idées d’une source sans la nommer.</li>
<li><b>Formulation recopiée :</b> reprendre des expressions ou des phrases sans guillemets, même si la source est citée.</li>
<li><b>Patchwriting :</b> garder la structure de la phrase d’origine en y substituant des synonymes.</li>
</ul>
<p>Rendre un texte généré par un outil d’IA comme votre propre écrit peut aussi enfreindre les règles d’intégrité académique, selon votre établissement.</p>
<h2>Une méthode qui empêche de recopier</h2>
<ol class="checks">
<li><b>Lisez jusqu’à comprendre.</b> On ne peut pas résumer avec ses mots ce qu’on ne sait pas expliquer.</li>
<li><b>Prenez des notes avec vos mots,</b> et mettez toute expression recopiée entre guillemets avec le numéro de page.</li>
<li><b>Fermez la source</b> et rédigez le résumé à partir de vos notes et de votre mémoire.</li>
<li><b>Comparez avec l’original</b> pour vérifier l’exactitude et repérer les échos involontaires de sa formulation.</li>
<li><b>Citez la source</b> selon les normes demandées, dans le texte et dans votre bibliographie.</li>
</ol>
<h2>Patchwriting ou vrai résumé</h2>
<div class="example"><b>Exemple</b><p><i>Original (inventé) :</i> « Les jardins partagés peuvent renforcer les quartiers en offrant aux habitants un espace commun pour se rencontrer, coopérer et être fiers de leur environnement. »</p><p><i>Patchwriting (à éviter) :</i> Les jardins collectifs peuvent consolider les quartiers en donnant aux riverains un lieu partagé pour se retrouver, collaborer et s’enorgueillir de leur cadre de vie.<br><i>Vrai résumé :</i> Selon l’auteur, les jardins partagés aident à rapprocher les voisins.</p></div>
<p>La version « patchwork » suit l’original mot à mot. Le résumé condense l’idée et l’exprime dans une nouvelle structure, en l’attribuant à son auteur.</p>
<h2>Citer un résumé</h2>
<div class="table-scroll"><table>
<tr><th>Situation</th><th>Que faire</th></tr>
<tr><td>Résumer une source entière</td><td>Citez l’auteur et l’année (ou l’équivalent dans votre norme) et ajoutez-la à la bibliographie</td></tr>
<tr><td>Résumer une partie précise</td><td>Ajoutez les numéros de page ou de section si votre norme le recommande</td></tr>
<tr><td>Garder une formule marquante</td><td>Mettez-la entre guillemets avec la référence</td></tr>
<tr><td>Connaissances générales</td><td>Les faits largement connus ne demandent en général pas de référence ; en cas de doute, citez</td></tr>
</table></div>
<h2>Les verbes introducteurs aident</h2>
<p>Des formules comme « Dupont soutient que… » ou « D’après le rapport… » indiquent clairement quelles idées viennent de la source, et rendent votre propre apport plus visible. Utilisez-les au début et, dans les résumés plus longs, rappelez régulièrement la source au lecteur.</p>
<h2>Outils d’IA et intégrité académique</h2>
<ul>
<li>Consultez la politique de votre cours ou de votre établissement avant d’utiliser un résumeur par IA pour un travail évalué.</li>
<li>Si l’IA est autorisée, respectez les éventuelles obligations de déclaration.</li>
<li>Pour les idées, citez la source originale, pas l’outil de résumé.</li>
<li>Vérifiez le résumé avec la source : vous êtes responsable des erreurs.</li>
<li>N’oubliez pas que les logiciels anti-plagiat et les enseignants peuvent repérer un texte qui ne ressemble pas à votre style.</li>
</ul>
<h2>La place de Text Summary</h2>
<p>Text Summary sur iPhone et iPad est conçu pour vous aider à comprendre rapidement des textes : collez une lecture et obtenez un Summary, un Highlight et des Keywords. Utilisé ainsi, pour saisir l’idée principale avant de rédiger votre propre résumé à partir de vos notes, il soutient l’apprentissage. Recopier son résultat dans un travail évalué peut être interdit : respectez les règles de votre établissement. Voir aussi <a href="/fr/guides/difference-resume-paraphrase/">résumé ou paraphrase</a>.</p><p>En cas de doute sur la nécessité d’une référence, demandez à votre enseignant ou consultez le guide d’intégrité académique de votre établissement ; citer trop pose rarement problème, citer trop peu en pose souvent.</p>
""",
     faq=[
        ("Faut-il citer un résumé écrit avec mes propres mots ?", "Oui. Les mots sont les vôtres, mais les idées appartiennent à la source : une référence est donc obligatoire."),
        ("Qu’est-ce que le patchwriting ?", "Réécrire un passage en remplaçant des mots par des synonymes tout en gardant sa structure. De nombreux établissements le considèrent comme du plagiat."),
        ("Un logiciel anti-plagiat peut-il détecter un résumé fait par IA ?", "Certains outils essaient, avec une fiabilité variable. Que ce soit détecté ou non, respectez la politique de votre établissement sur l’IA."),
     ],
     related=["summary-vs-paraphrase", "check-ai-summaries", "students"]),
]
