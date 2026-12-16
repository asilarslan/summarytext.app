# -*- coding: utf-8 -*-
"""Spanish content pages for summarytext.app (26 pages: k1, k2, k3)."""

PAGES = []

PAGES += [
dict(key="article", kind="k1", lang="es", path="/es/resumir/articulo/", emoji="\U0001F4F0",
     title="Cómo resumir un artículo: guía paso a paso",
     desc="Aprende a resumir un artículo en cinco pasos: encuentra la tesis, ordena las ideas clave, quita ejemplos y escribe un resumen breve con tus propias palabras.",
     h1="Cómo resumir un artículo",
     intro="Un buen resumen de un artículo explica qué defiende el texto y por qué, con una fracción de las palabras. Este es un método fiable para reportajes, entradas de blog, artículos de opinión y textos divulgativos en internet.",
     body="""<h2>Empieza leyendo para captar la idea general</h2>
<p>Lee el artículo una vez de principio a fin sin tomar notas. En esta primera lectura solo tienes que responder una pregunta: <b>¿qué me quiere decir el autor?</b> Los titulares y subtítulos ayudan, pero están pensados para atraer clics, así que no des por hecho que el titular es la tesis. Busca la frase, normalmente en los primeros párrafos o en la conclusión, en la que el autor expone directamente su idea principal.</p>
<h2>Un método en cinco pasos</h2>
<ol class="checks">
<li><b>Identifica la tesis.</b> Escríbela en una sola frase, con tus propias palabras.</li>
<li><b>Ordena las ideas de apoyo.</b> Para cada sección o grupo de párrafos, anota la única idea que aporta. La mayoría de los artículos tienen entre tres y cinco.</li>
<li><b>Separa las afirmaciones de las pruebas.</b> Las estadísticas, citas y anécdotas apoyan una idea; lo que va en tu resumen es la idea en sí.</li>
<li><b>Fíjate en la conclusión.</b> ¿El autor recomienda algo, hace una predicción o deja una pregunta abierta?</li>
<li><b>Redacta y recorta.</b> Une la tesis, las ideas de apoyo y la conclusión en un párrafo y elimina cada palabra que no aporte significado.</li>
</ol>
<h2>Qué conservar y qué quitar</h2>
<div class="table-scroll"><table>
<tr><th>Conservar</th><th>Quitar</th></tr>
<tr><td>El argumento o hallazgo principal</td><td>Anécdotas y ganchos iniciales</td></tr>
<tr><td>Las razones clave y las pruebas más importantes</td><td>Ejemplos repetidos que dicen lo mismo</td></tr>
<tr><td>La conclusión o recomendación del autor</td><td>Citas largas y contexto que ya conoces</td></tr>
<tr><td>Quién lo escribió y dónde, si vas a citarlo</td><td>Tu propia opinión (salvo que escribas una respuesta)</td></tr>
</table></div>
<h2>¿Qué extensión debe tener el resumen de un artículo?</h2>
<p>En la mayoría de los casos, apunta a <b>entre un 10 y un 25 % del original</b>. Un reportaje de 1.500 palabras puede quedar en un resumen de 150 a 300 palabras, mientras que una nota rápida para ti puede ocupar dos o tres frases. Si la tarea marca un límite de palabras, ese límite manda siempre. Usa un <a href="/es/contador-de-palabras/">contador de palabras</a> para comparar tu borrador con el texto original.</p>
<div class="example"><b>Ejemplo</b><p><i>Original (fragmento inventado):</i> «Varias ciudades de la región están sustituyendo los patios escolares de asfalto por árboles, césped y pequeños huertos. Los docentes cuentan que el alumnado vuelve más tranquilo del recreo, y los ayuntamientos señalan que las zonas verdes absorben las lluvias intensas que antes inundaban las calles cercanas. Los proyectos cuestan más al principio, pero sus defensores sostienen que compensan gracias a un menor mantenimiento y a menos reparaciones por inundaciones.»</p><p><i>Resumen:</i> Algunas ciudades están convirtiendo patios escolares asfaltados en zonas verdes, lo que parece tranquilizar al alumnado y reducir las inundaciones; pese al mayor coste inicial, sus defensores esperan un ahorro a largo plazo.</p></div>
<h2>Errores frecuentes</h2>
<ul>
<li><b>Resumir párrafo por párrafo.</b> Acabas con una copia más corta, no con un resumen. Agrupa las ideas.</li>
<li><b>Mezclar tu opinión.</b> Palabras como «de forma convincente» o «erróneamente» corresponden a una crítica, no a un resumen.</li>
<li><b>Copiar frases.</b> Si mantienes las palabras exactas del autor, ponlas entre comillas y cita la fuente.</li>
<li><b>Olvidar la conclusión.</b> Quien lee quiere saber adónde llega el argumento.</li>
<li><b>Equivocarte con las cifras.</b> Comprueba cada dato que conserves con el artículo.</li>
</ul>
<h2>Usar una app para el primer borrador</h2>
<p>Si tienes una pila de artículos pendientes, pega cada uno en Text Summary en tu iPhone o iPad. Obtienes un resumen breve («Summary»), la idea más importante («Highlight») y unas cuantas palabras clave («Keywords»), lo que facilita decidir qué artículos merecen una lectura atenta. Toma el resultado como punto de partida: compáralo con el artículo, corrige lo que pierda matices y redacta tu versión final con tus propias palabras si vas a entregarla.</p>""",
     faq=[
        ("¿Cuántas frases debe tener el resumen de un artículo?", "Para un artículo corto, de tres a cinco frases suelen bastar para recoger la tesis, las principales ideas de apoyo y la conclusión. Los textos más largos pueden necesitar uno o dos párrafos completos."),
        ("¿Debo incluir el nombre del autor?", "Sí, si el resumen se va a compartir o evaluar. Un inicio habitual es: En «Título» (publicación, año), el autor sostiene que..."),
        ("¿Puedo usar citas en un resumen?", "Con moderación. Un resumen debe estar casi todo en tus propias palabras; si una expresión es imprescindible, cítala de forma literal e indica la fuente."),
        ("¿Qué diferencia hay entre resumir y reseñar un artículo?", "Un resumen expone de forma neutral lo que dice el artículo. Una reseña o crítica, además, valora lo bien o mal que lo dice."),
     ],
     related=["how-to-write-a-summary", "news-story", "how-long-should-a-summary-be"]),

dict(key="research-paper", kind="k1", lang="es", path="/es/resumir/articulo-cientifico/", emoji="\U0001F52C",
     title="Cómo resumir un artículo científico sin perder los resultados",
     desc="Cómo resumir un artículo científico o de revista: léelo en el orden adecuado, recoge pregunta, método, resultados y límites, y escribe un resumen claro y fiel.",
     h1="Cómo resumir un artículo científico",
     intro="Los artículos científicos siguen una estructura predecible, así que son fáciles de resumir cuando sabes dónde mirar. La clave es recoger la pregunta, el método, el resultado principal y sus límites sin ahogarte en los detalles.",
     body="""<h2>Léelo en un orden más inteligente</h2>
<p>No hace falta leer un artículo de la primera línea a la última. Para resumirlo, este orden ahorra tiempo:</p>
<ol>
<li><b>Título y abstract</b>: el resumen que hacen los propios autores. Es útil, pero está escrito para presentar el trabajo de la forma más favorable.</li>
<li><b>Último párrafo de la introducción</b>: donde suele plantearse la pregunta de investigación o la hipótesis.</li>
<li><b>Figuras y tablas</b>: a menudo los resultados centrales están aquí.</li>
<li><b>Discusión y conclusión</b>: lo que los autores creen que significan los resultados y las limitaciones que reconocen.</li>
<li><b>Métodos</b>: lee lo suficiente para conocer el diseño, la muestra y las medidas.</li>
</ol>
<h2>Las cinco cosas que necesita todo resumen de un artículo</h2>
<ol class="checks">
<li><b>Pregunta:</b> ¿qué problema aborda el estudio y por qué importa?</li>
<li><b>Método:</b> ¿qué tipo de estudio es (experimento, encuesta, cohorte, revisión, modelo), con quién o con qué, y de qué tamaño?</li>
<li><b>Resultados principales:</b> los hallazgos clave, con las cifras más importantes si las necesitas.</li>
<li><b>Interpretación:</b> lo que concluyen los autores a partir de esos resultados.</li>
<li><b>Limitaciones:</b> tamaño de la muestra, debilidades del diseño o preguntas abiertas que afectan a cuánto puedes confiar en los hallazgos o generalizarlos.</li>
</ol>
<h2>Separa los resultados de las afirmaciones</h2>
<p>Un error habitual es repetir la afirmación más contundente de los autores como si fuera el resultado. «La intervención mejoró las notas de los exámenes por un margen pequeño pero significativo en un distrito escolar» es un resultado. «La intervención transforma el aprendizaje» es una interpretación. Un resumen cuidadoso recoge ambas cosas y deja claro qué es cada una. Vigila sobre todo el lenguaje causal: un estudio correlacional no puede demostrar que una cosa cause otra, aunque la discusión lo insinúe.</p>
<div class="example"><b>Ejemplo</b><p><i>Original (fragmento de abstract inventado):</i> «Encuestamos a 412 estudiantes universitarios de primer año sobre su sueño y sus calificaciones durante un semestre. Quienes dijeron dormir menos de seis horas entre semana obtuvieron notas medias más bajas que quienes dormían siete horas o más, incluso teniendo en cuenta la carga de asignaturas. Como los datos son autodeclarados y observacionales, no podemos determinar si dormir poco causa peores notas.»</p><p><i>Resumen:</i> En una encuesta de un semestre a 412 estudiantes de primer año, dormir menos entre semana se asoció con notas más bajas, aunque el diseño observacional y basado en datos autodeclarados no permite demostrar causa y efecto.</p></div>
<h2>Extensión y formato</h2>
<p>Para un estado de la cuestión o una bibliografía comentada, el resumen de un artículo suele tener <b>entre 100 y 200 palabras</b>. Para tus propios apuntes funciona bien un formato estructurado: una línea para la pregunta, el método, los resultados, la conclusión y los límites, más la referencia completa. Si tienes que redactar un abstract formal para tu propio trabajo, consulta <a href="/es/guias/como-escribir-un-abstract/">cómo escribir un abstract</a>.</p>
<h2>Errores que debes evitar</h2>
<ul>
<li>Copiar el abstract y llamarlo resumen: es el enfoque de los autores, no el tuyo.</li>
<li>Omitir la muestra o el contexto, que indican hasta dónde se pueden aplicar los hallazgos.</li>
<li>Redondear o transcribir mal las cifras. Cópialas directamente de las tablas.</li>
<li>Ignorar el apartado de limitaciones.</li>
</ul>
<h2>Cuándo ayuda un resumen con IA</h2>
<p>Cuando tienes que filtrar decenas de artículos, pegar el abstract y la discusión en Text Summary te da para cada uno un resumen rápido («Summary»), la idea clave («Highlight») y palabras clave («Keywords»), lo que ayuda a separar lo relevante de lo que no lo es. Para todo lo que vayas a citar, vuelve al artículo original: los resúmenes con IA pueden difuminar la diferencia entre resultados y especulaciones, y pueden equivocarse con las cifras.</p>""",
     faq=[
        ("¿Puedo usar el abstract como resumen?", "No. El abstract está escrito con las palabras y el enfoque de los autores. Reutilizarlo sin comillas es plagio, y además rara vez destaca las limitaciones."),
        ("¿Debo incluir estadísticas en el resumen de un artículo?", "Incluye una o dos cifras que sostengan el hallazgo principal, como el tamaño de la muestra y el efecto, y cópialas exactamente del artículo."),
        ("¿Cómo resumo un artículo que no entiendo del todo?", "Céntrate en la pregunta, el diseño y la conclusión en lenguaje sencillo, busca los términos clave y anota lo que no tienes claro en lugar de adivinar."),
     ],
     related=["how-to-write-an-abstract", "researchers", "check-ai-summaries"]),

dict(key="book-chapter", kind="k1", lang="es", path="/es/resumir/capitulo-de-libro/", emoji="\U0001F4D6",
     title="Cómo resumir un capítulo de un libro: ficción y no ficción",
     desc="Cómo hacer el resumen de un capítulo de un libro para clase o para estudiar: qué mirar en ficción y no ficción, qué extensión darle y una plantilla útil.",
     h1="Cómo resumir un capítulo de un libro",
     intro="Los resúmenes por capítulos convierten un libro largo en algo que puedes repasar en minutos. El enfoque cambia entre novela y no ficción, pero en ambos casos se trata de recoger qué cambia y por qué importa.",
     body="""<h2>Antes de empezar</h2>
<p>Ten claro para qué resumes. Un resumen de capítulo para repasar un examen necesita términos y argumentos clave; uno para un club de lectura necesita trama y personajes; uno para un profesor puede necesitar ambas cosas más pruebas sacadas del texto. Antes de leer con atención, echa un vistazo al título del capítulo, a los encabezados y al primer y último párrafo: a menudo enmarcan todo el capítulo.</p>
<h2>Resumir ficción</h2>
<p>En una novela o un relato, céntrate en <b>qué pasa y qué cambia</b>:</p>
<ul>
<li><b>Hechos:</b> los dos a cuatro momentos de la trama que hacen avanzar la historia. Sáltate las escenas que solo crean ambiente.</li>
<li><b>Personajes:</b> quién interviene y cómo cambian su situación, sus relaciones o lo que entienden.</li>
<li><b>Escenario:</b> solo si cambia o influye en los hechos.</li>
<li><b>Conflicto y punto de giro:</b> ¿qué problema se plantea o se resuelve?</li>
<li><b>Temas o motivos:</b> una línea sobre las ideas que desarrolla el capítulo, si tu clase pide análisis.</li>
</ul>
<p>Escribe en presente («Mara descubre la carta»): en español también es lo habitual para contar el argumento de una obra literaria.</p>
<h2>Resumir no ficción</h2>
<p>En libros de texto, historia, ciencia o empresa, céntrate en <b>el argumento</b>:</p>
<ul>
<li>La idea principal o el propósito del capítulo.</li>
<li>Los conceptos clave y cómo los define el autor.</li>
<li>Las pruebas o ejemplos principales que lo apoyan: uno o dos, no todos.</li>
<li>Cómo se conecta el capítulo con el anterior y cómo prepara el siguiente.</li>
</ul>
<h2>Una plantilla reutilizable</h2>
<ol class="checks">
<li><b>Capítulo y páginas:</b> número, título, intervalo de páginas.</li>
<li><b>Idea principal:</b> una frase.</li>
<li><b>Hechos o ideas clave:</b> de tres a cinco viñetas.</li>
<li><b>Términos, nombres o citas importantes:</b> con número de página.</li>
<li><b>Por qué importa:</b> una frase que lo relacione con el libro entero.</li>
</ol>
<div class="example"><b>Ejemplo</b><p><i>Original (fragmento inventado):</i> «Tomás se había prometido que no volvería al puerto. Pero cuando la radio dio el aviso de tormenta y su hermana no contestó al teléfono, cogió la vieja camioneta y condujo bajo la lluvia, dejando atrás la panadería cerrada y la escuela vacía, hasta que vio su barca todavía amarrada al final del muelle.»</p><p><i>Resumen:</i> A pesar de su promesa, Tomás vuelve al puerto durante una tormenta para buscar a su hermana, cuya barca sigue amarrada en el muelle.</p></div>
<h2>¿Qué extensión debe tener?</h2>
<p>Un resumen de capítulo para tus apuntes suele tener <b>entre 150 y 300 palabras</b>, más o menos media página. Si resumes un libro entero capítulo a capítulo, haz cada resumen breve para que el conjunto siga siendo manejable. En <a href="/es/guias/extension-de-un-resumen/">qué extensión debe tener un resumen</a> encontrarás más reglas prácticas.</p>
<h2>Errores frecuentes</h2>
<ul>
<li>Contar todas las escenas en orden en lugar de elegir las importantes.</li>
<li>Olvidar los números de página, que necesitarás para tus trabajos.</li>
<li>Confundir lo que cree un personaje con lo que defiende el autor.</li>
<li>Hacer un análisis cuando la tarea solo pide un resumen, o al revés.</li>
</ul>
<h2>Usar una app</h2>
<p>Si tienes apuntes escritos o una copia digital de un capítulo que puedes usar, pégala en Text Summary para obtener un resumen rápido («Summary»), la idea más importante («Highlight») y palabras clave («Keywords») para repasar. Compara el resultado con el libro, porque los resúmenes de ficción hechos con IA pueden pasar por alto la ironía, el subtexto o quién dijo qué, y usa tus propios apuntes para todo lo que vayas a entregar.</p>""",
     faq=[
        ("¿Un resumen de capítulo debe incluir citas?", "Normalmente no más de una cita breve e importante, con su número de página. El resto debe ir con tus propias palabras."),
        ("¿Qué tiempo verbal uso para resumir una obra de ficción?", "El presente es lo habitual en español para contar lo que ocurre en una obra literaria: «el protagonista decide», «la familia se muda»."),
        ("¿Cómo resumo un capítulo muy largo?", "Divídelo en secciones, escribe una frase por sección y luego combina y recorta esas frases hasta formar un párrafo."),
     ],
     related=["students", "lecture-notes", "how-to-write-a-summary"]),

dict(key="essay", kind="k1", lang="es", path="/es/resumir/ensayo/", emoji="✍️",
     title="Cómo resumir un ensayo: tesis, argumentos y conclusión",
     desc="Cómo resumir un ensayo con claridad: identifica la tesis, sigue cada argumento, quita los ejemplos y escribe un resumen neutral con la extensión adecuada.",
     h1="Cómo resumir un ensayo",
     intro="Los ensayos se construyen en torno a una tesis y una cadena de argumentos, lo que le da a tu resumen un esqueleto ya hecho. Tu trabajo es mostrar ese esqueleto de forma clara y neutral, con muchas menos palabras.",
     body="""<h2>Encuentra primero la tesis</h2>
<p>La tesis es la afirmación central del ensayo. En los ensayos académicos y de estudiantes suele aparecer al final de la introducción; en ensayos más largos o literarios puede construirse poco a poco y hacerse explícita solo cerca del final. Pregúntate: <b>si el autor solo pudiera decir una frase, ¿cuál sería?</b> Escribe esa frase con tus propias palabras antes de hacer nada más.</p>
<h2>Sigue la línea argumental</h2>
<p>La mayoría de los ensayos avanzan por una serie de ideas que apoyan la tesis. Las frases temáticas al comienzo de los párrafos son la mejor guía. Anota cada razón principal en pocas palabras y fíjate en cómo trata el autor los <b>contraargumentos</b>: un buen resumen menciona si el ensayo aborda una postura contraria y cómo le responde.</p>
<h2>Paso a paso</h2>
<ol class="checks">
<li>Lee el ensayo completo una vez sin tomar notas.</li>
<li>Subraya la tesis y la frase temática de cada párrafo del desarrollo.</li>
<li>Escribe cada idea principal con tus propias palabras, una línea por idea.</li>
<li>Fíjate en la conclusión: ¿repite, amplía o matiza la tesis?</li>
<li>Redacta un párrafo: autor y título, tesis, ideas principales, conclusión.</li>
<li>Quita los ejemplos, las preguntas retóricas y las ideas repetidas.</li>
<li>Vuelve a leer el ensayo para comprobar que no has cambiado su sentido.</li>
</ol>
<h2>Mantén un tono neutral</h2>
<p>Un resumen informa; no juzga. Usa verbos que describan con precisión lo que hace el autor: <i>sostiene, afirma, sugiere, explica, cuestiona, concluye</i>. Evita palabras valorativas como <i>brillantemente</i> o <i>no logra</i>, salvo que la tarea pida una respuesta o una crítica. Atribuye las ideas con regularidad («según el autor...») para que nadie confunda las opiniones del ensayo con las tuyas.</p>
<div class="example"><b>Ejemplo</b><p><i>Original (fragmento inventado):</i> «A menudo se defienden los deberes como una forma de crear disciplina. Sin embargo, en los alumnos más pequeños, las tareas largas pueden quitar tiempo a la lectura por placer, al juego y a la vida familiar, que también enseñan autocontrol. Por eso, los colegios deberían limitar los deberes de primaria a tareas breves y concretas, y reservar los proyectos individuales más largos para los alumnos mayores.»</p><p><i>Resumen:</i> El autor sostiene que en primaria los deberes deberían limitarse a tareas breves y concretas, porque las tareas largas quitan tiempo a actividades que también crean disciplina, y que los proyectos más grandes deberían reservarse para los alumnos mayores.</p></div>
<h2>Extensión</h2>
<p>El resumen de un ensayo estándar suele ocupar <b>un párrafo de 100 a 250 palabras</b>, o entre un 10 y un 25 % del original. Un resumen de una sola frase también es útil: te obliga a formular con precisión la tesis y su razón principal. Para más detalle, consulta <a href="/es/guias/extension-de-un-resumen/">qué extensión debe tener un resumen</a>.</p>
<h2>Errores que debes evitar</h2>
<ul>
<li>Empezar por el contexto en lugar de por la tesis.</li>
<li>Enumerar todos los ejemplos que da el autor.</li>
<li>Copiar frases cambiando unas pocas palabras: sigue estando demasiado cerca del original. Consulta <a href="/es/guias/resumir-sin-plagiar/">cómo resumir sin plagiar</a>.</li>
<li>Añadir tus propios contraargumentos.</li>
</ul>
<h2>Pruébalo con la app</h2>
<p>El ensayo sobre educación de nuestra página de inicio es un ejemplo real: Text Summary lo convirtió en un párrafo de resumen («Summary»), una idea clave de una línea («Highlight») y unas cuantas palabras clave («Keywords»). Ese tipo de resultado sirve para comprobar tu propia lectura: si el «Highlight» de la app no coincide con la tesis que identificaste, vuelve a leer el ensayo para ver por qué. Para los trabajos que se evalúan, escribe tu propio resumen y sigue las normas de tu centro sobre herramientas de IA.</p>""",
     faq=[
        ("¿Dónde está la tesis de un ensayo?", "Casi siempre al final de la introducción, pero a veces en la conclusión o repartida en los primeros párrafos. Busca la afirmación que apoyan todos los párrafos."),
        ("¿Puede un resumen incluir mi opinión?", "No en un resumen puro. Si la tarea es un resumen con comentario, mantén el resumen neutral y pon tu opinión en una sección aparte."),
        ("¿Qué verbos debo usar al resumir un ensayo?", "Verbos neutrales para referir lo que dice el autor, como sostiene, explica, sugiere, defiende, reconoce y concluye."),
     ],
     related=["how-to-write-a-summary", "summary-vs-paraphrase", "students"]),

dict(key="news-story", kind="k1", lang="es", path="/es/resumir/noticia/", emoji="\U0001F5DE️",
     title="Cómo resumir una noticia: el método de las 5 W",
     desc="Cómo resumir una noticia en dos o tres frases con las 5 W y la pirámide invertida, y cómo mantener exactos los hechos, las fuentes y las cifras al hacerlo.",
     h1="Cómo resumir una noticia",
     intro="Las noticias se escriben para que los datos más importantes vayan primero, así que son los textos más fáciles de resumir. El reto está en ser exacto y separar lo que ocurrió de lo que algunos dicen sobre ello.",
     body="""<h2>Aprovecha la pirámide invertida</h2>
<p>La mayoría de las noticias siguen la <b>pirámide invertida</b>: los datos esenciales en el primer o segundo párrafo y, después, los detalles, las declaraciones y el contexto, en orden decreciente de importancia. Eso significa que la entradilla (el primer párrafo) suele contener ya la mayor parte de tu resumen. Léela con atención y luego revisa el resto en busca de cualquier cosa que la cambie o la matice.</p>
<h2>Responde a las 5 W (y la H)</h2>
<div class="table-scroll"><table>
<tr><th>Pregunta</th><th>Qué buscar</th></tr>
<tr><td><b>Quién</b></td><td>Las personas, organizaciones o lugares implicados</td></tr>
<tr><td><b>Qué</b></td><td>El hecho, la decisión o el hallazgo</td></tr>
<tr><td><b>Cuándo</b></td><td>La fecha o el periodo</td></tr>
<tr><td><b>Dónde</b></td><td>El lugar</td></tr>
<tr><td><b>Por qué</b></td><td>La causa o razón que se da, y quién la da</td></tr>
<tr><td><b>Cómo</b></td><td>Cómo ocurrió o cómo funcionará</td></tr>
</table></div>
<p>No todas las noticias responden a las seis. Si el «por qué» se desconoce o está en discusión, dilo en lugar de rellenar el hueco.</p>
<h2>Hechos frente a afirmaciones atribuidas</h2>
<p>El buen periodismo atribuye las afirmaciones: «según la policía», «de acuerdo con el ministerio», «los críticos sostienen». Mantén esa atribución en tu resumen. Escribir «la medida reducirá costes» cuando el artículo dice «el Gobierno afirma que la medida reducirá costes» convierte una afirmación en un hecho. Es el error más común en los resúmenes de noticias, tanto en los escritos por personas como en los generados por IA.</p>
<div class="example"><b>Ejemplo</b><p><i>Original (noticia inventada):</i> «El pleno municipal aprobó el martes, por 7 votos a 2, cerrar la calle Mayor al tráfico los sábados de junio a septiembre. Los concejales afirmaron que el cambio ayudará al comercio local y hará el centro más seguro para los peatones. Algunos comerciantes se opusieron al plan y advirtieron de que los clientes que llegan en coche desde los pueblos cercanos podrían dejar de venir.»</p><p><i>Resumen:</i> El martes, el pleno municipal aprobó por 7 a 2 peatonalizar la calle Mayor los sábados de verano, alegando que beneficiará al comercio y a los peatones, aunque algunos comerciantes temen perder a los clientes que llegan en coche.</p></div>
<h2>¿Qué extensión?</h2>
<p>El resumen de una noticia suele ocupar <b>de una a tres frases</b>, a menudo menos de 60 palabras. En un boletín que recoge varias noticias, lo normal es una frase por noticia con un enlace a la fuente. Para un reportaje largo o un análisis, usa mejor el método para <a href="/es/resumir/articulo/">resumir un artículo</a>.</p>
<h2>Lista de comprobación antes de compartir</h2>
<ol class="checks">
<li>Las cifras, fechas y nombres coinciden exactamente con la noticia.</li>
<li>Las afirmaciones se atribuyen a quien las hizo.</li>
<li>Se mencionan ambas partes si la noticia informa de un conflicto.</li>
<li>Indicas la fuente y la fecha: las noticias cambian rápido.</li>
<li>El enfoque del titular no ha sustituido a lo que la noticia cuenta de verdad.</li>
</ol>
<h2>Errores frecuentes</h2>
<ul>
<li>Resumir el titular en lugar de la noticia.</li>
<li>Eliminar matices como «preliminar», «estimado» o «presunto».</li>
<li>Mezclar información de otras noticias que hayas leído.</li>
</ul>
<h2>Resumir varias noticias a la vez</h2>
<p>Si sigues una noticia en desarrollo o preparas un resumen diario, resume primero cada información por separado y después combínalas. Anota qué hay de nuevo en cada actualización, qué datos anteriores se han corregido y en qué discrepan los distintos medios. Ordena el resumen según lo que más importe a quien lo va a leer, no por hora de publicación, y conserva el enlace y la fecha de cada elemento para que cualquiera pueda consultar la información original.</p>
<h2>Usar una app</h2>
<p>Cuando quieras ponerte al día con textos largos rápidamente, pega el texto en Text Summary para obtener un resumen («Summary»), la idea más importante («Highlight») y palabras clave («Keywords»), y escúchalo con el botón de lectura en voz alta mientras haces otra cosa. Antes de pasárselo a nadie, comprueba nombres, cifras y atribuciones con la noticia original.</p>""",
     faq=[
        ("¿Qué es la entradilla de una noticia?", "La primera frase o el primer párrafo, que normalmente contiene los datos más importantes: quién, qué, cuándo y dónde."),
        ("¿Cuánto puede ocupar como mínimo el resumen de una noticia?", "Una sola frase suele bastar para una noticia sencilla, siempre que responda con exactitud a quién, qué y cuándo."),
        ("¿Debo incluir declaraciones de la noticia?", "Normalmente es mejor parafrasearlas indicando quién las hizo. Cita de forma literal solo si las palabras exactas son noticia en sí mismas."),
     ],
     related=["article", "tldr-meaning", "check-ai-summaries"]),
]

PAGES += [
dict(key="email", kind="k1", lang="es", path="/es/resumir/correo-electronico/", emoji="\U0001F4E7",
     title="Cómo resumir un correo electrónico o un hilo largo",
     desc="Cómo resumir un correo largo o un hilo de respuestas caótico: decisiones, tareas, responsables y plazos en un resumen breve que la gente sí va a leer.",
     h1="Cómo resumir un correo electrónico o un hilo de correos",
     intro="Los correos largos y los hilos con «responder a todos» esconden las pocas cosas que importan: qué se decidió, qué tienes que hacer y para cuándo. Un buen resumen de correo saca a la luz justo eso, en un formato que se lee en diez segundos.",
     body="""<h2>Qué espera el lector de un resumen de correo</h2>
<p>Tanto si te pones al día con un hilo como si se lo reenvías a un compañero que no estaba en copia, las preguntas casi siempre son las mismas:</p>
<ul>
<li><b>¿De qué trata?</b> Una línea de contexto.</li>
<li><b>¿Qué se decidió?</b> Acuerdos, aprobaciones, rechazos.</li>
<li><b>¿Qué sigue pendiente?</b> Preguntas que nadie ha respondido todavía.</li>
<li><b>¿Quién tiene que hacer qué y para cuándo?</b> Tareas con responsable y fecha límite.</li>
</ul>
<h2>Cómo resumir un hilo largo</h2>
<ol class="checks">
<li><b>Lee desde el mensaje más antiguo.</b> Los hilos muestran primero lo más reciente, pero las decisiones se van construyendo con el tiempo.</li>
<li><b>Marca los cambios de postura.</b> Si la fecha límite pasó del viernes al lunes, solo cuenta el último valor, pero anota que cambió.</li>
<li><b>Recoge las tareas</b> a medida que avanzas, con el nombre de la persona que aceptó cada una.</li>
<li><b>Ignora los saludos,</b> las firmas, el texto citado repetido y las respuestas de «¡gracias!».</li>
<li><b>Redacta el resumen</b> con la estructura de abajo.</li>
</ol>
<h2>Un formato de resumen que funciona</h2>
<div class="table-scroll"><table>
<tr><th>Sección</th><th>Contenido</th></tr>
<tr><td>Contexto</td><td>Una frase: el tema y por qué importa ahora</td></tr>
<tr><td>Decisiones</td><td>Lista de viñetas con lo acordado</td></tr>
<tr><td>Tareas</td><td>Tarea - responsable - fecha límite</td></tr>
<tr><td>Preguntas abiertas</td><td>Lo que aún necesita respuesta, y de quién</td></tr>
</table></div>
<p>Pon primero lo más importante. Si el resumen es para tu jefe o jefa, empieza por cualquier decisión que tenga que tomar.</p>
<div class="example"><b>Ejemplo</b><p><i>Original (hilo inventado, condensado):</i> «¿Podemos pasar el taller con el cliente al día 14? / El 14 me va bien, pero la sala está reservada; ¿lo hacemos en línea? / En línea me parece bien, mando una nueva invitación. / Por favor, compartan también las diapositivas actualizadas antes del jueves para que las revise el equipo legal.»</p><p><i>Resumen:</i> El taller con el cliente pasa a hacerse en línea el día 14; Sam envía la nueva invitación y las diapositivas actualizadas deben estar listas el jueves para la revisión legal.</p></div>
<h2>Escribir un resumen al principio de tu propio correo</h2>
<p>Si escribes correos largos, ayuda a quien los lee empezando con un resumen de dos líneas, a veces etiquetado como <b>TL;DR</b> o «Resumen». Plantea primero la petición o la conclusión y deja el detalle para después. Consulta <a href="/es/guias/que-significa-tldr/">qué significa TL;DR y cómo usarlo</a>.</p>
<h2>Errores frecuentes</h2>
<ul>
<li>Informar de una decisión temprana que luego se revirtió.</li>
<li>Tareas sin un responsable con nombre: suelen quedarse sin hacer.</li>
<li>Incluir datos confidenciales al reenviar el resumen a un grupo más amplio.</li>
<li>Que el resumen sea tan largo como el hilo.</li>
</ul>
<h2>Una nota sobre privacidad</h2>
<p>Antes de pegar correos de trabajo en cualquier herramienta en línea o app de IA, revisa la política de tu organización sobre compartir información interna o de clientes. Elimina nombres, direcciones y datos sensibles siempre que puedas.</p>
<h2>Resumir para alguien que se incorpora al hilo</h2>
<p>Cuando reenvíes un hilo largo a un compañero que no estaba en copia, no escribas solo «ver abajo». Añade tres o cuatro líneas encima de los mensajes reenviados: por qué lo incluyes, qué se ha decidido hasta ahora y qué necesitas exactamente de esa persona. Ese pequeño resumen a menudo le ahorra leer cuarenta mensajes y evita reabrir decisiones que el grupo ya tomó.</p>
<h2>Usar una app</h2>
<p>Para boletines largos o mensajes que tengas permiso para procesar, pega el texto en Text Summary en tu iPhone o iPad y obtendrás un resumen («Summary»), la idea más importante («Highlight») y palabras clave («Keywords»); luego copia el resultado en tu respuesta o en tus notas. Comprueba siempre nombres, fechas y compromisos con el correo original antes de actuar.</p>""",
     faq=[
        ("¿Qué extensión debe tener el resumen de un correo?", "Lo bastante corto para leerlo sin desplazarse: normalmente de dos a seis líneas o unas pocas viñetas."),
        ("¿Qué va primero en el resumen de un correo?", "La decisión o la petición que más le importa al lector, seguida de las tareas con responsable y fecha límite."),
        ("¿Es seguro pegar correos de trabajo en una herramienta de IA?", "Depende de las normas de tu empresa. Revisa primero la política y elimina la información personal o confidencial."),
     ],
     related=["meeting-notes", "professionals", "tldr-meaning"]),

dict(key="meeting-notes", kind="k1", lang="es", path="/es/resumir/notas-de-reunion/", emoji="\U0001F5D2️",
     title="Cómo resumir las notas de una reunión (con plantilla)",
     desc="Convierte notas de reunión desordenadas en un resumen claro: decisiones, tareas, responsables, plazos y temas abiertos, con una plantilla para reutilizar.",
     h1="Cómo resumir las notas de una reunión",
     intro="Las notas de una reunión suelen ser un revoltijo de frases a medias, conversaciones paralelas y decisiones enterradas en el medio. Un buen resumen las convierte en un registro breve que le dice a todo el mundo qué se acordó y qué pasa ahora.",
     body="""<h2>Para qué sirve el resumen de una reunión</h2>
<p>Nadie necesita una transcripción. Quienes asistieron quieren confirmar lo que acordaron; quienes no estuvieron quieren saber qué cambió y si tienen tareas nuevas. Tu resumen debería leerse en menos de un minuto y devolver a todos al trabajo sin ambigüedades.</p>
<h2>Una plantilla para reutilizar</h2>
<ol class="checks">
<li><b>Reunión:</b> nombre, fecha, asistentes.</li>
<li><b>Objetivo:</b> una frase sobre por qué se reunieron.</li>
<li><b>Decisiones clave:</b> cada una en una frase clara.</li>
<li><b>Tareas:</b> tarea, responsable, fecha límite.</li>
<li><b>Preguntas abiertas / temas aparcados:</b> asuntos que surgieron pero no se resolvieron.</li>
<li><b>Próxima reunión:</b> fecha y puntos del orden del día que pasan a la siguiente.</li>
</ol>
<h2>Cómo pasar de notas en bruto a un resumen</h2>
<p><b>Hazlo pronto.</b> Escribe el resumen en las horas siguientes, mientras todavía recuerdas qué significan tus abreviaturas.</p>
<p><b>Clasifica, no vuelvas a contar.</b> Repasa las notas pensando en tres colores de subrayador: decisiones, tareas y preguntas abiertas. Todo lo demás (cómo fue la conversación, quién dijo qué primero) normalmente se puede quitar.</p>
<p><b>Haz explícitas las decisiones.</b> Muchas reuniones terminan con un consenso difuso. Escríbelo como una afirmación concreta («Lanzaremos el piloto con dos equipos en marzo») para que quien no esté de acuerdo pueda decirlo ahora.</p>
<p><b>Cada tarea tiene un solo responsable.</b> «Que marketing lo mire» no es una tarea. «Priya redacta el briefing antes del 10 de mayo» sí lo es.</p>
<div class="example"><b>Ejemplo</b><p><i>Notas originales (inventadas):</i> «presupuesto - T3 gasto excesivo en viajes, aprox. 12 % / acordado: congelar viajes no relacionados con clientes hasta sept. / Leo actualiza doc. de política / Ana pregunta por congreso en ago. - sin decidir / próximo seguimiento en 2 semanas»</p><p><i>Resumen:</i> Se congelan los viajes no relacionados con clientes hasta septiembre tras un gasto excesivo de alrededor del 12 % en el tercer trimestre; Leo actualiza la política de viajes y la petición del congreso de agosto queda abierta para el seguimiento de dentro de dos semanas.</p></div>
<h2>Extensión y formato</h2>
<p>La mayoría de los resúmenes de reunión caben en <b>media página</b>. Aquí las viñetas funcionan mejor que los párrafos, porque cada lector busca su propio nombre. Pon en negrita los nombres de los responsables de cada tarea. Envía el resumen a todos los asistentes y a cualquier persona afectada por las decisiones.</p>
<h2>Errores frecuentes</h2>
<ul>
<li>Registrar la discusión con detalle pero dejar las decisiones implícitas.</li>
<li>Asignar tareas a grupos en lugar de a personas.</li>
<li>Olvidar las fechas límite o escribir «lo antes posible».</li>
<li>Incluir comentarios delicados que debían quedarse en la sala.</li>
<li>Enviarlo días después, cuando ya nadie recuerda el contexto.</li>
</ul>
<h2>Resumir transcripciones</h2>
<p>Si tu herramienta de reuniones genera una transcripción, se aplican las mismas reglas, solo que con más ruido. Busca expresiones como «hemos acordado», «vamos a», «¿puedes...?», «para el viernes» o «siguiente paso» para encontrar rápido decisiones y tareas. Revisa las normas de tu organización antes de subir transcripciones a cualquier servicio externo.</p>
<h2>Usar una app</h2>
<p>Si escribes tus notas en el móvil o tienes una transcripción que puedes usar, pégala en Text Summary para obtener rápidamente un resumen («Summary»), el resultado principal en el «Highlight» y unas cuantas palabras clave («Keywords»). Después añade tú las tareas y los responsables: eso requiere criterio humano y conviene confirmarlo con las personas implicadas. Tus resultados anteriores quedan guardados con fecha en «Summary Records», así que es fácil volver a reuniones pasadas.</p>""",
     faq=[
        ("¿Qué diferencia hay entre un acta y un resumen de reunión?", "El acta es un registro formal, a veces obligatorio por normativa, y puede incluir propuestas y votaciones. El resumen es una recapitulación más breve e informal centrada en decisiones y tareas."),
        ("¿Quién debería escribir el resumen de la reunión?", "Idealmente, alguien designado antes de empezar, para que tome notas pensando ya en el resumen."),
        ("¿Debo mencionar a todos los que hablaron?", "Normalmente no. Enumera a los asistentes una vez y nombra a las personas solo cuando sean responsables de una tarea o hayan tomado una decisión."),
     ],
     related=["email", "report", "professionals"]),

dict(key="report", kind="k1", lang="es", path="/es/resumir/informe/", emoji="\U0001F4CA",
     title="Cómo resumir un informe y escribir un resumen ejecutivo",
     desc="Cómo resumir un informe técnico o de empresa y redactar un resumen ejecutivo: conclusiones primero, cifras clave, recomendaciones y lo que necesita quien decide",
     h1="Cómo resumir un informe",
     intro="Los informes se escriben para lectores que no tienen tiempo de leerlos. Tanto si resumes el informe de otra persona como si escribes el resumen ejecutivo del tuyo, el objetivo es el mismo: dar primero a quien decide los hallazgos y las recomendaciones.",
     body="""<h2>Dos situaciones distintas</h2>
<p><b>Resumir un informe que has recibido</b> (por ejemplo, un estudio sectorial o el análisis de una consultora) consiste en extraer lo que importa para tu equipo. <b>Escribir el resumen ejecutivo de tu propio informe</b> consiste en producir una visión general independiente con la que alguien pueda actuar sin leer el resto. Las técnicas se parecen, pero el segundo debe estar completo por sí solo.</p>
<h2>Encuentra rápido lo esencial</h2>
<ol>
<li><b>Lee primero el resumen existente, las conclusiones y las recomendaciones</b>: te muestran hacia dónde va el informe.</li>
<li><b>Comprueba el objetivo y el alcance</b> en la introducción: ¿qué pregunta responde el informe, para quién y en qué periodo?</li>
<li><b>Recorre títulos, gráficos y tablas</b> en busca de los resultados clave.</li>
<li><b>Lee por encima la metodología</b> para saber cuánto peso pueden soportar los hallazgos.</li>
</ol>
<h2>Qué incluye un resumen ejecutivo</h2>
<ol class="checks">
<li><b>Objetivo:</b> la pregunta o el problema que aborda el informe.</li>
<li><b>Hallazgos clave:</b> de tres a cinco, cada uno en una frase, con las cifras más importantes.</li>
<li><b>Conclusiones:</b> qué significan esos hallazgos.</li>
<li><b>Recomendaciones:</b> qué hay que hacer, quién debe hacerlo y qué haría falta.</li>
<li><b>Riesgos o limitaciones:</b> cualquier cosa que pudiera cambiar la conclusión.</li>
</ol>
<p>Empieza por la respuesta. Quien decide quiere conocer la conclusión en el primer párrafo, no después de los antecedentes.</p>
<h2>Extensión</h2>
<p>Un resumen ejecutivo suele ocupar <b>una página o menos</b>, y a menudo alrededor del 5-10 % del informe completo. El resumen de un informe externo para tu propio equipo puede ser todavía más corto: un párrafo y unas cuantas viñetas con referencias de página.</p>
<div class="example"><b>Ejemplo</b><p><i>Original (fragmento de informe inventado):</i> «Las incidencias de atención al cliente aumentaron un 34 % interanual, sobre todo por consultas de facturación tras el lanzamiento del nuevo formato de factura en marzo. El tiempo medio de primera respuesta pasó de 4 a 9 horas. Un piloto en el que se enlazaron las preguntas frecuentes de facturación directamente desde las facturas redujo las incidencias de facturación en aproximadamente una quinta parte en seis semanas.»</p><p><i>Resumen:</i> Las incidencias de soporte subieron un 34 %, principalmente por dudas de facturación tras el cambio de factura de marzo, y el tiempo de respuesta se duplicó con creces; enlazar las preguntas frecuentes desde las facturas redujo esas incidencias en una quinta parte en un piloto de seis semanas, por lo que merece la pena plantear su implantación completa.</p></div>
<h2>Cómo presentar las cifras</h2>
<ul>
<li>Copia las cifras exactamente y conserva sus unidades y periodos.</li>
<li>Redondea de forma coherente y di «aproximadamente» cuando redondees.</li>
<li>Prefiere una comparación con sentido («se duplicó», «un 34 % más que el año pasado») a una lista de números en bruto.</li>
<li>Mantén las advertencias del informe: las estimaciones, las muestras pequeñas y las proyecciones deben indicarse como tales.</li>
</ul>
<h2>Errores frecuentes</h2>
<ul>
<li>Escribir una introducción en lugar de un resumen: los antecedentes no son un hallazgo.</li>
<li>Añadir información que no está en el informe.</li>
<li>Esconder la recomendación al final.</li>
<li>Usar jerga que el lector previsto no conoce.</li>
</ul>
<h2>Resumir un informe para tu propio equipo</h2>
<p>Cuando el informe viene de fuera, añade una línea sobre su relevancia: qué significa para los planes o las decisiones de tu equipo. Incluye la entidad que lo publica, la fecha y las referencias de página para que tus compañeros puedan comprobar los detalles por sí mismos.</p>
<h2>Usar una app para una primera pasada</h2>
<p>Con informes largos que puedas compartir con una herramienta, pegar secciones en Text Summary te da un resumen («Summary»), la idea más importante («Highlight») y palabras clave («Keywords») de cada parte, lo que te ayuda a ver la forma general antes de escribir. Úsalo solo como borrador: comprueba cada cifra con el informe y añade tú las recomendaciones y el contexto que necesitan tus lectores.</p>""",
     faq=[
        ("¿Un resumen ejecutivo es lo mismo que una introducción?", "No. La introducción presenta el informe; el resumen ejecutivo lo condensa entero, incluidos los hallazgos y las recomendaciones."),
        ("¿Cuándo debo escribir el resumen ejecutivo?", "Al final, cuando el informe esté terminado, para que refleje los hallazgos definitivos."),
        ("¿Un resumen ejecutivo debe incluir gráficos?", "Normalmente no, pero una cifra clave sencilla puede ayudar si el resumen ocupa más de una página."),
     ],
     related=["professionals", "meeting-notes", "how-long-should-a-summary-be"]),

dict(key="lecture-notes", kind="k1", lang="es", path="/es/resumir/apuntes-de-clase/", emoji="\U0001F393",
     title="Cómo resumir apuntes de clase para estudiar mejor",
     desc="Cómo resumir tus apuntes de clase para repasar: cuándo hacerlo, qué conservar, cómo añadir preguntas y palabras clave, y cómo repasar de forma eficaz.",
     h1="Cómo resumir apuntes de clase",
     intro="Los apuntes en bruto rara vez sirven de algo un mes después. Resumirlos poco después de clase convierte ideas sueltas en un conjunto compacto con el que de verdad puedes estudiar.",
     body="""<h2>Por qué funciona resumir los apuntes</h2>
<p>Reescribir los apuntes de forma condensada te obliga a decidir qué importa y cómo se conectan las ideas. Ese esfuerzo es precisamente lo útil: es una forma de procesamiento activo que suele fijar mejor el contenido que releer páginas subrayadas. Además, un resumen te deja un documento breve para repasar antes de los exámenes, en lugar de cincuenta páginas de apuntes.</p>
<h2>Cuándo resumir</h2>
<p>Lo ideal es hacerlo <b>en las 24 horas</b> siguientes a la clase, cuando aún puedes completar huecos de memoria. Un resumen corto después de cada clase es mucho más fácil que resumir todo un cuatrimestre la semana antes del examen.</p>
<h2>Paso a paso</h2>
<ol class="checks">
<li><b>Completa primero los huecos.</b> Termina las ideas a medio escribir con las diapositivas, el libro de texto o los apuntes de un compañero.</li>
<li><b>Encuentra la pregunta principal de la clase.</b> ¿Qué intentaba explicar el tema de hoy? Escríbelo arriba.</li>
<li><b>Agrupa los puntos bajo tres a cinco títulos.</b> Las clases se dispersan; tu resumen no debería.</li>
<li><b>Conserva exactas las definiciones, los ejemplos clave y las fórmulas</b>: es lo que se pregunta en los exámenes.</li>
<li><b>Elimina</b> repeticiones, bromas, avisos administrativos y todo lo que ya dominas.</li>
<li><b>Añade preguntas.</b> Convierte cada título en una pregunta que puedas responder de memoria.</li>
<li><b>Haz una lista de palabras clave</b> al final para repasar rápido.</li>
</ol>
<h2>Formatos que funcionan bien</h2>
<div class="table-scroll"><table>
<tr><th>Formato</th><th>Ideal para</th></tr>
<tr><td>Página estilo Cornell (pistas, notas, resumen)</td><td>Casi todas las asignaturas; incluye autoevaluación</td></tr>
<tr><td>Esquema con viñetas</td><td>Clases estructuradas y con muchos datos</td></tr>
<tr><td>Mapa conceptual</td><td>Temas en los que importan las relaciones</td></tr>
<tr><td>Resumen de un párrafo + palabras clave</td><td>Repaso semanal rápido</td></tr>
</table></div>
<p>Encontrarás más sobre estos formatos en <a href="/es/guias/metodos-para-tomar-apuntes/">métodos para tomar apuntes</a>.</p>
<div class="example"><b>Ejemplo</b><p><i>Apuntes originales (inventados):</i> «oferta/demanda - sube precio -> baja demanda (casi todos los bienes) / ¿excepciones? ¿lujo? / elasticidad = cuánto reacciona la demanda / inelástica p. ej. alimentos básicos, medicinas / elástica p. ej. comidas en restaurantes / profe: pregunta de examen sobre elasticidad probable»</p><p><i>Resumen:</i> La demanda suele bajar cuando sube el precio, y la elasticidad mide con qué intensidad reacciona: los bienes esenciales, como los alimentos básicos y las medicinas, son inelásticos, mientras que los prescindibles, como comer en restaurantes, son elásticos.</p></div>
<h2>Errores frecuentes</h2>
<ul>
<li>Pasar los apuntes a limpio sin condensarlos.</li>
<li>Quitar las definiciones y quedarse con impresiones generales.</li>
<li>No ponerte nunca a prueba: un resumen que solo relees es mucho menos eficaz.</li>
<li>Esperar a la semana de exámenes.</li>
</ul>
<h2>Convertir los resúmenes en repaso</h2>
<p>Un resumen solo ayuda si lo usas. Una vez por semana, tapa tu resumen e intenta explicar cada apartado en voz alta o en una hoja en blanco; luego comprueba qué se te escapó. Antes de los exámenes, junta los resúmenes semanales en una visión general por tema y anota cómo se relacionan los temas. Repartir estos repasos cortos a lo largo de varias semanas suele funcionar mucho mejor que releerlo todo al final, y te muestra pronto qué clases necesitas revisar.</p>
<h2>Trabajar con grabaciones</h2>
<p>Si las clases se graban, usa la grabación para completar huecos y comprobar definiciones en lugar de transcribirla entera. Anota las marcas de tiempo de las partes que quieras volver a ver.</p>
<h2>Usar una app</h2>
<p>Si escribes tus apuntes en digital, pegarlos en Text Summary te da un resumen («Summary»), la idea principal de la clase en el «Highlight» y una lista de palabras clave («Keywords»): un buen punto de partida para tus tarjetas de repaso. Los resultados quedan guardados con fecha en «Summary Records», así que puedes encontrar de nuevo el resumen de cada semana. Comprueba que las definiciones y las fórmulas sigan siendo exactas y añade tus propias preguntas: el aprendizaje ocurre cuando haces tú esa parte.</p>""",
     faq=[
        ("¿Qué extensión debe tener el resumen de una clase?", "Más o menos una página o menos por clase. Si ocupa más de la mitad de tus apuntes originales, sigue condensando."),
        ("¿Resumo las diapositivas o mis propios apuntes?", "Ambos: usa las diapositivas para la precisión y tus apuntes para lo que el profesor recalcó o explicó de palabra."),
        ("¿Merece la pena resumir si ya tengo las diapositivas?", "Sí. Las diapositivas son el esquema del profesor; resumir te obliga a entender y conectar tú las ideas."),
     ],
     related=["note-taking-methods", "students", "how-to-find-keywords"]),

dict(key="terms-and-conditions", kind="k1", lang="es", path="/es/resumir/terminos-y-condiciones/", emoji="\U0001F4DC",
     title="Cómo leer y resumir términos y condiciones",
     desc="Consejos para leer y resumir términos y condiciones o políticas de privacidad: qué secciones mirar primero y qué anotar. Consejos generales, no asesoría legal.",
     h1="Cómo leer y resumir términos y condiciones",
     intro="Poca gente lee enteras las condiciones de uso, pero un resumen centrado en las partes que te afectan se hace en pocos minutos. Estos son consejos generales de lectura para ayudarte a entender un documento, no asesoramiento jurídico.",
     body="""<h2>Importante: esto no es asesoramiento jurídico</h2>
<p>Un resumen de términos y condiciones, lo escribas tú o una herramienta, es solo una ayuda para la lectura. Lo que vale es el texto completo, y las leyes cambian de un país a otro. En contratos con consecuencias económicas o legales reales (alquileres, contratos de trabajo, préstamos), lee el documento entero y consulta a un profesional cualificado si algo no está claro.</p>
<h2>Dónde mirar primero</h2>
<p>Las condiciones de uso suelen usar títulos de sección parecidos. Usa la función de búsqueda del navegador para saltar a ellos:</p>
<div class="table-scroll"><table>
<tr><th>Sección</th><th>Qué anotar</th></tr>
<tr><td>Pago, renovación, cancelación</td><td>Cómo se te cobra, si se renueva automáticamente, cómo y cuándo cancelar, reembolsos</td></tr>
<tr><td>Datos y privacidad</td><td>Qué se recoge, cómo se usa, si se comparte o se vende, cómo borrarlo</td></tr>
<tr><td>Tu contenido</td><td>Qué derechos cedes sobre lo que subes</td></tr>
<tr><td>Cambios en las condiciones</td><td>Si pueden cambiarlas sin aviso y cómo se te informa</td></tr>
<tr><td>Rescisión</td><td>Cuándo pueden cerrar tu cuenta y qué pasa con tus datos</td></tr>
<tr><td>Conflictos</td><td>Dónde y cómo se resuelven los desacuerdos</td></tr>
</table></div>
<h2>Un método para resumir</h2>
<ol class="checks">
<li>Anota la fecha y la versión del documento: las condiciones cambian.</li>
<li>Lee las secciones de arriba y escribe una línea en lenguaje sencillo para cada una.</li>
<li>Busca palabras como <i>automáticamente, cargo, comisión, terceros, compartir, conservar, renunciar, rescindir</i>.</li>
<li>Señala cualquier cosa sorprendente o que no esperabas.</li>
<li>Haz una lista de las preguntas que el texto no te ha respondido.</li>
</ol>
<div class="example"><b>Ejemplo</b><p><i>Original (cláusula inventada):</i> «Tu suscripción se renovará automáticamente al final de cada periodo de facturación salvo que la canceles al menos 24 horas antes de que finalice el periodo. La cancelación surte efecto al final del periodo en curso y las cuotas ya abonadas no son reembolsables, salvo cuando lo exija la ley.»</p><p><i>Resumen:</i> La suscripción se renueva sola salvo que la canceles al menos un día antes de que acabe el periodo; cancelar evita la siguiente renovación, pero no devuelve el periodo en curso, salvo que la ley lo exija.</p></div>
<h2>Consejos para pasarlo a lenguaje claro</h2>
<ul>
<li>Traduce las frases jurídicas largas a «puedes / no puedes / ellos pueden / ellos harán».</li>
<li>Conserva las condiciones: «salvo que», «excepto» y «al menos 24 horas» cambian por completo el sentido.</li>
<li>No elimines las excepciones al resumir: a menudo son lo más importante.</li>
<li>Cita la redacción exacta de todo aquello en lo que puedas necesitar apoyarte más adelante.</li>
</ul>
<h2>Errores frecuentes</h2>
<ul>
<li>Fiarte de un resumen en lugar del texto completo cuando hay mucho en juego.</li>
<li>No darte cuenta de que las condiciones remiten a una política de privacidad o a una tabla de tarifas aparte.</li>
<li>Resumir una versión desactualizada.</li>
</ul>
<h2>Comparar dos servicios</h2>
<p>Si estás eligiendo entre apps o servicios, resume las mismas secciones de cada uno en una pequeña tabla: precio y renovación, cancelación, cesión de datos y eliminación de la cuenta. Las diferencias saltan a la vista cuando los resúmenes están uno al lado del otro, y solo tienes que volver al texto completo para los puntos que importan en tu decisión.</p>
<h2>Usar una app</h2>
<p>Pegar una sección larga en Text Summary puede darte un resumen («Summary»), la idea más importante («Highlight») y palabras clave («Keywords») para orientarte antes de leer con atención. Los resúmenes con IA pueden omitir excepciones y condiciones, que en un texto jurídico suelen ser lo esencial, así que confirma siempre cualquier detalle importante en la redacción original.</p>""",
     faq=[
        ("¿Puedo fiarme de un resumen de los términos y condiciones?", "Solo como orientación. Lo que vale es el texto completo y, en acuerdos importantes, deberías leerlo entero o pedir asesoramiento profesional."),
        ("¿Qué parte de las condiciones importa más?", "Para la mayoría de la gente: pagos y cancelación, datos y privacidad, y qué derechos cedes sobre tu contenido."),
        ("¿Cómo sigo los cambios en las condiciones?", "Guarda una copia o anota la fecha y la versión cuando las aceptes, y lee los avisos de actualización cuando lleguen."),
     ],
     related=["check-ai-summaries", "professionals", "how-to-find-keywords"]),
]

PAGES += [
dict(key="students", kind="k2", lang="es", path="/es/para-quien/estudiantes/", emoji="\U0001F392",
     title="Resúmenes para estudiantes: estudia más rápido y recuerda más",
     desc="Cómo usar resúmenes para leer más rápido, repasar mejor y escribir trabajos: técnicas de estudio, consejos para exámenes y uso responsable de resúmenes con IA.",
     h1="Resúmenes para estudiantes",
     intro="Resumir es una de las técnicas de estudio más útiles que puedes desarrollar: te ayuda con las lecturas obligatorias, la preparación de exámenes y la redacción de trabajos. Aquí verás cómo aprovecharla bien, con y sin IA.",
     body="""<h2>Dónde más ayudan los resúmenes</h2>
<ul>
<li><b>Lecturas obligatorias:</b> un resumen breve después de cada artículo o capítulo te evita releerlo entero para recordarlo.</li>
<li><b>Repaso para exámenes:</b> condensar los apuntes de un trimestre en unas pocas páginas te muestra qué dominas y qué no.</li>
<li><b>Trabajos e investigación:</b> resumir tus fuentes facilita mucho comparar autores y construir un argumento propio.</li>
<li><b>Trabajo en grupo:</b> un resumen compartido pone a todo el equipo al día en poco tiempo.</li>
</ul>
<h2>Resume para aprender, no solo para acortar</h2>
<p>El aprendizaje está en el esfuerzo de decidir qué importa y expresarlo con tus propias palabras. Algunos hábitos hacen que ese esfuerzo rinda:</p>
<ol class="checks">
<li><b>Cierra primero el libro.</b> Después de leer una sección, escribe lo que recuerdas y luego compruébalo y corrígelo.</li>
<li><b>Escribe con tus palabras.</b> Si no eres capaz de reformular una idea, probablemente todavía no la entiendes.</li>
<li><b>Añade preguntas.</b> Convierte cada idea principal en una pregunta y ponte a prueba más adelante.</li>
<li><b>Conserva definiciones y fórmulas exactas</b>: son los detalles que puntúan en los exámenes.</li>
<li><b>Repasa con regularidad.</b> Varios repasos cortos repartidos en días y semanas funcionan mejor que una sola sesión larga.</li>
</ol>
<h2>Resúmenes según la asignatura</h2>
<div class="table-scroll"><table>
<tr><th>Asignatura</th><th>Centra tu resumen en</th></tr>
<tr><td>Ciencias</td><td>Definiciones, procesos, causas y efectos, fórmulas</td></tr>
<tr><td>Historia y ciencias sociales</td><td>Hechos, causas, consecuencias, argumentos clave y fechas</td></tr>
<tr><td>Literatura</td><td>Trama, evolución de los personajes, temas, citas clave con número de página</td></tr>
<tr><td>Idiomas</td><td>Ideas principales, vocabulario nuevo, expresiones útiles</td></tr>
</table></div>
<div class="example"><b>Ejemplo</b><p><i>Original (fragmento inventado de un libro de texto):</i> «La fotosíntesis se produce sobre todo en las hojas de las plantas. Con la energía de la luz solar, los cloroplastos transforman el dióxido de carbono del aire y el agua del suelo en glucosa, que la planta utiliza como fuente de energía y para crecer. Como subproducto se libera oxígeno.»</p><p><i>Resumen:</i> En la fotosíntesis, las plantas usan la luz solar para convertir dióxido de carbono y agua en glucosa, que les da energía, y liberan oxígeno.</p></div>
<h2>Cómo usar los resúmenes con IA de forma responsable</h2>
<p>Las herramientas de IA te ahorran tiempo, pero para un estudiante tienen riesgos reales:</p>
<ul>
<li><b>Exactitud:</b> los resúmenes con IA pueden perder matices, mezclar ideas o equivocarse en datos. Comprueba todo lo importante con la fuente.</li>
<li><b>Integridad académica:</b> entregar como propio un resumen escrito por IA puede incumplir las normas de tu centro. Lee la política de tu asignatura y pregunta si tienes dudas.</li>
<li><b>Citas:</b> cita la fuente original que resumiste, no la herramienta. Algunas instituciones piden además que indiques que usaste IA.</li>
<li><b>Aprendizaje:</b> si la IA hace todo el resumen, te saltas justo el paso que te ayuda a recordar.</li>
</ul>
<p>Un buen término medio: escribe primero tu propio resumen y compáralo después con uno hecho por IA para ver qué se te escapó, o usa un resumen con IA para decidir qué lecturas estudiar a fondo.</p>
<h2>Cómo encaja Text Summary</h2>
<p>En el iPhone o el iPad, pega una lectura o tus apuntes escritos en Text Summary y toca «Summarize text». Obtienes un resumen («Summary»), la idea más importante («Highlight») y unas cuantas palabras clave («Keywords»): una forma rápida de comprobar si has entendido el texto o de preparar fichas de repaso. Los resultados anteriores se guardan con su fecha en «Summary Records», así que los resúmenes de todo un trimestre son fáciles de encontrar. Si solo necesitas las frases clave sin la app, prueba el <a href="/es/resumidor-de-textos/">resumidor de textos online</a> gratuito.</p>""",
     faq=[
        ("¿Usar un resumidor es hacer trampa?", "Usarlo para entender un texto suele estar bien; entregar su resultado como trabajo propio a menudo no. Mandan las normas de tu centro, así que revísalas."),
        ("¿Cómo cito algo que he resumido?", "Cita al autor y la obra originales con el estilo que te pidan, igual que harías con una paráfrasis."),
        ("¿Cuál es la mejor forma de repasar con resúmenes?", "Ponte a prueba con preguntas sacadas de tus resúmenes en lugar de limitarte a releerlos, y reparte los repasos en varios días."),
        ("¿Qué extensión deben tener mis resúmenes de estudio?", "La suficiente para repasarlos rápido: más o menos una página por clase o por capítulo es un buen objetivo."),
     ],
     related=["lecture-notes", "summarize-without-plagiarism", "note-taking-methods"]),

dict(key="researchers", kind="k2", lang="es", path="/es/para-quien/investigadores/", emoji="\U0001F9EA",
     title="Resúmenes para investigadores: revisiones bibliográficas",
     desc="Cómo usar resúmenes para cribar artículos, construir una revisión bibliográfica y ordenar tus notas de lectura, y dónde ayudan o fallan los resúmenes con IA.",
     h1="Resúmenes para investigadores",
     intro="Investigar implica leer mucho más de lo que puedes recordar. Un hábito constante de resumir convierte esas lecturas en un recurso consultable y reutilizable para revisiones bibliográficas, propuestas y artículos.",
     body="""<h2>Resúmenes en tres niveles de profundidad</h2>
<p>No todos los artículos merecen el mismo esfuerzo. Muchos investigadores trabajan por capas:</p>
<div class="table-scroll"><table>
<tr><th>Fase</th><th>Resumen</th><th>Objetivo</th></tr>
<tr><td>Cribado</td><td>Una o dos frases</td><td>Decidir si un artículo es relevante</td></tr>
<tr><td>Notas de lectura</td><td>Resumen estructurado de 100-200 palabras</td><td>Recoger pregunta, método, resultados y limitaciones</td></tr>
<tr><td>Síntesis</td><td>Resúmenes temáticos de varios artículos</td><td>Comparar hallazgos, detectar lagunas y construir argumentos</td></tr>
</table></div>
<h2>Una nota estructurada para cada artículo</h2>
<ol class="checks">
<li>Referencia completa y un identificador estable, como el DOI.</li>
<li>Pregunta de investigación u objetivo.</li>
<li>Diseño, muestra y contexto.</li>
<li>Resultados principales, con las cifras clave copiadas tal cual.</li>
<li>Conclusiones de los autores.</li>
<li>Limitaciones: las que señalan ellos y las que ves tú.</li>
<li>Relación con tu proyecto, en una línea.</li>
<li>Palabras clave o etiquetas para encontrarlo después.</li>
</ol>
<p>Los dos últimos puntos son los que más gente se salta y los que más se lamenta haber saltado. Consulta <a href="/es/resumir/articulo-cientifico/">cómo resumir un artículo científico</a> para ver el proceso completo.</p>
<h2>De los resúmenes a la síntesis</h2>
<p>Una revisión bibliográfica no es una lista de resúmenes. Cuando tengas notas de muchos artículos, agrúpalas por tema, método o hallazgo y resume cada grupo: en qué coinciden los estudios, en qué discrepan y por qué podrían diferir (muestra, medidas, contexto). Tus resúmenes individuales son la materia prima; la síntesis es tu aportación.</p>
<div class="example"><b>Ejemplo</b><p><i>Original (resultados inventados de tres estudios):</i> «El estudio A observó que una app de lectura mejoró el vocabulario de niños de 9 años en 8 semanas. El estudio B no encontró diferencias en niños de 12 años en 4 semanas. El estudio C, con adultos, solo halló mejoras en quienes usaron la app a diario.»</p><p><i>Resumen de síntesis:</i> La evidencia sobre las apps de lectura es dispar: las mejoras aparecen en niños más pequeños, con un uso más prolongado o con práctica diaria, lo que sugiere que la edad y la exposición podrían importar más que la propia app.</p></div>
<h2>Dónde ayudan los resúmenes con IA y dónde no</h2>
<p><b>Útiles:</b> para filtrar grandes listas de resultados de búsqueda, captar la idea general de un artículo fuera de tu campo, redactar una primera nota que luego corriges y extraer palabras clave para etiquetar.</p>
<p><b>Arriesgados:</b> para dar cifras exactas, distinguir resultados de especulación, recoger las salvedades metodológicas y cualquier caso en que un matiz sutil cambie el significado. Además, los resúmenes con IA pueden afirmar con seguridad cosas que el artículo no dice. Nunca cites un artículo basándote solo en un resumen.</p>
<p>Revisa las políticas sobre IA de tu institución, de quien financia tu investigación y de las revistas a las que quieres enviar, y no pegues en herramientas externas datos inéditos, confidenciales o de participantes.</p>
<h2>Que tus resúmenes se puedan encontrar</h2>
<p>Un resumen que no encuentras es trabajo perdido. Guarda cada nota con su referencia, idealmente en un gestor bibliográfico o en un único sistema de notas con buscador, y usa etiquetas coherentes para temas, métodos y poblaciones. Añade la fecha en que leíste el artículo y si lo leíste completo o solo lo cribaste. Cuando vuelvas a un tema meses después, esos datos te dirán al instante en qué resúmenes puedes confiar y cuáles requieren volver al artículo.</p>
<h2>Cómo encaja Text Summary</h2>
<p>Para una primera lectura rápida en el móvil o la tableta, pega un abstract, una sección de discusión o tus propias notas en Text Summary. Obtienes un resumen («Summary»), la idea central («Highlight») y palabras clave («Keywords») que pueden convertirse en etiquetas de tu gestor bibliográfico. «Summary Records» guarda cada resultado con su fecha. Úsalos como ayuda para el cribado y verifica todo con el artículo antes de incorporarlo a tu texto.</p>""",
     faq=[
        ("¿Qué nivel de detalle deben tener mis notas de lectura?", "El suficiente para no tener que reabrir el artículo para citar bien su hallazgo principal: normalmente 100-200 palabras con una estructura fija."),
        ("¿Pueden los resúmenes con IA sustituir la lectura del artículo?", "No para nada que vayas a citar o en lo que vayas a apoyarte. Solo sirven para cribar y orientarte."),
        ("¿Cómo organizo los resúmenes para una revisión bibliográfica?", "Etiqueta cada uno con temas y métodos y agrúpalos para comparar hallazgos, en lugar de describir los artículos uno por uno."),
     ],
     related=["research-paper", "how-to-write-an-abstract", "check-ai-summaries"]),

dict(key="professionals", kind="k2", lang="es", path="/es/para-quien/profesionales/", emoji="\U0001F4BC",
     title="Resumir en el trabajo: informes, correos y reuniones",
     desc="Cómo ahorrar tiempo en el trabajo con resúmenes: informar a tu responsable, recapitular reuniones, digerir informes y escribir correos que la gente sí lee.",
     h1="Resúmenes para profesionales",
     intro="En el trabajo, quien sabe decir con claridad lo que importa ahorra tiempo a todos. Los resúmenes te ayudan a digerir informes e hilos de correo más rápido y hacen que tus propias actualizaciones y correos sean mucho más fáciles de aplicar para los demás.",
     body="""<h2>Dónde rinde resumir en el trabajo</h2>
<ul>
<li><b>Informar hacia arriba:</b> responsables y clientes quieren la conclusión primero. Un resumen de tres líneas a menudo decide si alguien leerá tu documento largo.</li>
<li><b>Reuniones:</b> un resumen claro de decisiones y tareas evita repetir reuniones. Consulta <a href="/es/resumir/notas-de-reunion/">cómo resumir notas de reunión</a>.</li>
<li><b>Correo:</b> resumir un hilo largo para un compañero que acaba de incorporarse le ahorra media hora. Consulta <a href="/es/resumir/correo-electronico/">cómo resumir correos</a>.</li>
<li><b>Informes e investigación:</b> convertir un informe sectorial de 40 páginas en media página que tu equipo sí leerá.</li>
<li><b>Traspasos:</b> un resumen del estado de un proyecto es el documento más valioso que puedes dejar antes de unas vacaciones.</li>
</ul>
<h2>Empieza por la conclusión</h2>
<p>Muchas guías de redacción profesional recomiendan poner primero la conclusión o la petición; en inglés se conoce como BLUF, «bottom line up front» (lo esencial, al principio). Compara:</p>
<div class="table-scroll"><table>
<tr><th>Enterrada</th><th>La conclusión primero</th></tr>
<tr><td>«Tras analizar los datos del segundo trimestre de todas las regiones, y después de varias conversaciones con los responsables de ventas, hemos detectado una serie de patrones...»</td><td>«Recomendación: pasar el 15 % del presupuesto de eventos a campañas online. Los datos del segundo trimestre muestran que los contactos online convirtieron el doble y con menor coste.»</td></tr>
</table></div>
<h2>Una estructura rápida para cualquier resumen de trabajo</h2>
<ol class="checks">
<li><b>Conclusión:</b> lo que se concluye, la decisión necesaria o la petición.</li>
<li><b>Por qué:</b> dos o tres datos clave que la respaldan.</li>
<li><b>Próximos pasos:</b> acciones, responsables y fechas.</li>
<li><b>Dónde ampliar:</b> enlace o adjunto con el detalle.</li>
</ol>
<div class="example"><b>Ejemplo</b><p><i>Original (actualización de estado inventada):</i> «Esta semana terminamos de probar el nuevo proceso de pago en Android y encontramos dos problemas menores de diseño, ya corregidos. Las pruebas en iOS empezaron el miércoles y van por la mitad. El proveedor de pagos confirmó que su entorno de pruebas estará en mantenimiento el lunes, así que hemos pasado la prueba final al martes.»</p><p><i>Resumen:</i> El proceso de pago va según lo previsto: Android está probado y corregido, iOS va por la mitad y la prueba final pasa del lunes al martes por el mantenimiento del proveedor de pagos.</p></div>
<h2>Consejos para resúmenes que la gente lee</h2>
<ul>
<li>Escribe para un solo lector. ¿Qué necesita decidir o hacer esa persona?</li>
<li>Da cifras con contexto («un 12 % más que el trimestre pasado»), no números sueltos.</li>
<li>Elimina la jerga que tu lector no comparte.</li>
<li>Que quepa en una pantalla.</li>
</ul>
<h2>Resúmenes con IA en el trabajo</h2>
<p>La IA puede darte un primer borrador rápido, pero sigues siendo responsable de lo que envías. Comprueba cifras, nombres y compromisos con la fuente y sigue la política de tu organización sobre qué documentos se pueden pegar en herramientas externas: los datos de clientes, personales y confidenciales a menudo no se pueden.</p>
<h2>Resúmenes en presentaciones</h2>
<p>El mismo principio vale para las diapositivas. Abre con una sola diapositiva que exponga la conclusión y la recomendación, y usa el resto como evidencia. Si alguien de dirección solo tiene cinco minutos, esa primera diapositiva es toda tu presentación: asegúrate de que se sostiene por sí sola y termina con un breve repaso de decisiones y próximos pasos.</p>
<h2>Cómo encaja Text Summary</h2>
<p>Cuando tengas un artículo largo, una sección de un informe o una newsletter que leer entre reunión y reunión, pégalo en Text Summary en tu iPhone o iPad. El resumen («Summary»), la idea más importante («Highlight») y las palabras clave («Keywords») te dan lo esencial en segundos, el botón de lectura en voz alta te permite escucharlo mientras te desplazas y «Summary Records» guarda los resultados anteriores con su fecha. Reescribe el resultado con tus palabras antes de compartirlo.</p>""",
     faq=[
        ("¿Qué significa BLUF?", "Son las siglas en inglés de «bottom line up front»: empezar por la conclusión, la recomendación o la petición y dar después los detalles."),
        ("¿Qué extensión debe tener un resumen para mi responsable?", "Lo ideal es que se lea en menos de un minuto: unas pocas líneas o viñetas, con un enlace al documento completo."),
        ("¿Puedo pegar documentos de la empresa en herramientas de IA?", "Solo si la política de tu organización lo permite. Si dudas, pregunta y elimina los datos confidenciales."),
     ],
     related=["report", "email", "meeting-notes"]),

dict(key="writers", kind="k2", lang="es", path="/es/para-quien/escritores/", emoji="\U0001F58B️",
     title="Resúmenes para escritores: sinopsis, contracubiertas y fuentes",
     desc="Cómo usan los resúmenes escritores y blogueros: pitch de una línea, sinopsis, texto de contracubierta, meta descripción, notas de documentación y revisión.",
     h1="Resúmenes para escritores",
     intro="Quien escribe resume todo el tiempo: al presentar una historia, condensar la documentación, redactar una contracubierta o una meta descripción, o comprobar si un borrador transmite de verdad su idea. Cada caso pide un tipo de resumen algo distinto.",
     body="""<h2>Los resúmenes que necesita un escritor</h2>
<div class="table-scroll"><table>
<tr><th>Tipo</th><th>Extensión habitual</th><th>Objetivo</th></tr>
<tr><td>Logline o pitch de una línea</td><td>Una frase</td><td>Decir de qué trata la obra y por qué interesa</td></tr>
<tr><td>Sinopsis</td><td>A menudo una o dos páginas para una novela, pero sigue las indicaciones de cada agente</td><td>Mostrar la historia completa, final incluido</td></tr>
<tr><td>Texto de contracubierta</td><td>Unas 100-200 palabras</td><td>Enganchar al lector sin destripar el final</td></tr>
<tr><td>Entradilla o subtítulo de un artículo</td><td>Una o dos frases</td><td>Decir al lector qué va a obtener del texto</td></tr>
<tr><td>Meta descripción</td><td>Unos 150-160 caracteres</td><td>Resumir una página web para los resultados de búsqueda</td></tr>
</table></div>
<p>Fíjate en la diferencia entre sinopsis y contracubierta: la sinopsis lo revela todo, incluido el final; la contracubierta vende la premisa y se guarda el desenlace.</p>
<h2>Resume tu propio borrador</h2>
<p>Una de las mejores pruebas de revisión es escribir un resumen breve de tu borrador <b>sin mirarlo</b>. Si te cuesta, puede que el texto aún no tenga un centro claro. Después compara el resumen con el borrador: cada sección debería servir a la idea que acabas de anotar. Las que no lo hacen son candidatas a desaparecer.</p>
<p>Otra prueba útil es pasar el borrador por un resumidor y ver qué devuelve. Si la idea principal o las frases clave no coinciden con lo que crees que trata tu texto, puede que los lectores tampoco capten tu idea.</p>
<h2>Resúmenes para documentarte</h2>
<ol class="checks">
<li>Resume cada fuente con tus palabras mientras lees, con la referencia completa.</li>
<li>Marca con claridad las citas literales para no confundirlas nunca después con tu paráfrasis.</li>
<li>Anota números de página o URL y la fecha de consulta.</li>
<li>Escribe una línea sobre cómo encaja la fuente en tu texto.</li>
</ol>
<p>Separar citas y resúmenes desde el principio es la forma más sencilla de evitar un plagio accidental. Consulta <a href="/es/guias/resumir-sin-plagiar/">cómo resumir sin plagiar</a>.</p>
<div class="example"><b>Ejemplo</b><p><i>Original (premisa inventada):</i> «Tras la muerte de su abuelo, una ingeniera de sonido hereda su colección de viejas grabaciones en cinta y descubre que una de ellas recoge una conversación sobre el incendio que destruyó el molino del pueblo cincuenta años atrás, un incendio que a todos les dijeron que fue accidental.»</p><p><i>Pitch de una línea:</i> Una ingeniera de sonido encuentra entre las cintas de su difunto abuelo una grabación que sugiere que el famoso incendio del molino de su pueblo no fue un accidente.</p></div>
<h2>Consejos para resúmenes ajustados</h2>
<ul>
<li>Usa sustantivos concretos y verbos en voz activa; los adjetivos son lo primero que se va.</li>
<li>Nombra el conflicto o la pregunta central.</li>
<li>En un pitch, deja claro qué está en juego.</li>
<li>Cuenta: usa un <a href="/es/contador-de-palabras/">contador de palabras y caracteres</a> cuando haya un límite estricto.</li>
</ul>
<h2>Resumir entrevistas y fuentes</h2>
<p>Después de una entrevista, escribe un resumen breve mientras la tienes fresca: las tres cosas más importantes que dijo la persona, los datos que debes verificar y las mejores citas literales con su marca de tiempo. Señala con claridad qué líneas son citas y cuáles tu paráfrasis. Así redactarás más rápido y evitarás citar mal a alguien más adelante.</p>
<h2>Cómo encaja Text Summary</h2>
<p>Pega un borrador, la transcripción de una entrevista o tus notas de documentación en Text Summary en el iPhone o el iPad para ver un resumen («Summary»), la idea más importante («Highlight») y palabras clave («Keywords»). El «Highlight» es una comprobación práctica de si tu idea principal se percibe, y las palabras clave pueden sugerirte etiquetas o términos de búsqueda. Úsalo como espejo, no como negro: tu pitch y tu contracubierta deben seguir sonando a ti.</p>""",
     faq=[
        ("¿Qué diferencia hay entre una sinopsis y un texto de contracubierta?", "La sinopsis resume toda la historia, final incluido, normalmente para agentes o editoriales. La contracubierta es un texto promocional que engancha al lector sin revelar el desenlace."),
        ("¿Cuánto mide una meta descripción?", "Los buscadores suelen mostrar unos 150-160 caracteres, así que intenta que el resumen quede completo dentro de ese margen."),
        ("¿Cómo me ayuda resumir a la hora de corregir?", "Si no puedes resumir tu borrador en una o dos frases, quizá su enfoque no está claro; las secciones que no sirven a ese resumen a menudo pueden eliminarse."),
     ],
     related=["tldr-meaning", "summary-vs-paraphrase", "how-to-find-keywords"]),

dict(key="teachers", kind="k2", lang="es", path="/es/para-quien/docentes/", emoji="\U0001F34E",
     title="Enseñar a resumir: actividades y consejos para docentes",
     desc="Cómo enseñar a hacer resúmenes: actividades para el aula, una rúbrica sencilla, apoyos para distintos niveles y cómo hablar de los resumidores con IA en clase.",
     h1="Resúmenes para docentes",
     intro="Resumir es una competencia básica de lectura y escritura, y a menudo resulta más difícil de lo que el alumnado espera. Estas ideas te ayudan a enseñarla paso a paso y a hablar con franqueza en clase sobre los resumidores con IA.",
     body="""<h2>Por qué al alumnado le cuestan los resúmenes</h2>
<p>Es habitual que copien frases, incluyan todos los detalles, añadan su opinión o se les escape por completo la idea principal. En el fondo se trata de dos habilidades: <b>identificar lo importante</b> y <b>expresarlo con otras palabras</b>. Enseñarlas por separado ayuda.</p>
<h2>Actividades para el aula</h2>
<ol class="checks">
<li><b>Ponle titular:</b> el alumnado escribe un titular de ocho palabras o menos para un párrafo. Les obliga a encontrar la idea principal.</li>
<li><b>Resumen menguante:</b> resumir un texto en 50 palabras, luego en 25 y luego en 10. Comentad qué se ha eliminado en cada paso.</li>
<li><b>Mantener, eliminar, combinar:</b> entrega un párrafo y pide que marquen cada frase como esencial, de apoyo o prescindible.</li>
<li><b>Alguien-Quería-Pero-Entonces-Al final:</b> un esquema clásico para textos narrativos (adaptado del inglés «Somebody-Wanted-But-So-Then») que guía a los más pequeños por personaje, objetivo, problema, solución y desenlace.</li>
<li><b>Esconde el texto:</b> leen, cierran el libro y escriben lo que recuerdan; después lo comprueban y corrigen.</li>
<li><b>Compara resúmenes:</b> muestra dos o tres resúmenes del mismo texto y deja que decidan cuál es mejor y por qué.</li>
</ol>
<h2>Una rúbrica sencilla</h2>
<div class="table-scroll"><table>
<tr><th>Criterio</th><th>Resumen sólido</th></tr>
<tr><td>Idea principal</td><td>Expone la idea central con exactitud y al principio</td></tr>
<tr><td>Apoyos clave</td><td>Incluye los puntos importantes, no los detalles menores</td></tr>
<tr><td>Palabras propias</td><td>Está parafraseado; cualquier cita está marcada y referenciada</td></tr>
<tr><td>Neutralidad</td><td>Sin opinión personal; las ideas se atribuyen al autor</td></tr>
<tr><td>Concisión</td><td>Respeta el límite de extensión, sin repeticiones</td></tr>
</table></div>
<div class="example"><b>Ejemplo</b><p><i>Original (texto de clase inventado):</i> «Las abejas son importantes para muchos cultivos. Al ir de flor en flor recogiendo néctar, transportan polen, que las plantas necesitan para producir frutos y semillas. Cuando disminuye el número de abejas, los agricultores pueden obtener cosechas más pequeñas.»</p><p><i>Modelo de resumen para el alumnado:</i> Las abejas ayudan a los cultivos al llevar polen de una flor a otra, por lo que menos abejas pueden significar cosechas más pequeñas.</p></div>
<h2>Hablar de los resumidores con IA</h2>
<p>El alumnado se encontrará con resumidores con IA tanto si se permiten en tu clase como si no. Algunas conversaciones útiles:</p>
<ul>
<li><b>Deja clara la norma</b> en cada tarea: permitido, permitido indicándolo o no permitido.</li>
<li><b>Analizad juntos lo que produce la IA.</b> Pide que comparen un resumen con IA con la fuente y busquen qué falta, qué está distorsionado o qué se ha añadido. Así se entrena justo el criterio que exige un resumen.</li>
<li><b>Evalúa el proceso</b> además del producto: anotaciones, borradores y reflexiones muestran comprensión.</li>
<li><b>Habla de las citas:</b> la fuente siempre es el autor original, haya ayudado la herramienta que haya ayudado.</li>
</ul>
<h2>Atención a la diversidad</h2>
<p>Para lectores más jóvenes o menos seguros, ofrece comienzos de frase («El texto trata principalmente de...», «El autor explica que...») y textos más cortos con una estructura clara. Para el alumnado avanzado, usa textos argumentativos con contraargumentos o pide resúmenes de una extensión fija.</p>
<h2>Cómo dar feedback sobre resúmenes</h2>
<p>Un feedback centrado funciona mejor que marcar cada error. Pide que subrayen la frase con la idea principal y revísala primero; si está mal, el resto también lo estará. Luego señala las expresiones copiadas y las opiniones que se hayan colado. Hacer que revisen un resumen a partir de tus comentarios enseña más que escribir varios nuevos.</p>
<h2>Cómo encaja Text Summary</h2>
<p>En un iPhone o un iPad, Text Summary genera un resumen («Summary»), la idea más importante («Highlight») y palabras clave («Keywords») a partir de cualquier texto pegado. Ese resultado en tres partes puede servir de punto de partida en clase: ¿coincide el «Highlight» con la idea principal que encontró tu alumnado? ¿Son las palabras clave las adecuadas? Usado para comparar y debatir, refuerza la habilidad en lugar de sustituirla. Sigue las políticas de tu centro sobre el uso de herramientas de IA por parte del alumnado.</p>""",
     faq=[
        ("¿A qué edad se puede aprender a resumir?", "El recuento sencillo empieza pronto; el resumen estructurado de textos informativos suele enseñarse en los últimos cursos de primaria y se perfecciona en secundaria."),
        ("¿Cómo evito que copien frases?", "Pide que escriban el resumen con el texto oculto y que comprueben la exactitud después."),
        ("¿Se debe permitir al alumnado usar resumidores con IA?", "Depende de la política de tu centro y de tus objetivos de aprendizaje. Dejarlo claro en cada tarea funciona mejor que una norma general."),
     ],
     related=["how-to-write-a-summary", "check-ai-summaries", "students"]),

dict(key="language-learners", kind="k2", lang="es", path="/es/para-quien/estudiantes-de-idiomas/", emoji="\U0001F30D",
     title="Resúmenes para estudiantes de idiomas: lee y escribe mejor",
     desc="Cómo usar resúmenes al aprender un idioma: leer textos más largos, ampliar vocabulario y practicar la escritura, con consejos por nivel y expresiones útiles.",
     h1="Resúmenes para estudiantes de idiomas",
     intro="Resumir es un ejercicio muy eficaz cuando aprendes un idioma: combina comprensión lectora, vocabulario y escritura en una sola tarea. Además, es un tipo de pregunta habitual en muchos exámenes de idiomas.",
     body="""<h2>Por qué resumir te ayuda a aprender</h2>
<ul>
<li><b>Comprensión:</b> no puedes resumir lo que no has entendido, así que te muestra con sinceridad dónde están tus lagunas.</li>
<li><b>Vocabulario:</b> reformular ideas te obliga a usar sinónimos y estructuras nuevas.</li>
<li><b>Escritura:</b> un resumen es una práctica de escritura breve y centrada con un modelo claro: el texto original.</li>
<li><b>Exámenes:</b> muchos exámenes de idiomas y de acceso a la universidad incluyen resúmenes o tareas integradas de lectura y escritura.</li>
</ul>
<h2>Un método para estudiantes de idiomas</h2>
<ol class="checks">
<li><b>Elige bien el texto.</b> Un poco por encima de tu nivel y lo bastante corto para leerlo dos veces.</li>
<li><b>Primera lectura: solo la idea general.</b> Sin diccionario. ¿De qué trata?</li>
<li><b>Segunda lectura: los detalles.</b> Busca solo las palabras que necesitas para entender las ideas principales.</li>
<li><b>Encuentra la idea principal</b> y escríbela en una frase sencilla.</li>
<li><b>Escribe el resumen</b> con el texto cerrado, con frases de las que estés seguro.</li>
<li><b>Compara y corrige.</b> Comprueba el significado con el texto y la gramática con un profesor, un compañero o una obra de consulta.</li>
<li><b>Lleva una lista de vocabulario</b> con las palabras y expresiones nuevas que hayas usado.</li>
</ol>
<h2>Expresiones útiles para resumir en inglés</h2>
<p>Si el idioma que aprendes es el inglés, estas fórmulas te servirán en casi cualquier resumen:</p>
<div class="table-scroll"><table>
<tr><th>Función</th><th>Expresiones</th></tr>
<tr><td>Presentar el texto</td><td>The article / text is about... ; In this essay, the author...</td></tr>
<tr><td>Exponer ideas</td><td>The author argues / explains / suggests / points out that...</td></tr>
<tr><td>Añadir una idea</td><td>She also notes that... ; In addition, ...</td></tr>
<tr><td>Contrastar</td><td>However, ... ; On the other hand, ...</td></tr>
<tr><td>Concluir</td><td>The author concludes that... ; Overall, the text shows...</td></tr>
</table></div>
<div class="example"><b>Ejemplo</b><p><i>Original (texto inventado):</i> «Mucha gente cree que aprender un idioma de adulto es casi imposible. En realidad, al principio los adultos suelen aprender gramática y vocabulario más rápido que los niños, porque pueden usar estrategias y estudiar de forma deliberada. La ventaja de los niños está sobre todo en la pronunciación a largo plazo.»</p><p><i>Resumen:</i> El texto explica que los adultos pueden aprender idiomas bien y que al principio suelen avanzar más rápido que los niños, aunque estos acostumbran a lograr mejor pronunciación a largo plazo.</p></div>
<h2>Consejos por nivel</h2>
<p><b>Principiante:</b> resume textos muy cortos en dos o tres frases sencillas. En esta fase no pasa nada por usar algunas palabras del texto.</p>
<p><b>Intermedio:</b> intenta reformular la mayoría de las ideas, usa conectores y respeta un límite de palabras.</p>
<p><b>Avanzado:</b> resume con precisión textos argumentativos, con verbos neutros para atribuir ideas y sin opinión personal.</p>
<h2>Errores habituales de quienes aprenden un idioma</h2>
<ul>
<li>Traducir palabra por palabra mentalmente en lugar de pensar en el significado.</li>
<li>Copiar expresiones largas porque suenan correctas, lo que oculta lo que de verdad has entendido.</li>
<li>Añadir opiniones con «yo creo», algo que no corresponde a un resumen.</li>
<li>Olvidar los conectores, de modo que el resumen parece una lista.</li>
<li>Escribir demasiado: elige las ideas principales, para y revisa la gramática.</li>
</ul>
<h2>Usar una app para comprobar tu resumen</h2>
<p>La interfaz de la app Text Summary está en inglés. Si estudias inglés, después de escribir tu propio resumen puedes pegar el texto original en inglés en la app y comparar tu versión con su resumen («Summary»), la idea más importante («Highlight») y las palabras clave («Keywords»). ¿Encontraste la misma idea principal? ¿Hay entre las palabras clave alguna que deberías aprender? El botón de lectura en voz alta también te permite escuchar el resumen, algo útil para la comprensión oral y la pronunciación. Haz primero tu propio resumen: ahí es donde se aprende.</p>""",
     faq=[
        ("¿Debo resumir en mi lengua materna o en el idioma que aprendo?", "Para practicar el idioma, escribe en el idioma que estás aprendiendo. Resumir un texto extranjero en tu propia lengua puede servir para comprobar la comprensión, pero es otra habilidad."),
        ("¿Puedo copiar palabras del original?", "En el nivel principiante, copiar algo está bien. A medida que avances, intenta reformular y conserva solo los términos clave que no tengan un sinónimo sencillo."),
        ("¿Con qué frecuencia debo practicar el resumen?", "Un resumen breve varias veces por semana desarrolla la habilidad más rápido que una sola sesión larga."),
     ],
     related=["summary-vs-paraphrase", "how-to-write-a-summary", "how-to-find-keywords"]),
]

PAGES += [
dict(key="how-to-write-a-summary", kind="k3", lang="es", path="/es/guias/como-hacer-un-resumen/", emoji="\U0001F9ED",
     title="Cómo hacer un resumen: 7 pasos con ejemplo",
     desc="Cómo hacer un resumen en siete pasos: lee buscando la idea principal, detecta las ideas clave, escribe con tus palabras y revísalo. Con ejemplo y errores.",
     h1="Cómo hacer un resumen",
     intro="Un resumen es una versión breve y fiel de la idea principal y las ideas clave de un texto, escrita con tus propias palabras. El método que verás aquí sirve para casi todo, desde una noticia hasta un capítulo de un libro de texto.",
     body="""<h2>Qué hace que un resumen sea bueno</h2>
<p>Un buen resumen es <b>fiel</b> (no cambia el sentido), <b>completo</b> (recoge la idea principal y las ideas secundarias clave), <b>conciso</b> (sin ejemplos, repeticiones ni detalles menores), <b>objetivo</b> (sin tus opiniones) y está escrito con <b>tus propias palabras</b>. Tiene que entenderse sin haber leído el original.</p>
<h2>Siete pasos</h2>
<ol class="checks">
<li><b>Ten claro el propósito y el límite.</b> ¿Para quién es el resumen y cuánto puede ocupar?</li>
<li><b>Lee el texto completo una vez</b> para entenderlo en conjunto. Todavía no tomes notas.</li>
<li><b>Encuentra la idea principal.</b> Pregúntate: ¿qué es lo único que el autor quiere que entienda? Escríbelo en una frase.</li>
<li><b>Identifica las ideas clave.</b> Vuelve a leer y marca las ideas que sostienen la principal; normalmente hay una por sección o grupo de párrafos.</li>
<li><b>Escribe sin mirar.</b> Cierra el texto y escribe la idea principal y después las ideas clave con tus palabras. Así evitas copiar.</li>
<li><b>Ajusta la extensión y la fluidez.</b> Elimina lo que no sea esencial, une ideas relacionadas y añade conectores.</li>
<li><b>Compáralo con el original.</b> ¿Cada afirmación es correcta? ¿Has añadido algo que no está? ¿Las expresiones literales van entre comillas y con su cita?</li>
</ol>
<h2>Cómo empezar un resumen</h2>
<p>En resúmenes académicos o formales, la primera frase suele nombrar al autor, el título y la idea principal:</p>
<ul>
<li>«En <i>Título</i>, Autor sostiene que...»</li>
<li>«El artículo <i>Título</i> (año), de Autor, explica cómo...»</li>
<li>«Este informe de Organización concluye que...»</li>
</ul>
<p>En apuntes o resúmenes informales, empieza directamente por la idea principal.</p>
<h2>Qué dejar fuera</h2>
<div class="table-scroll"><table>
<tr><th>Normalmente se elimina</th><th>Por qué</th></tr>
<tr><td>Ejemplos, historias, anécdotas</td><td>Ilustran una idea; quédate con la idea</td></tr>
<tr><td>Repeticiones</td><td>El autor puede decir lo mismo de varias formas</td></tr>
<tr><td>Estadísticas detalladas</td><td>Conserva solo la cifra que sostiene la conclusión</td></tr>
<tr><td>Citas largas</td><td>Parafrasea; cita solo lo que no se puede reformular</td></tr>
<tr><td>Tu opinión</td><td>Va en un comentario o una reseña, no en un resumen</td></tr>
</table></div>
<div class="example"><b>Ejemplo</b><p><i>Original (fragmento inventado):</i> «Las bibliotecas ya no son solo lugares para pedir libros prestados. Muchas prestan herramientas, ofrecen internet gratis y organizan cursos sobre todo tipo de temas, desde cómo buscar empleo hasta programación. Para quien no tiene ordenador en casa, la biblioteca puede ser el único sitio donde rellenar formularios en línea o buscar trabajo. A medida que los servicios pasan a internet, estas funciones son cada vez más importantes, no menos.»</p><p><i>Resumen:</i> Las bibliotecas han ido más allá del préstamo de libros y ofrecen acceso a internet, cursos y otros servicios, cada vez más necesarios para quienes no tienen ordenador en casa ahora que tantos trámites se hacen en línea.</p></div>
<h2>Errores frecuentes</h2>
<ul>
<li>Seguir el texto párrafo a párrafo y acabar con una copia recortada.</li>
<li>Cambiar unas pocas palabras de las frases originales (demasiado cerca de la fuente).</li>
<li>No ver la idea principal porque el texto empieza con una anécdota.</li>
<li>Añadir interpretaciones, juicios o información externa.</li>
<li>No respetar el límite de palabras.</li>
</ul>
<h2>Herramientas que ayudan</h2>
<p>Un <a href="/es/contador-de-palabras/">contador de palabras</a> te ayuda a ajustarte al límite, y nuestro <a href="/es/resumidor-de-textos/">resumidor de textos online</a> gratuito te muestra qué frases concentran más información, un buen mapa para el paso 4. Si quieres un borrador nuevo con IA en el iPhone o el iPad, Text Summary te devuelve un resumen («Summary»), la idea más importante («Highlight») y palabras clave («Keywords»); compáralo con el tuyo y contrástalo con la fuente. Si el resumen es para clase, sigue las normas de tu centro sobre herramientas de IA.</p>""",
     faq=[
        ("¿Cómo encuentro la idea principal de un texto?", "Fíjate en el título, la introducción y la conclusión, y pregúntate qué apoya cada párrafo. Intenta expresarla en una sola frase."),
        ("¿Puede un resumen incluir citas?", "Una cita breve está bien si es imprescindible y va referenciada, pero la mayor parte del resumen debe estar escrita con tus palabras."),
        ("¿Un resumen debe tener conclusión?", "Debe incluir la conclusión del autor. No necesita un párrafo final propio con tus conclusiones."),
        ("¿Qué tiempo verbal debo usar?", "Lo habitual es el presente para contar lo que dice un texto: el autor sostiene, el estudio concluye."),
     ],
     related=["how-long-should-a-summary-be", "summary-vs-paraphrase", "summarize-without-plagiarism"]),

dict(key="summary-vs-paraphrase", kind="k3", lang="es", path="/es/guias/diferencia-entre-resumen-y-parafrasis/", emoji="\U0001F501",
     title="Diferencia entre resumen, paráfrasis y cita (con ejemplos)",
     desc="Diferencia entre resumen y paráfrasis: qué es cada uno, cuánto debe ocupar, cuándo usarlo y cómo citarlo, con ejemplos lado a lado y una tabla comparativa.",
     h1="Diferencia entre resumen y paráfrasis (y cita)",
     intro="Resumir, parafrasear y citar son las tres formas de usar las ideas de otra persona en lo que escribes. Se diferencian en extensión, redacción y propósito, y las tres necesitan una referencia.",
     body="""<h2>La respuesta corta</h2>
<p>Un <b>resumen</b> condensa las ideas principales de un texto completo, o de una parte amplia, en una versión mucho más breve y con tus palabras. Una <b>paráfrasis</b> reformula un fragmento concreto con tus palabras y con un nivel de detalle parecido, así que suele ocupar más o menos lo mismo que el original. Una <b>cita</b> reproduce las palabras exactas entre comillas.</p>
<h2>Comparación lado a lado</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Resumen</th><th>Paráfrasis</th><th>Cita</th></tr>
<tr><td>Abarca</td><td>Las ideas principales de un texto o sección</td><td>Un fragmento o una idea</td><td>Las palabras exactas</td></tr>
<tr><td>Extensión</td><td>Mucho más breve que el original</td><td>Más o menos la misma</td><td>Idéntica</td></tr>
<tr><td>Redacción</td><td>Tuya</td><td>Tuya</td><td>La del autor, entre comillas</td></tr>
<tr><td>Detalle</td><td>Solo las ideas principales</td><td>Todas las ideas del fragmento</td><td>Todo</td></tr>
<tr><td>¿Hay que citar la fuente?</td><td>Sí</td><td>Sí</td><td>Sí, a menudo con número de página</td></tr>
</table></div>
<h2>El mismo fragmento de tres formas</h2>
<div class="example"><b>Ejemplo</b><p><i>Original (fragmento inventado):</i> «El teletrabajo ha dado a muchos empleados más control sobre sus horarios, pero también ha difuminado la frontera entre el trabajo y el hogar. Sin un trayecto que marque el final de la jornada, algunas personas acaban revisando mensajes hasta bien entrada la noche, lo que les dificulta descansar.»</p><p><i>Resumen:</i> El teletrabajo aporta flexibilidad, pero puede dificultar la desconexión.</p></div>
<p><b>Paráfrasis:</b> Trabajar desde casa permite a muchas personas decidir cuándo trabajan, aunque también puede mezclar su vida profesional y la personal. Como no hay un viaje de vuelta que cierre la jornada, algunos empleados siguen leyendo mensajes de trabajo por la noche y les cuesta recuperarse.</p>
<p><b>Cita:</b> El autor señala que el teletrabajo «también ha difuminado la frontera entre el trabajo y el hogar».</p>
<h2>Cuándo usar cada uno</h2>
<ul>
<li><b>Resume</b> cuando necesites lo esencial de una fuente: para dar contexto, para un estado de la cuestión o para comparar autores.</li>
<li><b>Parafrasea</b> cuando una idea o explicación concreta sea importante y quieras explicarla en detalle con tu propia voz.</li>
<li><b>Cita</b> cuando importe la redacción exacta: una definición, una frase llamativa o un lenguaje que estás analizando.</li>
</ul>
<p>La mayor parte de la escritura académica se apoya sobre todo en el resumen y la paráfrasis, y usa las citas con moderación.</p>
<h2>El «patchwriting»: la trampa más común</h2>
<p>Cambiar unas cuantas palabras por sinónimos manteniendo la estructura de la frase original no es parafrasear. A veces se llama <b>patchwriting</b> (algo así como «escritura de retazos»), y muchas instituciones lo consideran plagio incluso aunque cites la fuente. Una paráfrasis de verdad cambia tanto las palabras como la estructura. La forma más fiable de evitarlo es cerrar la fuente, escribir a partir de lo que has entendido y luego comparar tu versión con el original. Encontrarás más en <a href="/es/guias/resumir-sin-plagiar/">cómo resumir sin plagiar</a>.</p>
<h2>¿Hay que citar en los dos casos?</h2>
<p>Sí. Al resumir o parafrasear cambian las palabras, no la autoría de las ideas. Cita al autor original con el estilo que exija tu asignatura o publicación. Algunos estilos, como APA, recomiendan indicar el número de página en las paráfrasis cuando resulte útil, y lo exigen en las citas textuales.</p>
<h2>Dónde encajan las herramientas</h2>
<p>Text Summary para iPhone y iPad es un resumidor, no una herramienta de paráfrasis: condensa tu texto en un resumen breve («Summary»), la idea más importante («Highlight») y palabras clave («Keywords»). Si usas cualquier resultado generado por IA en tu trabajo, contrástalo con la fuente, cita el original y sigue las normas de tu institución sobre la IA.</p>""",
     faq=[
        ("¿La paráfrasis es más corta que el original?", "No necesariamente. Una paráfrasis conserva todas las ideas del fragmento, así que suele tener una extensión parecida. El que es más corto es el resumen."),
        ("¿Hay que citar un resumen?", "Sí. Siempre que uses ideas de otra persona, ya sea resumidas, parafraseadas o citadas, necesitas una referencia."),
        ("¿Basta con cambiar algunas palabras para parafrasear?", "No. Cambiar sinónimos manteniendo la estructura es patchwriting y puede considerarse plagio."),
     ],
     related=["summarize-without-plagiarism", "how-to-write-a-summary", "essay"]),

dict(key="how-long-should-a-summary-be", kind="k3", lang="es", path="/es/guias/extension-de-un-resumen/", emoji="\U0001F4CF",
     title="¿Cuánto debe ocupar un resumen? Extensión y reglas",
     desc="¿Cuánto debe ocupar un resumen? Reglas prácticas según el tipo de texto, del resumen de una frase al resumen ejecutivo y el abstract, y cómo recortar o ampliar.",
     h1="¿Cuánto debe ocupar un resumen?",
     intro="No existe una única extensión correcta, pero sí reglas prácticas fiables. La extensión adecuada depende del texto original, de tu propósito y, sobre todo, del límite que te hayan dado.",
     body="""<h2>Primera regla: el límite que te den siempre manda</h2>
<p>Si tu profesor, editor, revista o plataforma fija una extensión, respétala. Todo lo que sigue es orientativo para cuando no hay límite.</p>
<h2>La regla general</h2>
<p>Una pauta habitual es que un resumen ocupe aproximadamente <b>entre el 10 % y el 25 % del original</b>. Los textos cortos tienden a quedarse en la parte alta (no puedes resumir un párrafo de 200 palabras en 20 sin perder sentido), mientras que los textos largos, como libros o informes, admiten una proporción mucho menor.</p>
<h2>Extensiones habituales por tipo</h2>
<div class="table-scroll"><table>
<tr><th>Tipo de resumen</th><th>Extensión habitual</th></tr>
<tr><td>Resumen de una frase o TL;DR</td><td>15-40 palabras</td></tr>
<tr><td>Resumen de una noticia</td><td>1-3 frases</td></tr>
<tr><td>Resumen de un artículo o ensayo</td><td>Un párrafo, aproximadamente 100-250 palabras</td></tr>
<tr><td>Nota sobre un artículo científico</td><td>100-200 palabras</td></tr>
<tr><td>Abstract académico</td><td>A menudo 150-250 palabras; sigue las normas de la revista o del centro</td></tr>
<tr><td>Resumen de un capítulo</td><td>150-300 palabras</td></tr>
<tr><td>Resumen ejecutivo</td><td>Normalmente una página o menos, a menudo en torno al 5-10 % del informe</td></tr>
<tr><td>Resumen de una reunión</td><td>Media página de viñetas</td></tr>
</table></div>
<p>Usa nuestro <a href="/es/contador-de-palabras/">contador de palabras</a> para comparar tu resumen con el original.</p>
<h2>El propósito cambia la extensión</h2>
<ul>
<li><b>Decidir si merece la pena leer algo:</b> una o dos frases.</li>
<li><b>Apuntes para estudiar:</b> el detalle suficiente para responder preguntas de examen sin el original.</li>
<li><b>Informar a alguien:</b> lo más breve posible, siempre que pueda actuar con esa información.</li>
<li><b>Estado de la cuestión:</b> varía; los estudios clave merecen más espacio que los secundarios.</li>
</ul>
<h2>Si tu resumen es demasiado largo</h2>
<ol class="checks">
<li>Elimina ejemplos y anécdotas.</li>
<li>Une las ideas que dicen cosas parecidas.</li>
<li>Recorta el contexto que el lector ya conoce.</li>
<li>Sustituye expresiones por una sola palabra («debido al hecho de que» pasa a ser «porque»).</li>
<li>Quita matizaciones y relleno («cabe destacar que», «es interesante señalar que»).</li>
</ol>
<h2>Si es demasiado corto</h2>
<p>Comprueba que has incluido cada idea secundaria importante, la conclusión del autor y cualquier matiz relevante. Un resumen que solo indica el tema («Este artículo trata sobre política climática») es una descripción, no un resumen.</p>
<div class="example"><b>Ejemplo</b><p><i>Original (fragmento inventado, unas 70 palabras):</i> «Las reuniones caminando se están poniendo de moda en algunas oficinas. En lugar de sentarse en una sala, dos o tres compañeros hablan de un tema mientras pasean al aire libre. Sus defensores dicen que la gente se siente más relajada y habla con más franqueza, y que el movimiento ayuda a pensar. El formato funciona peor con grupos grandes, en reuniones que necesitan pantallas o documentos o con compañeros con movilidad reducida.»</p><p><i>Resumen (unas 30 palabras):</i> Las reuniones caminando pueden hacer que las conversaciones en grupos pequeños sean más relajadas y francas, pero no encajan bien con grupos grandes, temas que requieren documentos ni compañeros con movilidad reducida.</p></div>
<h2>La extensión en frases</h2>
<p>Si piensas en frases y no en palabras, un patrón útil es una frase para la idea principal, una por cada idea secundaria clave y otra para la conclusión. En un artículo típico con tres ideas clave, eso da un resumen de cinco frases, normalmente el tamaño adecuado para apuntes, correos y trabajos breves. Si una idea necesita dos frases para entenderse, no pasa nada; solo evita añadir ejemplos para rellenar.</p>
<h2>Con una app</h2>
<p>Text Summary para iPhone y iPad escribe un párrafo breve de resumen («Summary») y una frase con la idea más importante («Highlight»), así que te da dos extensiones a la vez: el «Highlight» sirve como versión de una frase y el resumen como párrafo. Si necesitas un número concreto de palabras, edita el resultado y compruébalo con un contador, y verifica el contenido con el original.</p>""",
     faq=[
        ("¿Cuántas palabras debe tener el resumen de un artículo de 1.000 palabras?", "Normalmente entre 100 y 250 palabras, salvo que te hayan dado un límite."),
        ("¿Un resumen puede ser de una sola frase?", "Sí. Un resumen de una frase con la idea principal y su motivo clave es útil para apuntes, correos y TL;DR."),
        ("¿Un resumen puede superar el 25 % del original?", "A veces, con textos muy cortos o muy densos. Si se acerca a la mitad, probablemente estés parafraseando en lugar de resumir."),
     ],
     related=["how-to-write-a-summary", "tldr-meaning", "how-to-write-an-abstract"]),

dict(key="extractive-vs-abstractive", kind="k3", lang="es", path="/es/guias/resumen-extractivo-vs-abstractivo/", emoji="\U0001F916",
     title="Resumen extractivo vs abstractivo: diferencias explicadas",
     desc="Resumen extractivo vs abstractivo, explicado fácil: cómo funciona cada método de IA, ejemplos, ventajas, límites y qué tipo de resumidor usar en cada caso.",
     h1="Resumen extractivo vs abstractivo",
     intro="Los resumidores automáticos funcionan de dos grandes maneras: o eligen frases que ya están en el texto o escriben frases nuevas. Conocer la diferencia te ayuda a elegir la herramienta adecuada y a detectar sus errores típicos.",
     body="""<h2>Resumen extractivo</h2>
<p>Un resumidor <b>extractivo</b> selecciona las frases más importantes del original y las junta, normalmente en el mismo orden en que aparecen. No escribe nada nuevo. Los métodos clásicos puntúan las frases según rasgos como la frecuencia de sus palabras en todo el texto, su posición o su parecido con otras frases, y se quedan con las mejor valoradas.</p>
<p>Nuestro <a href="/es/resumidor-de-textos/">resumidor de textos online</a> gratuito es extractivo: ordena las frases según las palabras importantes que contienen y funciona por completo en tu navegador.</p>
<h2>Resumen abstractivo</h2>
<p>Un resumidor <b>abstractivo</b> genera un texto nuevo que expresa las ideas principales, como lo haría una persona. Los resumidores abstractivos actuales se basan en grandes modelos de lenguaje entrenados con enormes cantidades de texto. Pueden combinar ideas de distintas partes de un documento, reformular y simplificar.</p>
<p>La app Text Summary para iPhone y iPad es abstractiva: su IA escribe un resumen nuevo («Summary») con otras palabras y añade la idea más importante («Highlight») y palabras clave («Keywords»).</p>
<h2>Comparación</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Extractivo</th><th>Abstractivo</th></tr>
<tr><td>Resultado</td><td>Frases originales, seleccionadas</td><td>Frases nuevas, generadas</td></tr>
<tr><td>Redacción</td><td>Idéntica a la fuente</td><td>Reformulada</td></tr>
<tr><td>Legibilidad</td><td>Puede resultar entrecortado o sin contexto</td><td>Suele ser fluido y bien enlazado</td></tr>
<tr><td>Error típico</td><td>Pierde ideas repartidas en varias frases; referencias sueltas como «esto»</td><td>Puede afirmar cosas que la fuente no dice o difuminar matices</td></tr>
<tr><td>Trazabilidad</td><td>Fácil: cada frase está en la fuente</td><td>Más difícil: hay que contrastarlo con la fuente</td></tr>
<tr><td>Cálculo</td><td>Ligero; puede funcionar en un navegador</td><td>Más pesado; suele usar grandes modelos de IA</td></tr>
</table></div>
<div class="example"><b>Ejemplo</b><p><i>Original (fragmento inventado):</i> «El museo cerrará por reformas en enero. Las obras incluyen un tejado nuevo y una mejor climatización de las salas. Durante el cierre, parte de la colección viajará a museos asociados. El museo prevé reabrir la primavera siguiente.»</p><p><i>Extractivo:</i> «El museo cerrará por reformas en enero. El museo prevé reabrir la primavera siguiente.»<br><i>Abstractivo:</i> El museo cierra de enero a la primavera siguiente para renovar el tejado y la climatización, y mientras tanto presta parte de su colección a museos asociados.</p></div>
<h2>¿Cuál conviene usar?</h2>
<ul>
<li><b>Usa el extractivo</b> cuando necesites la redacción exacta para citarla y localizarla, cuando el texto esté bien estructurado o cuando la privacidad importe y quieras que todo se procese en tu dispositivo.</li>
<li><b>Usa el abstractivo</b> cuando quieras un párrafo fácil de leer, una única idea clave o un resumen de material poco estructurado, como apuntes o transcripciones.</li>
</ul>
<h2>El problema de las alucinaciones</h2>
<p>Los sistemas abstractivos pueden producir afirmaciones bien redactadas pero sin respaldo en la fuente, lo que se suele llamar <b>alucinaciones</b>. Pueden ser pequeñas (una cifra errónea, dos nombres mezclados) o mayores (una conclusión que el autor nunca sacó). Los resúmenes extractivos no inventan contenido, pero también pueden inducir a error al dejar fuera el contexto. En ambos casos, comprueba los detalles importantes con el original. Consulta <a href="/es/guias/revisar-resumenes-con-ia/">cómo revisar un resumen hecho con IA</a>.</p>
<h2>Enfoques híbridos</h2>
<p>Muchos sistemas prácticos combinan ambos: primero localizan los pasajes más relevantes y después generan un resumen a partir de ellos. Como lector, puedes hacer lo mismo a mano: usa las frases clave para encontrar el núcleo del texto y luego escribe o genera un resumen a partir de él.</p><p>Uses el método que uses, el texto original sigue siendo la referencia: los resúmenes te ayudan a decidir qué leer con atención, no sustituyen la lectura.</p>
""",
     faq=[
        ("¿Los resúmenes al estilo ChatGPT son extractivos o abstractivos?", "Los resúmenes de los grandes modelos de lenguaje son abstractivos: generan texto nuevo en lugar de copiar frases."),
        ("¿Qué tipo es más preciso?", "Los extractivos nunca inventan redacción, pero pueden omitir contexto; los abstractivos se leen mejor, pero pueden introducir errores. Para usos importantes, hay que revisar ambos."),
        ("¿Un resumen extractivo puede ser plagio?", "Sus frases están copiadas literalmente, así que si las usas en tu trabajo deben ir entre comillas y con su referencia."),
     ],
     related=["check-ai-summaries", "tldr-meaning", "how-to-write-a-summary"]),

dict(key="how-to-find-keywords", kind="k3", lang="es", path="/es/guias/como-encontrar-palabras-clave/", emoji="\U0001F511",
     title="Cómo sacar las palabras clave de un texto: 6 métodos",
     desc="Cómo encontrar las palabras clave de un texto: seis métodos prácticos para detectar términos clave en artículos y apuntes al resumir, repasar o buscar.",
     h1="Cómo encontrar las palabras clave de un texto",
     intro="Las palabras clave son los pocos términos que concentran los conceptos centrales de un texto. Encontrarlas te ayuda a resumir, repasar, etiquetar documentos y buscar fuentes relacionadas.",
     body="""<h2>¿Qué es una palabra clave?</h2>
<p>Una palabra clave es una palabra o expresión breve que nombra un concepto, una entidad o un tema central del texto: «fotosíntesis», «objetivo de inflación», «teletrabajo». Las buenas palabras clave son específicas: «aprendizaje» es demasiado amplio, mientras que «repaso espaciado» dice de qué trata realmente el texto. Suelen ser sustantivos o grupos nominales.</p>
<h2>Seis métodos</h2>
<ol class="checks">
<li><b>Mira en los lugares evidentes.</b> Títulos, encabezados, el primer y el último párrafo, términos en negrita o cursiva, pies de figura. Los autores marcan lo importante con la estructura.</li>
<li><b>Busca repeticiones.</b> Los términos a los que el autor vuelve una y otra vez suelen ser centrales. Ignora palabras comunes como «el», «gente» o «importante».</li>
<li><b>Localiza los términos definidos.</b> Expresiones como «se define como», «se refiere a» o «conocido como» señalan conceptos que el autor considera esenciales.</li>
<li><b>Haz la prueba del resumen.</b> Escribe un resumen de una frase; los sustantivos que no puedes quitar sin perder sentido son tus palabras clave.</li>
<li><b>Busca nombres propios y entidades.</b> Personas, organizaciones, lugares, teorías, métodos y productos en los que se centra el texto.</li>
<li><b>Aprovecha las palabras clave existentes.</b> Los artículos científicos suelen incluir las palabras clave de los autores bajo el abstract. Úsalas como punto de partida, pero comprueba que encajan con lo que necesitas.</li>
</ol>
<h2>¿Cuántas palabras clave?</h2>
<p>Para la mayoría de los textos, <b>entre tres y ocho</b> son más que suficientes. Las revistas académicas suelen pedir a los autores entre cuatro y seis. Si pasas de diez, probablemente estés enumerando temas que solo se mencionan de pasada.</p>
<div class="example"><b>Ejemplo</b><p><i>Original (fragmento inventado):</i> «Las islas de calor urbanas se forman cuando las ciudades sustituyen la vegetación por asfalto y hormigón, que absorben calor durante el día y lo liberan por la noche. Como resultado, los centros urbanos pueden estar notablemente más calientes que las zonas rurales cercanas. Plantar árboles en las calles, crear cubiertas verdes y usar pavimentos de colores claros son algunas de las formas más habituales de reducir el efecto.»</p><p><i>Resumen:</i> Las ciudades están más calientes que las zonas rurales porque las superficies duras acumulan calor, pero los árboles, las cubiertas verdes y los pavimentos claros pueden reducirlo.<br><i>Palabras clave:</i> isla de calor urbana, asfalto y hormigón, arbolado urbano, cubiertas verdes, pavimento claro.</p></div>
<h2>Para qué sirven las palabras clave</h2>
<div class="table-scroll"><table>
<tr><th>Propósito</th><th>Cómo ayudan las palabras clave</th></tr>
<tr><td>Resumir</td><td>Si a un resumen le falta un término clave, probablemente se ha dejado una idea</td></tr>
<tr><td>Repasar</td><td>Cada palabra clave se convierte en una tarjeta de estudio o una pregunta de autoevaluación</td></tr>
<tr><td>Investigar</td><td>Combina palabras clave y sinónimos para buscar en bases de datos</td></tr>
<tr><td>Organizar</td><td>Etiqueta apuntes, documentos y referencias para encontrarlos después</td></tr>
<tr><td>Escribir para la web</td><td>Muestra qué términos podrían buscar los lectores</td></tr>
</table></div>
<h2>Palabras clave para buscar</h2>
<p>Cuando uses palabras clave para encontrar fuentes, apunta sinónimos y términos relacionados para cada concepto («teletrabajo», «trabajo en remoto», «trabajo desde casa») y combina conceptos con AND y alternativas con OR. Muchas bases de datos de bibliotecas también permiten buscar frases exactas entre comillas.</p>
<h2>Errores frecuentes</h2>
<ul>
<li>Elegir palabras frecuentes pero genéricas.</li>
<li>Quedarse solo con palabras sueltas cuando el concepto es una expresión.</li>
<li>Copiar las palabras clave del autor sin revisar el cuerpo del texto.</li>
</ul>
<h2>Herramientas que ayudan</h2>
<p>Nuestro <a href="/es/resumidor-de-textos/">resumidor de textos online</a> gratuito muestra las palabras significativas más frecuentes junto a las frases clave. La app Text Summary para iPhone y iPad devuelve una lista breve de palabras clave («Keywords») con cada resumen («Summary») e idea principal («Highlight»), algo útil para tarjetas de estudio y etiquetas. En ambos casos, revisa la lista: las herramientas favorecen los términos frecuentes, y el concepto más importante no siempre es el que más se repite.</p>""",
     faq=[
        ("¿Qué diferencia hay entre palabra clave y tema?", "El tema es el asunto general; las palabras clave son los términos y conceptos concretos que el texto usa para tratarlo."),
        ("¿Cuántas palabras clave debe tener un artículo académico?", "Las revistas suelen pedir entre cuatro y seis. Consulta las normas para autores para saber el número exacto."),
        ("¿Las palabras clave pueden ser expresiones?", "Sí. Expresiones breves como «adaptación al cambio climático» suelen ser más precisas que las palabras sueltas."),
     ],
     related=["how-to-write-an-abstract", "lecture-notes", "note-taking-methods"]),
]

PAGES += [
dict(key="how-to-write-an-abstract", kind="k3", lang="es", path="/es/guias/como-escribir-un-abstract/", emoji="\U0001F9FE",
     title="Cómo escribir un abstract: estructura, extensión y ejemplo",
     desc="Cómo escribir un abstract o resumen académico para un artículo, una tesis o un congreso: estructura, 150-250 palabras, tipos, un ejemplo y errores comunes.",
     h1="Cómo escribir un abstract",
     intro="Un abstract es un resumen breve y autónomo de tu propia investigación o artículo. A menudo es lo único que se lee, así que debe explicar con claridad qué hiciste, qué encontraste y por qué importa.",
     body="""<h2>Qué es un abstract (y qué no es)</h2>
<p>Un abstract, también llamado resumen académico, resume todo tu trabajo: objetivo, método, resultados y conclusión. No es una introducción, ni un adelanto, ni una lista de temas. Lectores, evaluadores y bases de datos lo usan para decidir si tu trabajo es relevante, por lo que debe entenderse por sí solo, sin remitir al texto completo.</p>
<h2>Dos tipos principales</h2>
<div class="table-scroll"><table>
<tr><th>Tipo</th><th>Qué hace</th><th>Habitual en</th></tr>
<tr><td>Informativo</td><td>Presenta objetivo, métodos, resultados principales y conclusiones</td><td>Ciencias, ciencias sociales, la mayoría de artículos de investigación</td></tr>
<tr><td>Descriptivo</td><td>Describe lo que abarca el trabajo, sin resultados</td><td>Algunos trabajos de humanidades, informes breves</td></tr>
</table></div>
<p>Muchas revistas usan además <b>abstracts estructurados</b>, con apartados fijos como Antecedentes, Métodos, Resultados y Conclusiones.</p>
<h2>Una estructura en cuatro partes</h2>
<ol class="checks">
<li><b>Objetivo (1-2 frases):</b> el problema y tu pregunta de investigación o propósito.</li>
<li><b>Método (1-2 frases):</b> lo que hiciste: diseño, datos, participantes, materiales.</li>
<li><b>Resultados (2-3 frases):</b> los hallazgos principales, con las cifras clave cuando corresponda.</li>
<li><b>Conclusión (1-2 frases):</b> qué significan los resultados y por qué importan, incluida una limitación importante si procede.</li>
</ol>
<h2>Extensión</h2>
<p>Lo más habitual son <b>150-250 palabras</b>, pero los límites varían mucho entre revistas, congresos y universidades, y algunas tesis admiten más. Comprueba siempre el requisito exacto y usa un <a href="/es/contador-de-palabras/">contador de palabras</a> antes de enviarlo.</p>
<div class="example"><b>Ejemplo</b><p><i>Abstract (estudio inventado):</i> «A menudo se recomiendan pausas breves durante las sesiones de estudio, pero hay poca evidencia sobre cuándo hacerlas. Pedimos a 120 estudiantes universitarios que completaran dos tareas de lectura de 60 minutos, una con una pausa de 5 minutos a mitad y otra sin pausa, en orden aleatorio. La comprensión se midió con un test de 20 preguntas tras cada sesión. Las puntuaciones fueron más altas tras la sesión con pausa (media de 15,2 frente a 13,9 aciertos). Como el estudio usó un solo tipo de tarea en un único entorno, futuras investigaciones deberían comprobar si el efecto se mantiene con otras materias y otras duraciones de pausa. Una breve pausa a mitad de sesión puede ser una forma sencilla de favorecer la comprensión en lecturas largas.»</p></div>
<h2>Consejos para escribirlo bien</h2>
<ul>
<li><b>Escríbelo al final,</b> con el trabajo terminado, para que refleje tus resultados reales.</li>
<li><b>Empieza por el problema,</b> no por antecedentes generales.</li>
<li><b>Sé concreto:</b> «las puntuaciones mejoraron un 9 %» es mejor que «las puntuaciones mejoraron sustancialmente».</li>
<li><b>Usa palabras clave</b> que los lectores vayan a buscar, sobre todo en las primeras frases. Consulta <a href="/es/guias/como-encontrar-palabras-clave/">cómo encontrar palabras clave</a>.</li>
<li><b>Evita</b> citas bibliográficas, abreviaturas sin definir, figuras e información que no esté en el trabajo.</li>
<li>Revisa las convenciones de tiempos verbales de tu disciplina; muchas usan el pasado para métodos y resultados y el presente para las conclusiones.</li>
</ul>
<h2>Errores comunes</h2>
<ul>
<li>Dedicar la mitad del abstract a los antecedentes.</li>
<li>Prometer resultados («mostraremos que...») en lugar de exponerlos.</li>
<li>Afirmaciones más fuertes de lo que permite la evidencia.</li>
<li>Superar el límite de palabras.</li>
</ul>
<h2>¿Puede ayudar la IA?</h2>
<p>Puedes pegar un borrador casi final de tu propio trabajo en un resumidor como Text Summary para ver qué se llevaría un lector: si el «Highlight» (la idea más importante) no coincide con tu hallazgo principal, quizá tu trabajo no lo destaque con suficiente claridad. Pero escribe el abstract tú mismo: tiene que ser preciso, y muchas revistas y universidades tienen normas sobre el texto generado por IA que exigen declararlo o lo prohíben. Nunca pegues datos confidenciales o inéditos en una herramienta que tu institución no haya aprobado.</p>""",
     faq=[
        ("¿Cuánto debe medir un abstract?", "Normalmente entre 150 y 250 palabras, pero sigue siempre el límite que fije tu revista, congreso o universidad."),
        ("¿Un abstract es lo mismo que un resumen?", "Es un tipo concreto de resumen: lo escribe el propio autor, trata sobre su trabajo y sigue las convenciones de su disciplina y de la publicación."),
        ("¿Un abstract debe incluir citas bibliográficas?", "Por lo general, no. Un abstract debe entenderse por sí solo, sin referencias."),
        ("¿Cuándo debo escribir el abstract?", "Al final, cuando el trabajo y sus resultados estén cerrados."),
     ],
     related=["research-paper", "how-long-should-a-summary-be", "researchers"]),

dict(key="tldr-meaning", kind="k3", lang="es", path="/es/guias/que-significa-tldr/", emoji="\U0001F4AC",
     title="Qué significa TL;DR y cómo usarlo bien",
     desc="Qué significa TL;DR: de dónde viene, cómo usarlo con educación en correos y publicaciones, y cómo escribir un TL;DR que de verdad le sirva a quien lo lee.",
     h1="¿Qué significa TL;DR?",
     intro="TL;DR viene del inglés «too long; didn't read», es decir, «demasiado largo; no lo leí». Nació como jerga de internet y hoy se usa mucho para señalar un resumen breve de un texto más largo en publicaciones, correos y documentos.",
     body="""<h2>Los dos usos</h2>
<p><b>Como reacción:</b> alguien responde «tl;dr» a una publicación larga para decir que no la leyó porque era demasiado extensa. Puede sonar despectivo.</p>
<p><b>Como etiqueta:</b> quien escribe añade «TL;DR:» antes de un resumen de una o dos frases de su propio texto, para que los lectores capten la idea rápido. Hoy es el uso más común y más útil, y es como lo verás en correos, foros, documentación y actualizaciones de proyectos.</p>
<h2>Grafía y variantes</h2>
<ul>
<li>Se usan TL;DR, TLDR, tl;dr y TL:DR. TL;DR con punto y coma es la forma más habitual por escrito.</li>
<li>Hay quien escribe «versión TL;DR» o usa alternativas como «Resumen», «En pocas palabras» o «Idea clave».</li>
<li>En textos formales o profesionales, sobre todo en español, «Resumen» o «En resumen» suele ser más seguro que TL;DR.</li>
</ul>
<h2>Dónde ponerlo</h2>
<p>Al <b>principio</b> (lo más útil: el lector puede detenerse ahí si no necesita más) o al <b>final</b> (habitual en publicaciones largas, como cierre). En los correos de trabajo, un resumen al principio suele ser lo mejor.</p>
<h2>Cómo escribir un buen TL;DR</h2>
<ol class="checks">
<li>Expón la idea principal o la conclusión, no el tema. «TL;DR: retrasamos el lanzamiento a mayo» es mejor que «TL;DR: novedades sobre el lanzamiento».</li>
<li>Incluye la acción necesaria, si la hay: «Aprueba el presupuesto antes del viernes, por favor».</li>
<li>Limítalo a una o dos frases, idealmente menos de unas 40 palabras.</li>
<li>Que sea fiel: no debe exagerar ni cambiar el sentido del texto completo.</li>
<li>Escríbelo después del texto principal, para que refleje lo que realmente escribiste.</li>
</ol>
<div class="example"><b>Ejemplo</b><p><i>Original (publicación inventada, condensada):</i> «Este verano probé tres formas de regar los tomates del balcón: a mano cada día, con un kit de goteo y con macetas autorriego. El goteo gastó menos agua, pero se atascó dos veces. Regar a mano funcionó, aunque era una lata durante las olas de calor. Las macetas autorriego dieron el crecimiento más uniforme y solo había que rellenarlas cada pocos días.»</p><p><i>TL;DR:</i> Las macetas autorriego fueron lo mejor para mis tomates del balcón, con un crecimiento uniforme y poco esfuerzo; el goteo ahorró agua, pero se atascaba.</p></div>
<h2>TL;DR frente a otros formatos de resumen</h2>
<div class="table-scroll"><table>
<tr><th>Formato</th><th>Contexto típico</th><th>Extensión</th></tr>
<tr><td>TL;DR</td><td>Publicaciones, chats, correos informales</td><td>1-2 frases</td></tr>
<tr><td>Resumen ejecutivo</td><td>Informes de empresa</td><td>Hasta una página</td></tr>
<tr><td>Abstract</td><td>Artículos académicos</td><td>A menudo 150-250 palabras</td></tr>
<tr><td>Ideas clave</td><td>Artículos, presentaciones</td><td>3-5 viñetas</td></tr>
</table></div>
<h2>Buenas maneras</h2>
<p>Añadir un TL;DR a tu propio mensaje largo es un detalle considerado. Responder «tl;dr» al mensaje de otra persona puede resultar grosero; si necesitas un resumen, pídelo con amabilidad, o propón tú uno y comprueba que lo entendiste bien.</p>
<h2>Dónde verás TL;DR</h2>
<p>Además de en foros y chats, la etiqueta TL;DR aparece en documentación de proyectos, pull requests, novedades de producto y boletines. Algunos autores también la usan en publicaciones largas en redes o en artículos de blog, como un recuadro breve al principio o una línea al final. Aparezca donde aparezca, la regla es la misma: el TL;DR debe permitir que alguien con prisa entienda la idea y la acción necesaria sin leer el resto.</p>
<h2>Obtener un TL;DR rápido</h2>
<p>Cuando tienes un artículo largo y quieres captar lo esencial, el «Highlight» de la app Text Summary para iPhone y iPad funciona casi como un TL;DR: una línea con la idea más importante, junto a un resumen más largo («Summary») y palabras clave («Keywords»). Compruébalo con el original antes de compartirlo.</p>""",
     faq=[
        ("¿Qué significa TL;DR?", "Viene del inglés «too long; didn't read» («demasiado largo; no lo leí»). Se usa como reacción a un texto largo o, de forma más útil, como etiqueta de un resumen breve."),
        ("¿Es de mala educación decir TL;DR?", "Responder «tl;dr» a otra persona puede serlo. Añadir un TL;DR a tu propio mensaje largo suele verse como algo útil."),
        ("¿Puedo usar TL;DR en un correo de trabajo?", "En entornos informales, sí. En contextos formales, «Resumen» o «En resumen» suele ser mejor opción."),
     ],
     related=["email", "how-long-should-a-summary-be", "extractive-vs-abstractive"]),

dict(key="note-taking-methods", kind="k3", lang="es", path="/es/guias/metodos-para-tomar-apuntes/", emoji="\U0001F4DD",
     title="5 métodos para tomar apuntes: Cornell, esquema, mapas y más",
     desc="Compara cinco métodos para tomar apuntes (Cornell, esquema, mapas, tablas y frases) y aprende a convertir tus notas en resúmenes que te ayuden a estudiar.",
     h1="Métodos para tomar apuntes: comparativa",
     intro="La forma en que tomas apuntes determina lo fácil que será resumirlos y repasarlos después. Aquí tienes cinco métodos conocidos, para qué sirve cada uno y cómo convertir tus notas en resúmenes útiles.",
     body="""<h2>1. El método Cornell</h2>
<p>Desarrollado en la Universidad de Cornell, este método divide la página en tres zonas: una columna ancha de <b>notas</b> a la derecha, una columna estrecha de <b>pistas</b> a la izquierda y una sección de <b>resumen</b> abajo. Durante la clase o la lectura, escribes las notas a la derecha. Después, añades preguntas o palabras clave en la columna de pistas y escribes un resumen breve abajo. Para repasar, tapa las notas y responde a las pistas de memoria.</p>
<p><b>Ideal para:</b> casi cualquier materia, sobre todo si quieres autoevaluación y resúmenes integrados.</p>
<h2>2. El método de esquema</h2>
<p>Los temas principales a la izquierda y, debajo y con sangría, los subtemas y detalles. Se lee rápido y genera una jerarquía clara.</p>
<p><b>Ideal para:</b> clases y libros de texto bien organizados. <b>Menos útil en:</b> debates rápidos que saltan de un tema a otro.</p>
<h2>3. Mapas (mapas mentales, mapas conceptuales)</h2>
<p>Empieza con el tema central en el medio y ramifica hacia ideas relacionadas, trazando conexiones entre ellas. En los mapas conceptuales las conexiones llevan etiqueta («causa», «forma parte de»).</p>
<p><b>Ideal para:</b> temas en los que importan las relaciones, lluvias de ideas y personas con aprendizaje visual.</p>
<h2>4. El método de tablas</h2>
<p>Una tabla con columnas para categorías que conoces de antemano: por ejemplo, teorías, autores clave, puntos fuertes y puntos débiles.</p>
<p><b>Ideal para:</b> comparar varios elementos según las mismas características.</p>
<h2>5. El método de frases</h2>
<p>Cada idea nueva ocupa su propia línea numerada o una frase corta. Es sencillo y recoge mucho, pero hay que ordenarlo después.</p>
<p><b>Ideal para:</b> contenidos rápidos cuya estructura no puedes prever.</p>
<h2>Comparativa rápida</h2>
<div class="table-scroll"><table>
<tr><th>Método</th><th>Rapidez en clase</th><th>Facilidad de repaso</th><th>Resumen integrado</th></tr>
<tr><td>Cornell</td><td>Media</td><td>Alta</td><td>Sí</td></tr>
<tr><td>Esquema</td><td>Media</td><td>Alta</td><td>No</td></tr>
<tr><td>Mapas</td><td>Media</td><td>Media</td><td>En parte (el centro)</td></tr>
<tr><td>Tablas</td><td>Rápida si está preparada</td><td>Alta para comparar</td><td>No</td></tr>
<tr><td>Frases</td><td>Rápida</td><td>Baja hasta ordenarlo</td><td>No</td></tr>
</table></div>
<h2>¿A mano o en el ordenador?</h2>
<p>Las dos opciones funcionan. Teclear es más rápido, pero tienta a transcribir palabra por palabra; algunos estudios sugieren que quienes toman apuntes a mano procesan más el contenido porque tienen que condensar sobre la marcha. Uses lo que uses, la clave es poner las ideas con tus propias palabras en lugar de copiarlo todo.</p>
<h2>De los apuntes al resumen</h2>
<ol class="checks">
<li>Repasa tus apuntes en las 24 horas siguientes.</li>
<li>Completa huecos y aclara abreviaturas confusas.</li>
<li>Escribe la pregunta o el tema principal arriba.</li>
<li>Resume en pocas frases abajo, como en el método Cornell.</li>
<li>Añade preguntas y palabras clave para autoevaluarte.</li>
</ol>
<div class="example"><b>Ejemplo</b><p><i>Apuntes originales (inventados, método de frases):</i> «1. Ciclo del agua = movimiento continuo del agua. 2. Evaporación desde océanos y lagos. 3. La condensación forma nubes. 4. Precipitación: lluvia, nieve. 5. Acumulación en ríos y aguas subterráneas, vuelta al mar.»</p><p><i>Resumen:</i> El ciclo del agua mueve el agua de forma continua mediante la evaporación, la condensación en nubes, la precipitación y la acumulación, hasta que vuelve al mar.</p></div>
<h2>Dónde encaja una app</h2>
<p>Si tomas los apuntes a máquina, puedes pegarlos en Text Summary en tu iPhone o iPad para obtener un resumen («Summary»), la idea más importante («Highlight») y palabras clave («Keywords»), y luego usar esas palabras clave como pistas para autoevaluarte. El resultado se guarda con su fecha en «Summary Records». Tu propio resumen sigue siendo la mejor herramienta de aprendizaje; usa la versión de la app para comparar y completar huecos. Más información en <a href="/es/resumir/apuntes-de-clase/">cómo resumir apuntes de clase</a>.</p>""",
     faq=[
        ("¿Cuál es el mejor método para tomar apuntes?", "No hay uno solo. Cornell es muy completo; el esquema va bien con contenidos estructurados, los mapas con ideas conectadas y las tablas con comparaciones."),
        ("¿Es mejor tomar apuntes a mano o en el portátil?", "Ambas opciones funcionan si condensas las ideas con tus propias palabras. Evita teclearlo todo literalmente."),
        ("¿Cada cuánto debo repasar los apuntes?", "Poco después de la clase y luego a intervalos cada vez mayores, por ejemplo a los pocos días y a la semana."),
     ],
     related=["lecture-notes", "students", "how-to-find-keywords"]),

dict(key="check-ai-summaries", kind="k3", lang="es", path="/es/guias/revisar-resumenes-con-ia/", emoji="✅",
     title="Cómo revisar un resumen hecho con IA: lista de comprobación",
     desc="Los resúmenes con IA pueden omitir matices o inventar datos. Usa esta lista para verificar hechos, cifras, citas, atribuciones y tono frente al texto original.",
     h1="Cómo revisar un resumen hecho con IA",
     intro="Los resumidores con IA ahorran tiempo, pero pueden omitir condiciones clave, mezclar ideas o afirmar cosas que el original nunca dijo. Unos minutos de revisión detectan la mayoría de los problemas antes de que lleguen a tus apuntes, tu trabajo o tu bandeja de entrada.",
     body="""<h2>Por qué fallan los resúmenes con IA</h2>
<p>Los resumidores abstractivos con IA generan texto nuevo a partir de patrones aprendidos de enormes cantidades de escritura. La mayoría de las veces el resultado es una condensación razonable, pero estos son los fallos típicos:</p>
<ul>
<li><b>Omisión:</b> dejar fuera una excepción, una limitación o la otra cara de un argumento.</li>
<li><b>Exageración:</b> «puede reducir» se convierte en «reduce»; una correlación se convierte en una causa.</li>
<li><b>Atribución errónea:</b> la opinión de un crítico se presenta como la del autor, o una cita se atribuye a la persona equivocada.</li>
<li><b>Errores en cifras:</b> números, unidades, fechas o periodos incorrectos.</li>
<li><b>Invención:</b> afirmaciones fluidas que sencillamente no están en el original, a menudo llamadas alucinaciones.</li>
<li><b>Tono perdido:</b> la ironía, el humor o la incertidumbre se aplanan en afirmaciones neutras.</li>
</ul>
<h2>La lista de comprobación</h2>
<ol class="checks">
<li><b>Idea principal:</b> ¿coincide la idea central del resumen con la tesis del autor? Busca la frase del original que la respalda.</li>
<li><b>Cifras y fechas:</b> comprueba cada dato con el original, incluidas unidades y periodos.</li>
<li><b>Nombres y citas:</b> ¿son exactos las personas, las organizaciones y las palabras citadas?</li>
<li><b>Matices:</b> ¿se conservaron «podría», «algunos», «preliminar» o «en esta muestra»?</li>
<li><b>Atribución:</b> ¿siguen las afirmaciones atribuidas a quien las hizo?</li>
<li><b>Equilibrio:</b> si el original presenta varias posturas, ¿las recoge el resumen?</li>
<li><b>Nada añadido:</b> ¿puedes rastrear cada afirmación hasta el original? Borra o verifica lo que no.</li>
<li><b>Adecuado al uso:</b> ¿la extensión y el detalle son los adecuados para lo que vas a hacer con él?</li>
</ol>
<div class="example"><b>Ejemplo</b><p><i>Original (inventado):</i> «En un pequeño piloto en dos colegios, el alumnado que usó el nuevo programa de lectura leyó algo más de libros durante el trimestre que el que no lo usó. Los investigadores advierten de que los colegios se ofrecieron voluntarios para el piloto y pueden ser distintos de otros.»</p><p><i>Resumen defectuoso, al estilo de la IA:</i> «El nuevo programa de lectura hace que el alumnado lea más libros.»<br><i>Resumen corregido:</i> En un pequeño piloto en dos colegios, el alumnado del programa de lectura leyó algo más de libros, aunque los colegios voluntarios quizá no sean representativos.</p></div>
<h2>Técnicas rápidas</h2>
<ul>
<li><b>Busca en el original</b> los términos y cifras clave del resumen con la función de búsqueda del navegador o de la app.</li>
<li><b>Lee la conclusión y las limitaciones</b> del original: son las partes que la IA comprime con más frecuencia.</li>
<li><b>Compáralo con un resumen extractivo.</b> Nuestro <a href="/es/resumidor-de-textos/">resumidor de textos online</a> gratuito muestra las frases clave con las palabras del propio original; si el resumen con IA destaca algo que esas frases no recogen, míralo con más atención.</li>
<li><b>Pregúntate qué falta</b>, no solo si lo que aparece es cierto.</li>
</ul>
<h2>Cuándo importa más revisar</h2>
<div class="table-scroll"><table>
<tr><th>Poco en juego</th><th>Mucho en juego</th></tr>
<tr><td>Decidir si lees un artículo</td><td>Cualquier cosa que vayas a citar o entregar</td></tr>
<tr><td>Recordatorios personales</td><td>Información de salud, legal o financiera</td></tr>
<tr><td>Captar lo esencial de un boletín</td><td>Resúmenes que compartes con colegas o clientes</td></tr>
</table></div>
<p>Cuando hay mucho en juego, lee tú mismo las partes relevantes del original y, para decisiones de salud, legales o financieras, consulta a un profesional cualificado.</p>
<h2>Usar Text Summary con cuidado</h2>
<p>Text Summary te da un resumen («Summary»), la idea más importante («Highlight») y palabras clave («Keywords») de cualquier texto que pegues en tu iPhone o iPad. Las palabras clave son una primera comprobación rápida: si falta un concepto importante del original, puede que el resumen lo haya omitido. Aplica la lista anterior antes de fiarte de un resultado, cita el original y no el resumen, y sigue las normas de tu centro o de tu empresa sobre la IA.</p>""",
     faq=[
        ("¿Son fiables los resúmenes hechos con IA?", "Suelen ser útiles, pero no hay garantía de que sean exactos. Comprueba los hechos, cifras, citas y conclusiones importantes con el original."),
        ("¿Qué es una alucinación de la IA en un resumen?", "Una afirmación fluida que el texto original no respalda: por ejemplo, una cifra inventada o una conclusión que el autor nunca sacó."),
        ("¿Puedo citar un resumen hecho con IA?", "Cita la obra original que resumiste. Algunas instituciones exigen además que declares la ayuda de la IA."),
     ],
     related=["extractive-vs-abstractive", "summarize-without-plagiarism", "research-paper"]),

dict(key="summarize-without-plagiarism", kind="k3", lang="es", path="/es/guias/resumir-sin-plagiar/", emoji="\U0001F6E1️",
     title="Cómo resumir sin plagiar: guía práctica",
     desc="Cómo resumir una fuente sin plagiar: escribe desde la comprensión, evita el parafraseo superficial, cita bien y usa la IA dentro de las normas de tu centro.",
     h1="Cómo resumir sin plagiar",
     intro="Resumir el trabajo de otra persona es legítimo y habitual en la escritura académica y profesional, siempre que las palabras sean tuyas y el mérito sea suyo. Estos hábitos mantienen tus resúmenes claramente del lado correcto.",
     body="""<h2>¿Qué se considera plagio en un resumen?</h2>
<p>Plagiar es presentar como propias las palabras o las ideas de otra persona. En los resúmenes suele ocurrir de tres maneras:</p>
<ul>
<li><b>Sin cita:</b> resumir las ideas de una fuente sin mencionarla.</li>
<li><b>Redacción copiada:</b> reutilizar expresiones o frases sin comillas, aunque se cite la fuente.</li>
<li><b>Parafraseo superficial</b> (en inglés, <i>patchwriting</i>): mantener la estructura de la frase original y cambiar palabras por sinónimos.</li>
</ul>
<p>Entregar como propio un texto generado por una herramienta de IA también puede vulnerar las normas de integridad académica, según tu institución.</p>
<h2>Un método que evita copiar</h2>
<ol class="checks">
<li><b>Lee hasta entenderlo.</b> No puedes resumir con tus palabras lo que no sabes explicar.</li>
<li><b>Toma notas con tus propias palabras</b> y marca cualquier expresión que copies literalmente con comillas y número de página.</li>
<li><b>Cierra la fuente</b> y escribe el resumen a partir de tus notas y tu memoria.</li>
<li><b>Compáralo con el original</b> para comprobar la exactitud y detectar ecos involuntarios de su redacción.</li>
<li><b>Cita la fuente</b> en el estilo exigido, en el texto y en la bibliografía.</li>
</ol>
<h2>Parafraseo superficial frente a un resumen real</h2>
<div class="example"><b>Ejemplo</b><p><i>Original (inventado):</i> «Los huertos comunitarios pueden fortalecer los barrios al dar a los vecinos un espacio compartido para reunirse, cooperar y sentirse orgullosos de su entorno.»</p><p><i>Parafraseo superficial (evítalo):</i> Los huertos vecinales pueden reforzar los barrios al ofrecer a los residentes un lugar común para juntarse, colaborar y sentir orgullo de su ambiente.<br><i>Resumen auténtico:</i> Según el autor, los huertos comunitarios ayudan a unir a los vecinos.</p></div>
<p>La versión con parafraseo superficial sigue el original palabra por palabra. El resumen condensa la idea y la expresa con una estructura nueva, atribuyéndola a su autor.</p>
<h2>Cómo citar los resúmenes</h2>
<div class="table-scroll"><table>
<tr><th>Situación</th><th>Qué hacer</th></tr>
<tr><td>Resumes una fuente completa</td><td>Cita autor y año (o lo equivalente en tu estilo) e inclúyela en la bibliografía</td></tr>
<tr><td>Resumes una sección concreta</td><td>Añade página o sección si tu estilo lo recomienda</td></tr>
<tr><td>Conservas una expresión característica</td><td>Ponla entre comillas y cítala</td></tr>
<tr><td>Conocimiento común</td><td>Los hechos ampliamente conocidos no suelen necesitar cita; si dudas, cita</td></tr>
</table></div>
<h2>Las fórmulas de atribución ayudan</h2>
<p>Expresiones como «García sostiene que...» o «Según el informe...» dejan claro qué ideas vienen de la fuente y hacen más visible tu propia aportación. Úsalas al principio y, en resúmenes largos, recuérdaselo al lector de vez en cuando.</p>
<h2>Herramientas de IA e integridad académica</h2>
<ul>
<li>Consulta la política de tu asignatura o institución antes de usar resumidores con IA en trabajos evaluados.</li>
<li>Si se permite usar IA, cumple los requisitos de declaración que haya.</li>
<li>Cita la fuente original de las ideas, no la herramienta que las resumió.</li>
<li>Verifica el resumen con la fuente: los errores son responsabilidad tuya.</li>
<li>Recuerda que los detectores de similitud y el profesorado pueden señalar un texto que no suena a ti.</li>
</ul>
<h2>Dónde encaja Text Summary</h2>
<p>Text Summary para iPhone y iPad está pensada para ayudarte a entender textos rápidamente: pegas una lectura y obtienes un resumen («Summary»), la idea más importante («Highlight») y palabras clave («Keywords»). Usada así, para captar la idea principal antes de escribir tu propio resumen a partir de tus notas, favorece el aprendizaje. Copiar su resultado en un trabajo evaluado puede no estar permitido, así que sigue las normas de tu institución. Consulta también la <a href="/es/guias/diferencia-entre-resumen-y-parafrasis/">diferencia entre resumen y paráfrasis</a>.</p><p>Si dudas de si algo necesita cita, pregunta a tu profesor o consulta la guía de integridad académica de tu institución; citar de más rara vez es un problema, citar de menos a menudo sí lo es.</p>
""",
     faq=[
        ("¿Tengo que citar un resumen si lo escribí con mis palabras?", "Sí. Las palabras son tuyas, pero las ideas son de la fuente, así que la cita es obligatoria."),
        ("¿Qué es el parafraseo superficial (patchwriting)?", "Reescribir un pasaje cambiando palabras por sinónimos pero manteniendo su estructura. Muchas instituciones lo consideran plagio."),
        ("¿Puede un detector de plagio identificar resúmenes hechos con IA?", "Algunas herramientas lo intentan, con fiabilidad variable. Al margen de la detección, sigue la política de tu institución sobre el uso de IA."),
     ],
     related=["summary-vs-paraphrase", "check-ai-summaries", "students"]),
]

