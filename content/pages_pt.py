# -*- coding: utf-8 -*-
"""Portuguese (Brazil) content pages for summarytext.app (26 pages: k1, k2, k3)."""

PAGES = []

# ---------------------------------------------------------------- k1: o que resumir
PAGES += [
dict(key="article", kind="k1", lang="pt", path="/pt/resumir/artigo/", emoji="\U0001F4F0",
     title="Como resumir um artigo: guia passo a passo",
     desc="Aprenda a resumir um artigo em cinco passos: encontre a tese, mapeie os pontos principais, corte exemplos e escreva um resumo curto e fiel com suas palavras.",
     h1="Como resumir um artigo",
     intro="Um bom resumo de artigo conta o que o texto defende e por quê, usando uma fração das palavras. Veja um método confiável que funciona para reportagens de revista, posts de blog, artigos de opinião e textos explicativos online.",
     body="""<h2>Comece lendo para entender o todo</h2>
<p>Leia o artigo uma vez, do início ao fim, sem fazer anotações. Na primeira leitura, seu único objetivo é responder a uma pergunta: <b>o que o autor quer me dizer?</b> Títulos e intertítulos ajudam, mas são escritos para atrair cliques, então não presuma que o título é a tese. Procure a frase, geralmente nos primeiros parágrafos ou na conclusão, em que o autor apresenta a ideia principal de forma direta.</p>
<h2>Um método em cinco passos</h2>
<ol class="checks">
<li><b>Identifique a tese.</b> Escreva-a em uma frase, com suas próprias palavras.</li>
<li><b>Mapeie os argumentos de apoio.</b> Para cada seção ou grupo de parágrafos, anote a única ideia que ele acrescenta. A maioria dos artigos tem de três a cinco.</li>
<li><b>Separe afirmações de evidências.</b> Estatísticas, citações e histórias sustentam um argumento; o argumento em si é o que entra no resumo.</li>
<li><b>Anote a conclusão.</b> O autor recomenda algo, faz uma previsão ou deixa uma pergunta em aberto?</li>
<li><b>Escreva e enxugue.</b> Junte a tese, os argumentos e a conclusão em um parágrafo e depois corte toda palavra que não acrescenta sentido.</li>
</ol>
<h2>O que manter e o que cortar</h2>
<div class="table-scroll"><table>
<tr><th>Manter</th><th>Cortar</th></tr>
<tr><td>O argumento ou a descoberta principal</td><td>Casos ilustrativos e ganchos de abertura</td></tr>
<tr><td>Os motivos centrais e as evidências mais importantes</td><td>Exemplos repetidos que provam a mesma coisa</td></tr>
<tr><td>A conclusão ou recomendação do autor</td><td>Citações longas e contexto que você já conhece</td></tr>
<tr><td>Quem escreveu e onde, se você for citar</td><td>Sua opinião (a menos que esteja escrevendo uma resposta)</td></tr>
</table></div>
<h2>Qual deve ser o tamanho do resumo de um artigo?</h2>
<p>Na maioria dos casos, mire em <b>cerca de 10% a 25% do original</b>. Uma reportagem de 1.500 palavras pode virar um resumo de 150 a 300 palavras, enquanto uma anotação rápida para você mesmo pode ter duas ou três frases. Se o trabalho tiver um limite de palavras, ele sempre vale mais. Use um <a href="/pt/contador-de-palavras/">contador de palavras</a> para comparar seu rascunho com o texto original.</p>
<div class="example"><b>Exemplo</b><p><i>Original (trecho):</i> "Várias cidades da região estão trocando pátios escolares de asfalto por árvores, grama e pequenas hortas. Professores relatam que os alunos voltam mais calmos do recreio, e as prefeituras dizem que as áreas verdes absorvem chuvas fortes que antes alagavam as ruas próximas. Os projetos custam mais no início, mas seus defensores afirmam que compensam com manutenção mais barata e menos reparos após enchentes."</p><p><i>Resumo:</i> Algumas cidades estão transformando pátios escolares asfaltados em áreas verdes, o que parece acalmar os alunos e reduzir alagamentos; apesar do custo inicial maior, os defensores esperam economia a longo prazo.</p></div>
<h2>Erros comuns</h2>
<ul>
<li><b>Resumir parágrafo por parágrafo.</b> O resultado é uma cópia encurtada, não um resumo. Agrupe as ideias.</li>
<li><b>Misturar sua opinião.</b> Palavras como "de forma convincente" ou "equivocadamente" pertencem a uma crítica, não a um resumo.</li>
<li><b>Copiar expressões.</b> Se mantiver as palavras exatas do autor, coloque-as entre aspas e cite a fonte.</li>
<li><b>Esquecer a conclusão.</b> O leitor quer saber aonde o argumento chega.</li>
<li><b>Errar números.</b> Confira cada estatística que você mantiver com o artigo.</li>
</ul>
<h2>Usando um app para o primeiro rascunho</h2>
<p>Se você tem uma pilha de artigos para ler, cole cada um no Text Summary no iPhone ou iPad. Você recebe um "Summary" curto, um "Highlight" com o ponto mais importante e algumas "Keywords", o que facilita decidir quais artigos merecem uma leitura atenta. Trate o resultado como ponto de partida: compare-o com o artigo, corrija o que perder nuances e escreva a versão final com suas palavras se for entregá-la.</p>""",
     faq=[
        ("Quantas frases deve ter o resumo de um artigo?", "Para um artigo curto, de três a cinco frases costumam cobrir a tese, os principais argumentos e a conclusão. Textos mais longos podem pedir um ou dois parágrafos completos."),
        ("Devo incluir o nome do autor?", "Sim, se o resumo for compartilhado ou avaliado. Uma abertura comum é: Em \"Título\" (Publicação, ano), Autor defende que..."),
        ("Posso usar citações em um resumo?", "Com moderação. O resumo deve estar quase todo com suas palavras; se uma expressão for essencial, cite-a exatamente e indique a fonte."),
        ("Qual a diferença entre resumir e resenhar um artigo?", "O resumo relata o que o artigo diz de forma neutra. A resenha ou crítica também avalia a qualidade do que é dito."),
     ],
     related=["how-to-write-a-summary", "news-story", "how-long-should-a-summary-be"]),

dict(key="research-paper", kind="k1", lang="pt", path="/pt/resumir/artigo-cientifico/", emoji="\U0001F52C",
     title="Como resumir um artigo científico sem perder os resultados",
     desc="Como resumir um artigo científico: leia na ordem certa, registre pergunta, método, resultados e limitações e escreva um resumo claro e fiel ao estudo original.",
     h1="Como resumir um artigo científico",
     intro="Artigos científicos seguem uma estrutura previsível, o que facilita o resumo quando você sabe onde procurar. O segredo é registrar a pergunta, o método, o resultado principal e suas limitações sem se afogar em detalhes.",
     body="""<h2>Leia em uma ordem mais inteligente</h2>
<p>Você não precisa ler um artigo da primeira à última linha. Para resumir, esta ordem economiza tempo:</p>
<ol>
<li><b>Título e abstract</b> - o resumo feito pelos próprios autores. Útil, mas escrito para mostrar o trabalho da melhor forma possível.</li>
<li><b>Último parágrafo da introdução</b> - onde a pergunta de pesquisa ou a hipótese costuma aparecer.</li>
<li><b>Figuras e tabelas</b> - os resultados centrais muitas vezes estão aqui.</li>
<li><b>Discussão e conclusão</b> - o que os autores acham que os resultados significam e as limitações que reconhecem.</li>
<li><b>Métodos</b> - leia o suficiente para entender o desenho, a amostra e as medidas.</li>
</ol>
<h2>Os cinco elementos de todo resumo de artigo</h2>
<ol class="checks">
<li><b>Pergunta:</b> que problema o estudo aborda e por que ele importa?</li>
<li><b>Método:</b> que tipo de estudo é (experimento, questionário, coorte, revisão, modelo), com quem ou com o quê, e de que tamanho?</li>
<li><b>Resultados principais:</b> as descobertas centrais, com os números mais importantes se você precisar deles.</li>
<li><b>Interpretação:</b> o que os autores concluem a partir desses resultados.</li>
<li><b>Limitações:</b> tamanho da amostra, fragilidades do desenho ou questões em aberto que afetam o quanto você pode confiar nos achados ou generalizá-los.</li>
</ol>
<h2>Separe resultados de afirmações</h2>
<p>Um erro comum é repetir a afirmação mais forte dos autores como se fosse o resultado. "A intervenção melhorou as notas em uma margem pequena, mas significativa, em uma rede de ensino" é um resultado. "A intervenção transforma a aprendizagem" é uma interpretação. Um resumo cuidadoso relata as duas coisas e deixa claro qual é qual. Atenção especial à linguagem causal: um estudo correlacional não consegue mostrar que uma coisa causa outra, mesmo que a discussão dê a entender isso.</p>
<div class="example"><b>Exemplo</b><p><i>Original (trecho de abstract inventado):</i> "Aplicamos um questionário a 412 calouros universitários sobre sono e notas ao longo de um semestre. Os estudantes que relataram dormir menos de seis horas nas noites de dias úteis tiveram médias mais baixas do que os que dormiam sete horas ou mais, mesmo considerando a carga de disciplinas. Como os dados são autorrelatados e observacionais, não é possível determinar se o sono curto causa notas mais baixas."</p><p><i>Resumo:</i> Em um questionário de um semestre com 412 calouros, dormir menos nos dias úteis esteve associado a notas mais baixas, embora o desenho observacional e autorrelatado não permita demonstrar causa e efeito.</p></div>
<h2>Tamanho e formato</h2>
<p>Para uma revisão de literatura ou bibliografia comentada, o resumo de um artigo costuma ter <b>100 a 200 palavras</b>. Para suas próprias anotações, um formato estruturado funciona bem: uma linha para pergunta, método, resultados, conclusão e limitações, mais a referência completa. Se você precisa escrever um abstract formal para o seu trabalho, veja <a href="/pt/guias/como-escrever-um-abstract/">como escrever um abstract</a>.</p>
<h2>Erros a evitar</h2>
<ul>
<li>Copiar o abstract e chamá-lo de resumo - ele traz o enquadramento dos autores, não o seu.</li>
<li>Omitir a amostra ou o contexto, que mostram ao leitor até onde os achados se aplicam.</li>
<li>Arredondar ou relatar números errados. Copie os valores direto das tabelas.</li>
<li>Ignorar a seção de limitações.</li>
</ul>
<h2>Onde um resumo de IA ajuda</h2>
<p>Quando você está triando dezenas de artigos, colar o abstract e a discussão no Text Summary gera rapidamente um "Summary", um "Highlight" e "Keywords" para cada um, o que ajuda a separar o que é relevante do que não é. Para qualquer coisa que você vá citar, volte ao próprio artigo: resumos de IA podem confundir resultados com especulação e errar números.</p>""",
     faq=[
        ("Posso usar o abstract como meu resumo?", "Não. O abstract traz as palavras e o enquadramento dos autores. Reutilizá-lo sem aspas é plágio, e ele raramente destaca as limitações."),
        ("Devo incluir estatísticas no resumo de um artigo?", "Inclua os um ou dois números que sustentam o achado principal, como o tamanho da amostra e o efeito, copiados exatamente do artigo."),
        ("Como resumir um artigo que não entendi totalmente?", "Concentre-se na pergunta, no desenho e na conclusão em linguagem simples, pesquise os termos-chave e anote suas dúvidas em vez de chutar."),
     ],
     related=["how-to-write-an-abstract", "researchers", "check-ai-summaries"]),

dict(key="book-chapter", kind="k1", lang="pt", path="/pt/resumir/capitulo-de-livro/", emoji="\U0001F4D6",
     title="Como resumir um capítulo de livro: ficção e não ficção",
     desc="Como resumir um capítulo de livro para a escola ou os estudos: o que observar em ficção e não ficção, qual tamanho usar e um modelo simples para reaproveitar.",
     h1="Como resumir um capítulo de livro",
     intro="Resumos de capítulos transformam um livro longo em algo que você revisa em minutos. A abordagem muda entre romances e não ficção, mas nos dois casos o essencial é registrar o que muda e por que isso importa.",
     body="""<h2>Antes de começar</h2>
<p>Saiba por que você está resumindo. Um resumo de capítulo para revisar para a prova precisa de termos-chave e argumentos; um para o clube do livro precisa de enredo e personagens; um para o professor pode precisar dos dois, mais trechos do texto como evidência. Passe os olhos pelo título do capítulo, pelos intertítulos e pelo primeiro e último parágrafos antes de ler com atenção - eles costumam enquadrar o capítulo inteiro.</p>
<h2>Resumindo ficção</h2>
<p>Em um romance ou conto, concentre-se no <b>que acontece e no que muda</b>:</p>
<ul>
<li><b>Acontecimentos:</b> os dois a quatro pontos do enredo que fazem a história avançar. Pule cenas que só criam clima.</li>
<li><b>Personagens:</b> quem está envolvido e como mudam sua situação, suas relações ou sua compreensão.</li>
<li><b>Cenário:</b> só se ele mudar ou for importante para os acontecimentos.</li>
<li><b>Conflito e virada:</b> que problema surge ou é resolvido?</li>
<li><b>Temas ou motivos:</b> uma linha sobre as ideias que o capítulo desenvolve, se a sua aula pedir análise.</li>
</ul>
<p>Escreva no presente ("Mara descobre a carta"), que é a convenção habitual ao comentar obras literárias.</p>
<h2>Resumindo não ficção</h2>
<p>Em livros didáticos, de história, ciência ou negócios, concentre-se no <b>argumento</b>:</p>
<ul>
<li>A tese ou o propósito principal do capítulo.</li>
<li>Os conceitos-chave e como o autor os define.</li>
<li>As principais evidências ou exemplos - um ou dois, não todos.</li>
<li>Como o capítulo se liga ao anterior e prepara o próximo.</li>
</ul>
<h2>Um modelo para reaproveitar</h2>
<ol class="checks">
<li><b>Capítulo e páginas:</b> número, título, intervalo de páginas.</li>
<li><b>Ideia principal:</b> uma frase.</li>
<li><b>Acontecimentos ou ideias-chave:</b> de três a cinco tópicos.</li>
<li><b>Termos, nomes ou citações importantes:</b> com o número da página.</li>
<li><b>Por que importa:</b> uma frase ligando o capítulo ao livro todo.</li>
</ol>
<div class="example"><b>Exemplo</b><p><i>Original (trecho inventado):</i> "Tomás tinha prometido a si mesmo que não voltaria ao porto. Mas quando o alerta de tempestade passou no rádio e a irmã não atendeu o telefone, ele pegou a caminhonete velha e atravessou a chuva, passando pela padaria fechada e pela escola vazia, até ver o barco dela ainda amarrado no fim do píer."</p><p><i>Resumo:</i> Apesar da promessa, Tomás volta ao porto durante uma tempestade para procurar a irmã, cujo barco continua no píer.</p></div>
<h2>Qual deve ser o tamanho?</h2>
<p>Um resumo de capítulo para anotações de estudo costuma ter <b>150 a 300 palavras</b>, ou cerca de meia página. Se você vai resumir um livro inteiro capítulo por capítulo, mantenha cada resumo curto para que o conjunto continue legível. Veja <a href="/pt/guias/tamanho-do-resumo/">qual deve ser o tamanho de um resumo</a> para mais regras práticas.</p>
<h2>Erros comuns</h2>
<ul>
<li>Recontar todas as cenas em ordem em vez de escolher as importantes.</li>
<li>Esquecer os números de página, que você vai precisar nas redações.</li>
<li>Confundir o que um personagem acredita com o que o autor defende.</li>
<li>Fazer análise quando a tarefa pede só um resumo, ou o contrário.</li>
</ul>
<h2>Usando um app</h2>
<p>Se você tem anotações digitadas ou uma cópia digital de um capítulo que pode usar, cole o texto no Text Summary para obter rapidamente um "Summary", um "Highlight" e "Keywords" para revisão. Confira o resultado com o livro - resumos de ficção feitos por IA podem perder ironias, subtextos e quem disse o quê - e mantenha suas próprias anotações para tudo o que for entregar.</p>""",
     faq=[
        ("Um resumo de capítulo deve ter citações?", "Em geral, no máximo uma citação curta e importante, com o número da página. O restante deve estar com suas palavras."),
        ("Que tempo verbal usar em um resumo de ficção?", "O presente é o padrão ao descrever o que acontece em uma obra literária, como em \"o narrador revela\" ou \"a personagem decide\"."),
        ("Como resumir um capítulo muito longo?", "Divida-o em seções, escreva uma frase para cada seção e depois junte e enxugue essas frases em um parágrafo."),
     ],
     related=["students", "lecture-notes", "how-to-write-a-summary"]),

dict(key="essay", kind="k1", lang="pt", path="/pt/resumir/redacao/", emoji="✍️",
     title="Como resumir uma redação ou ensaio: tese, argumentos, conclusão",
     desc="Como resumir uma redação ou ensaio com clareza: identifique a tese, siga cada argumento, corte os exemplos e escreva um resumo neutro, no tamanho e tom certos.",
     h1="Como resumir uma redação ou ensaio",
     intro="Redações e ensaios são construídos em torno de uma tese e de uma sequência de argumentos, o que dá ao seu resumo um esqueleto pronto. Sua tarefa é mostrar esse esqueleto de forma clara e neutra, com muito menos palavras.",
     body="""<h2>Encontre a tese primeiro</h2>
<p>A tese é a afirmação central do texto. Em redações escolares e textos acadêmicos, ela costuma aparecer no fim da introdução; em ensaios mais longos ou literários, pode ser construída aos poucos e só ficar explícita perto do final. Pergunte-se: <b>se o autor pudesse dizer uma única frase, qual seria?</b> Escreva essa frase com suas palavras antes de qualquer outra coisa.</p>
<h2>Acompanhe a linha de argumentação</h2>
<p>A maioria dos textos dissertativos avança por uma série de pontos, cada um sustentando a tese. As frases-tópico no início dos parágrafos são o melhor guia. Anote cada argumento principal em poucas palavras e observe como o autor lida com os <b>contra-argumentos</b> - um bom resumo menciona se o texto aborda uma visão contrária e como responde a ela.</p>
<h2>Passo a passo</h2>
<ol class="checks">
<li>Leia o texto inteiro uma vez, sem anotar.</li>
<li>Sublinhe a tese e a frase-tópico de cada parágrafo de desenvolvimento.</li>
<li>Escreva cada argumento principal com suas palavras, uma linha para cada.</li>
<li>Anote a conclusão: ela retoma, amplia ou relativiza a tese?</li>
<li>Faça um rascunho em um parágrafo: autor e título, tese, argumentos, conclusão.</li>
<li>Corte exemplos, perguntas retóricas e pontos repetidos.</li>
<li>Releia o texto original mais uma vez para conferir que você não mudou o sentido.</li>
</ol>
<h2>Mantenha o tom neutro</h2>
<p>Um resumo relata; não julga. Use verbos que descrevam com precisão o que o autor faz: <i>defende, afirma, sugere, explica, questiona, conclui</i>. Evite palavras avaliativas como <i>brilhantemente</i> ou <i>não consegue</i>, a menos que a tarefa peça uma resposta ou crítica. Atribua as ideias com frequência ("segundo o autor...") para que o leitor nunca confunda as opiniões do texto com as suas.</p>
<div class="example"><b>Exemplo</b><p><i>Original (trecho inventado):</i> "A lição de casa costuma ser defendida como forma de criar disciplina. Porém, para crianças menores, tarefas longas podem tomar o lugar da leitura por prazer, das brincadeiras e do tempo em família, que também ensinam autocontrole. Por isso, as escolas deveriam manter a lição de casa dos anos iniciais curta e focada, deixando projetos independentes mais longos para os alunos mais velhos."</p><p><i>Resumo:</i> O autor defende que as escolas limitem a lição de casa dos anos iniciais a tarefas curtas e focadas, porque tarefas longas tiram tempo de atividades que também desenvolvem disciplina, e reservem projetos maiores para alunos mais velhos.</p></div>
<h2>Tamanho</h2>
<p>O resumo de uma redação ou ensaio padrão costuma ser <b>um parágrafo de 100 a 250 palavras</b>, ou cerca de 10% a 25% do original. Um resumo de uma única frase também é útil: ele obriga você a formular com precisão a tese e seu motivo principal. Para mais detalhes, veja <a href="/pt/guias/tamanho-do-resumo/">qual deve ser o tamanho de um resumo</a>.</p>
<h2>Erros a evitar</h2>
<ul>
<li>Começar pelo contexto em vez da tese.</li>
<li>Listar todos os exemplos que o autor dá.</li>
<li>Copiar frases trocando algumas palavras - isso continua próximo demais da fonte. Veja <a href="/pt/guias/resumir-sem-plagio/">como resumir sem plágio</a>.</li>
<li>Acrescentar seus próprios contra-argumentos.</li>
</ul>
<h2>Teste com o app</h2>
<p>O texto sobre educação da nossa página inicial é um exemplo real: o Text Summary o transformou em um parágrafo de "Summary", um "Highlight" de uma linha e algumas "Keywords". Esse tipo de resultado é uma boa forma de conferir sua própria leitura - se o "Highlight" do app for diferente da tese que você identificou, releia o texto para entender por quê. Em trabalhos avaliados, escreva seu próprio resumo e siga as regras da sua escola sobre ferramentas de IA.</p>""",
     faq=[
        ("Onde fica a tese em uma redação?", "Na maioria das vezes, no fim da introdução, mas às vezes na conclusão ou diluída na abertura. Procure a afirmação que todos os parágrafos sustentam."),
        ("Um resumo pode incluir minha opinião?", "Não em um resumo propriamente dito. Se a tarefa for resumo com comentário, mantenha o resumo neutro e coloque sua opinião em uma parte separada."),
        ("Que verbos usar no resumo de uma redação?", "Verbos neutros de relato, como defende, explica, sugere, sustenta, reconhece e conclui."),
     ],
     related=["how-to-write-a-summary", "summary-vs-paraphrase", "students"]),

dict(key="news-story", kind="k1", lang="pt", path="/pt/resumir/noticia/", emoji="\U0001F5DE️",
     title="Como resumir uma notícia: o método do lide (5 Ws)",
     desc="Como resumir uma notícia em duas ou três frases com o lide e a pirâmide invertida, mantendo fatos, fontes e números corretos e as afirmações bem atribuídas.",
     h1="Como resumir uma notícia",
     intro="Notícias são escritas para que os fatos mais importantes venham primeiro, o que as torna os textos mais fáceis de resumir. O desafio é manter a precisão e separar o que aconteceu do que as pessoas dizem sobre o que aconteceu.",
     body="""<h2>Use a pirâmide invertida a seu favor</h2>
<p>A maioria das notícias segue a <b>pirâmide invertida</b>: os fatos essenciais no primeiro ou nos dois primeiros parágrafos, depois detalhes, declarações e contexto em ordem decrescente de importância. Isso significa que o lide muitas vezes já contém quase todo o seu resumo. Leia-o com atenção e depois percorra o restante em busca de algo que o altere ou relativize.</p>
<h2>Responda às perguntas do lide</h2>
<div class="table-scroll"><table>
<tr><th>Pergunta</th><th>O que procurar</th></tr>
<tr><td><b>Quem</b></td><td>As pessoas, organizações ou lugares envolvidos</td></tr>
<tr><td><b>O quê</b></td><td>O fato, a decisão ou a descoberta</td></tr>
<tr><td><b>Quando</b></td><td>A data ou o período</td></tr>
<tr><td><b>Onde</b></td><td>O local</td></tr>
<tr><td><b>Por quê</b></td><td>A causa ou o motivo apresentado - e quem o apresenta</td></tr>
<tr><td><b>Como</b></td><td>Como aconteceu ou como vai funcionar</td></tr>
</table></div>
<p>Nem toda notícia responde às seis perguntas. Se o "por quê" for desconhecido ou estiver em disputa, diga isso em vez de preencher a lacuna.</p>
<h2>Fatos versus afirmações atribuídas</h2>
<p>O bom jornalismo atribui as afirmações: "segundo a polícia", "de acordo com o ministério", "críticos afirmam". Mantenha essa atribuição no seu resumo. Escrever "a medida vai reduzir custos" quando a notícia diz "o governo afirma que a medida vai reduzir custos" transforma uma alegação em fato. Esse é o erro mais comum em resumos de notícias, tanto humanos quanto feitos por IA.</p>
<div class="example"><b>Exemplo</b><p><i>Original (notícia inventada):</i> "A Câmara Municipal aprovou na terça-feira, por 7 votos a 2, o fechamento da Rua Principal para carros aos sábados, de junho a setembro. Os vereadores disseram que a mudança vai ajudar o comércio local e tornar o centro mais seguro para pedestres. Alguns comerciantes se opuseram ao plano, alertando que clientes que vêm de carro de cidades vizinhas podem deixar de vir."</p><p><i>Resumo:</i> Na terça-feira, a Câmara aprovou por 7 a 2 fechar a Rua Principal para carros aos sábados de junho a setembro, afirmando que isso vai ajudar lojas e pedestres, embora alguns comerciantes temam perder clientes que chegam de carro.</p></div>
<h2>Qual o tamanho?</h2>
<p>O resumo de uma notícia costuma ter <b>de uma a três frases</b> - muitas vezes menos de 60 palavras. Em um boletim com várias notícias, o normal é uma frase para cada, com o link da fonte. Para uma reportagem mais longa ou um texto de análise, use o método de <a href="/pt/resumir/artigo/">resumo de artigo</a>.</p>
<h2>Checklist antes de compartilhar</h2>
<ol class="checks">
<li>Números, datas e nomes batem exatamente com a notícia.</li>
<li>As afirmações estão atribuídas a quem as fez.</li>
<li>Os dois lados aparecem se a notícia relata uma disputa.</li>
<li>Você anotou a fonte e a data - notícias mudam rápido.</li>
<li>O enquadramento do título não substituiu o que a notícia de fato relata.</li>
</ol>
<h2>Erros comuns</h2>
<ul>
<li>Resumir o título em vez da notícia.</li>
<li>Omitir ressalvas como "preliminar", "estimado" ou "suposto".</li>
<li>Misturar informações de outras notícias que você leu.</li>
</ul>
<h2>Resumindo várias notícias de uma vez</h2>
<p>Se você acompanha um assunto em andamento ou prepara um boletim diário, resuma cada matéria separadamente primeiro e depois junte tudo. Anote o que há de novo em cada atualização, quais detalhes anteriores foram corrigidos e onde veículos diferentes discordam. Ordene o boletim pela importância para o seu leitor, não pelo horário de publicação, e guarde o link e a data de cada item para que qualquer pessoa possa conferir a reportagem original.</p>
<h2>Usando um app</h2>
<p>Quando quiser se atualizar rapidamente sobre reportagens longas, cole o texto no Text Summary para obter um "Summary", um "Highlight" e "Keywords", e ouça o resultado com o botão de leitura em voz alta enquanto faz outra coisa. Antes de repassar qualquer coisa, confira nomes, números e atribuições com a notícia original.</p>""",
     faq=[
        ("O que é o lide de uma notícia?", "A frase ou o parágrafo de abertura, que normalmente traz os fatos mais importantes: quem, o quê, quando e onde."),
        ("Quão curto pode ser o resumo de uma notícia?", "Uma frase costuma bastar para uma notícia simples, desde que responda com precisão a quem, o quê e quando."),
        ("Devo incluir declarações da notícia?", "Em geral, parafraseie com atribuição. Cite literalmente só se as palavras exatas forem, elas mesmas, notícia."),
     ],
     related=["article", "tldr-meaning", "check-ai-summaries"]),
dict(key="email", kind="k1", lang="pt", path="/pt/resumir/email/", emoji="\U0001F4E7",
     title="Como resumir um e-mail ou uma longa conversa de e-mails",
     desc="Como resumir um e-mail longo ou uma conversa confusa: destaque decisões, tarefas, responsáveis e prazos e escreva um resumo curto que as pessoas vão ler.",
     h1="Como resumir um e-mail ou uma conversa de e-mails",
     intro="E-mails longos e conversas com “responder a todos” escondem as poucas coisas que importam: o que foi decidido, o que você precisa fazer e até quando. Um bom resumo de e-mail traz exatamente isso, num formato que dá para ler em dez segundos.",
     body="""<h2>O que o leitor espera de um resumo de e-mail</h2>
<p>Seja para você se atualizar sobre uma conversa, seja para encaminhá-la a um colega que não estava em cópia, as perguntas quase sempre são as mesmas:</p>
<ul>
<li><b>Do que se trata?</b> Uma linha de contexto.</li>
<li><b>O que foi decidido?</b> Acordos, aprovações, recusas.</li>
<li><b>O que ainda está em aberto?</b> Perguntas que ninguém respondeu.</li>
<li><b>Quem faz o quê, e até quando?</b> Tarefas com responsável e prazo.</li>
</ul>
<h2>Como resumir uma conversa longa</h2>
<ol class="checks">
<li><b>Leia da mensagem mais antiga para a mais recente.</b> O e-mail mostra primeiro as novas, mas as decisões se constroem com o tempo.</li>
<li><b>Marque as mudanças de posição.</b> Se o prazo passou de sexta para segunda, só vale o valor mais recente - mas registre que ele mudou.</li>
<li><b>Anote as tarefas</b> enquanto lê, com o nome de quem se comprometeu com cada uma.</li>
<li><b>Ignore cumprimentos,</b> assinaturas, trechos citados repetidos e respostas do tipo “obrigado!”.</li>
<li><b>Escreva o resumo</b> usando a estrutura abaixo.</li>
</ol>
<h2>Um formato de resumo que funciona</h2>
<div class="table-scroll"><table>
<tr><th>Seção</th><th>Conteúdo</th></tr>
<tr><td>Contexto</td><td>Uma frase: o assunto e por que ele importa agora</td></tr>
<tr><td>Decisões</td><td>Lista com o que foi combinado</td></tr>
<tr><td>Tarefas</td><td>Tarefa - responsável - prazo</td></tr>
<tr><td>Perguntas em aberto</td><td>O que ainda precisa de resposta, e de quem</td></tr>
</table></div>
<p>Coloque o item mais importante primeiro. Se o resumo for para um gestor, comece pela decisão que ele precisa tomar.</p>
<div class="example"><b>Exemplo</b><p><i>Original (conversa inventada, condensada):</i> “Podemos passar o workshop do cliente para o dia 14? / O dia 14 funciona para mim, mas a sala está reservada; dá para fazer online? / Online tudo bem, vou mandar um novo convite. / Compartilhem também os slides atualizados até quinta para o jurídico revisar.”</p><p><i>Resumo:</i> O workshop do cliente passa a ser online no dia 14; Sam envia o novo convite, e os slides atualizados devem ser entregues até quinta para revisão do jurídico.</p></div>
<h2>Um resumo no início do seu próprio e-mail</h2>
<p>Se você costuma escrever e-mails longos, ajude quem lê começando com um resumo de duas linhas, às vezes marcado como <b>TL;DR</b> ou “Resumo”. Diga primeiro o pedido ou a conclusão e deixe os detalhes para baixo. Veja <a href="/pt/guias/tldr-significado/">o que significa TL;DR e como usar</a>.</p>
<h2>Erros comuns</h2>
<ul>
<li>Relatar uma decisão inicial que depois foi revertida.</li>
<li>Tarefas sem um responsável com nome - elas costumam não acontecer.</li>
<li>Incluir detalhes confidenciais ao encaminhar o resumo para um grupo maior.</li>
<li>Deixar o resumo tão longo quanto a própria conversa.</li>
</ul>
<h2>Uma observação sobre privacidade</h2>
<p>Antes de colar e-mails de trabalho em qualquer ferramenta online ou app de IA, confira a política da sua empresa sobre compartilhar informações internas ou de clientes. Sempre que puder, remova nomes, endereços e dados sensíveis.</p>
<h2>Resumir para quem está chegando na conversa</h2>
<p>Ao encaminhar uma conversa longa para um colega que não estava em cópia, não escreva só “veja abaixo”. Acrescente três ou quatro linhas acima das mensagens: por que você está incluindo a pessoa, o que já foi decidido e exatamente o que você precisa dela. Esse pequeno resumo muitas vezes poupa a leitura de quarenta mensagens e evita reabrir decisões que o grupo já tomou.</p>
<h2>Usando um app</h2>
<p>Para newsletters longas ou mensagens que você tem permissão para processar, cole o texto no Text Summary no iPhone ou iPad para receber um Summary, um Highlight e Keywords, e depois copie o resultado para sua resposta ou suas anotações. Sempre confira nomes, datas e compromissos no e-mail original antes de agir.</p>""",
     faq=[
        ("Qual deve ser o tamanho de um resumo de e-mail?", "Curto o bastante para ler sem rolar a tela - normalmente de duas a seis linhas ou alguns tópicos."),
        ("O que vem primeiro num resumo de e-mail?", "A decisão ou o pedido que mais importa para quem lê, seguido das tarefas com responsáveis e prazos."),
        ("É seguro colar e-mails de trabalho numa ferramenta de IA?", "Depende das regras da sua empresa. Confira a política antes e remova informações pessoais ou confidenciais."),
     ],
     related=["meeting-notes", "professionals", "tldr-meaning"]),

dict(key="meeting-notes", kind="k1", lang="pt", path="/pt/resumir/notas-de-reuniao/", emoji="\U0001F5D2️",
     title="Como fazer um resumo de reunião (com modelo)",
     desc="Transforme anotações bagunçadas de reunião num resumo claro: decisões, tarefas, responsáveis, prazos e pendências, com um modelo simples para usar sempre.",
     h1="Como resumir anotações de reunião",
     intro="Anotações de reunião costumam ser um amontoado de frases pela metade, conversas paralelas e decisões perdidas no meio. Um bom resumo transforma isso num registro curto que mostra a todos o que foi combinado e o que acontece em seguida.",
     body="""<h2>Para que serve um resumo de reunião</h2>
<p>Ninguém precisa de uma transcrição. Quem participou quer confirmar o que combinou; quem faltou quer saber o que mudou e se ganhou novas tarefas. Seu resumo deve ser lido em menos de um minuto e mandar todo mundo de volta ao trabalho sem nenhuma dúvida.</p>
<h2>Um modelo para reutilizar</h2>
<ol class="checks">
<li><b>Reunião:</b> nome, data, participantes.</li>
<li><b>Objetivo:</b> uma frase sobre o motivo do encontro.</li>
<li><b>Principais decisões:</b> cada uma numa frase clara.</li>
<li><b>Tarefas:</b> tarefa, responsável, prazo.</li>
<li><b>Pendências:</b> assuntos levantados, mas não resolvidos.</li>
<li><b>Próxima reunião:</b> data e pontos de pauta que ficaram para depois.</li>
</ol>
<h2>Como transformar anotações soltas em resumo</h2>
<p><b>Faça logo.</b> Escreva o resumo em poucas horas, enquanto você ainda lembra o que cada abreviação quer dizer.</p>
<p><b>Classifique, não reconte.</b> Passe pelas anotações pensando em três cores de marca-texto: decisões, tarefas e perguntas em aberto. O resto - como foi a discussão, quem falou primeiro - geralmente pode sair.</p>
<p><b>Deixe as decisões explícitas.</b> Reuniões muitas vezes terminam num consenso vago. Escreva-o como uma afirmação concreta (“Vamos lançar o piloto com duas equipes em março”), para que quem discordar possa dizer isso agora.</p>
<p><b>Cada tarefa tem um único responsável.</b> “Marketing vai ver isso” não é uma tarefa. “Priya faz o briefing até 10 de maio” é.</p>
<div class="example"><b>Exemplo</b><p><i>Anotações originais (inventadas):</i> “orçamento - gasto c/ viagens no 3º tri acima, aprox 12% / combinado: congelar viagens sem cliente até set / Leo atualiza doc da política / Ana pergunta sobre congresso em ago - sem decisão / próximo alinhamento em 2 sem”</p><p><i>Resumo:</i> Viagens sem cliente estão congeladas até setembro depois de um gasto cerca de 12% acima no 3º trimestre; Leo atualiza a política de viagens, e o pedido do congresso de agosto segue em aberto para o alinhamento daqui a duas semanas.</p></div>
<h2>Tamanho e formato</h2>
<p>A maioria dos resumos de reunião cabe em <b>meia página</b>. Aqui, tópicos funcionam melhor que parágrafos, porque cada leitor procura o próprio nome. Coloque em negrito os nomes dos responsáveis nas tarefas. Envie o resumo a todos os participantes e a quem for afetado pelas decisões.</p>
<h2>Erros comuns</h2>
<ul>
<li>Registrar a discussão em detalhe, mas deixar as decisões implícitas.</li>
<li>Atribuir tarefas a grupos em vez de pessoas.</li>
<li>Esquecer os prazos ou escrever “o quanto antes”.</li>
<li>Incluir comentários delicados que deveriam ficar só na sala.</li>
<li>Enviar dias depois, quando ninguém lembra mais o contexto.</li>
</ul>
<h2>Resumir transcrições</h2>
<p>Se a sua ferramenta de reunião gera uma transcrição, as mesmas regras valem, só que com mais ruído. Procure expressões como “combinamos”, “vamos”, “você pode”, “até sexta” e “próximo passo” para achar decisões e tarefas rapidamente. Confira as regras da sua empresa antes de colocar transcrições em qualquer serviço externo.</p>
<h2>Usando um app</h2>
<p>Se você digita suas anotações no celular ou tem uma transcrição que pode usar, cole o texto no Text Summary para receber rapidamente um Summary, um Highlight com o principal resultado e algumas Keywords. Depois acrescente você mesmo as tarefas e os responsáveis - isso exige julgamento humano e deve ser confirmado com as pessoas envolvidas. Os resultados anteriores ficam em Summary Records, com data, o que facilita consultar reuniões passadas.</p>""",
     faq=[
        ("Qual a diferença entre ata de reunião e resumo de reunião?", "A ata é um registro formal, às vezes exigido por regras, e pode incluir propostas e votações. O resumo é uma recapitulação mais curta e informal, focada em decisões e tarefas."),
        ("Quem deve escrever o resumo da reunião?", "De preferência alguém definido antes do início, para já fazer as anotações pensando no resumo."),
        ("Devo listar todo mundo que falou?", "Normalmente não. Liste os participantes uma vez e cite nomes só onde alguém é responsável por uma tarefa ou tomou uma decisão."),
     ],
     related=["email", "report", "professionals"]),

dict(key="report", kind="k1", lang="pt", path="/pt/resumir/relatorio/", emoji="\U0001F4CA",
     title="Como resumir um relatório e escrever um sumário executivo",
     desc="Como resumir um relatório empresarial ou técnico e escrever um sumário executivo: conclusões primeiro, números-chave, recomendações e o que o gestor precisa.",
     h1="Como resumir um relatório",
     intro="Relatórios são escritos para leitores que não têm tempo de lê-los. Seja para resumir o relatório de outra pessoa, seja para escrever o sumário executivo do seu, o objetivo é o mesmo: entregar primeiro as conclusões e recomendações a quem decide.",
     body="""<h2>Duas situações</h2>
<p><b>Resumir um relatório que você recebeu</b> - por exemplo, um estudo do setor ou a análise de uma consultoria - significa extrair o que importa para a sua equipe. <b>Escrever o sumário executivo do seu próprio relatório</b> significa produzir uma visão geral independente, com a qual alguém poderia agir sem ler o resto. As técnicas se parecem, mas o segundo caso precisa ser completo por si só.</p>
<h2>Encontre o essencial rapidamente</h2>
<ol>
<li><b>Leia primeiro o resumo existente, a conclusão e as recomendações</b> - eles mostram aonde o relatório quer chegar.</li>
<li><b>Confira o objetivo e o escopo</b> na introdução: que pergunta o relatório responde, para quem e em qual período?</li>
<li><b>Percorra títulos, gráficos e tabelas</b> em busca dos principais resultados.</li>
<li><b>Leia a metodologia por alto</b> para saber quanto peso as conclusões aguentam.</li>
</ol>
<h2>O que um sumário executivo contém</h2>
<ol class="checks">
<li><b>Objetivo:</b> a pergunta ou o problema que o relatório trata.</li>
<li><b>Principais resultados:</b> de três a cinco, cada um numa frase, com os números mais importantes.</li>
<li><b>Conclusões:</b> o que os resultados significam.</li>
<li><b>Recomendações:</b> o que deve ser feito, por quem e o que isso exigiria.</li>
<li><b>Riscos ou limitações:</b> qualquer coisa que possa mudar a conclusão.</li>
</ol>
<p>Comece pela resposta. Quem decide quer saber o essencial no primeiro parágrafo, não depois do histórico.</p>
<h2>Tamanho</h2>
<p>Um sumário executivo costuma ter <b>uma página ou menos</b>, muitas vezes algo como 5-10% do relatório completo. O resumo de um relatório externo para a sua equipe pode ser ainda mais curto: um parágrafo e alguns tópicos com referência às páginas.</p>
<div class="example"><b>Exemplo</b><p><i>Original (trecho de relatório inventado):</i> “Os chamados de suporte cresceram 34% em relação ao ano anterior, principalmente por dúvidas de cobrança após o lançamento do novo formato de fatura em março. O tempo médio da primeira resposta subiu de 4 para 9 horas. Um piloto em que as perguntas frequentes sobre cobrança foram vinculadas diretamente nas faturas reduziu os chamados de cobrança em cerca de um quinto ao longo de seis semanas.”</p><p><i>Resumo:</i> Os chamados de suporte subiram 34%, sobretudo por dúvidas de cobrança após a mudança da fatura em março, e o tempo de resposta mais que dobrou; vincular as perguntas frequentes às faturas reduziu os chamados de cobrança em cerca de um quinto num piloto de seis semanas, por isso vale considerar a implantação completa.</p></div>
<h2>Como apresentar números</h2>
<ul>
<li>Copie os valores exatamente e mantenha unidades e períodos.</li>
<li>Arredonde de forma consistente e diga “cerca de” quando arredondar.</li>
<li>Prefira uma comparação significativa (“dobrou”, “34% a mais que no ano passado”) a uma lista de números brutos.</li>
<li>Mantenha as ressalvas do relatório: estimativas, amostras pequenas e projeções devem ser identificadas como tais.</li>
</ul>
<h2>Erros comuns</h2>
<ul>
<li>Escrever uma introdução em vez de um resumo - contexto não é resultado.</li>
<li>Acrescentar informações que não estão no relatório.</li>
<li>Esconder a recomendação no final.</li>
<li>Usar jargão que o leitor não conhece.</li>
</ul>
<h2>Resumir um relatório para a sua equipe</h2>
<p>Quando o relatório vem de fora, acrescente uma linha sobre a relevância: o que ele significa para os planos ou decisões da equipe. Inclua quem publicou, a data e as páginas de referência, para que os colegas possam conferir os detalhes.</p>
<h2>Usando um app numa primeira leitura</h2>
<p>Em relatórios longos que você tem permissão para usar numa ferramenta, colar seções no Text Summary dá um Summary, um Highlight e Keywords rápidos para cada parte, o que ajuda a enxergar a estrutura geral antes de escrever. Use isso só como rascunho: confira cada número no relatório e acrescente você mesmo as recomendações e o contexto de que seus leitores precisam.</p>""",
     faq=[
        ("Sumário executivo é a mesma coisa que introdução?", "Não. A introdução apresenta o relatório; o sumário executivo condensa tudo, incluindo resultados e recomendações."),
        ("Quando devo escrever o sumário executivo?", "Por último, depois de terminar o relatório, para que ele reflita as conclusões finais."),
        ("O sumário executivo deve ter gráficos?", "Normalmente não, mas um único número-chave em destaque pode ajudar se o resumo passar de uma página."),
     ],
     related=["professionals", "meeting-notes", "how-long-should-a-summary-be"]),

dict(key="lecture-notes", kind="k1", lang="pt", path="/pt/resumir/anotacoes-de-aula/", emoji="\U0001F393",
     title="Como resumir anotações de aula para estudar melhor",
     desc="Como transformar anotações de aula em resumos para revisar: quando fazer, o que manter, como incluir perguntas e palavras-chave e como revisar de verdade.",
     h1="Como resumir anotações de aula",
     intro="Anotações de aula cruas raramente servem para alguma coisa um mês depois. Resumi-las logo após a aula transforma pontos soltos num conjunto compacto de ideias com o qual dá para estudar de verdade.",
     body="""<h2>Por que resumir suas anotações funciona</h2>
<p>Reescrever as anotações de forma condensada obriga você a decidir o que importa e como as ideias se ligam. Esse esforço é justamente o objetivo: é uma forma de processamento ativo que tende a fixar o conteúdo melhor do que simplesmente reler páginas grifadas. O resumo também deixa você com um documento curto para revisar antes das provas, em vez de cinquenta páginas de anotações.</p>
<h2>Quando resumir</h2>
<p>De preferência <b>em até 24 horas</b> depois da aula, enquanto você ainda consegue completar lacunas de memória. Um resumo curto depois de cada aula é muito mais fácil do que resumir um semestre inteiro na semana da prova.</p>
<h2>Passo a passo</h2>
<ol class="checks">
<li><b>Complete as lacunas primeiro.</b> Termine os pontos pela metade com os slides, o livro ou as anotações de um colega.</li>
<li><b>Descubra a pergunta central da aula.</b> O que o tema de hoje tentava explicar? Escreva isso no topo.</li>
<li><b>Agrupe os pontos em três a cinco títulos.</b> Aulas divagam; seu resumo não deve.</li>
<li><b>Mantenha definições, exemplos-chave e fórmulas</b> exatamente como são - é isso que cai na prova.</li>
<li><b>Corte</b> repetições, piadas, avisos administrativos e o que você já sabe bem.</li>
<li><b>Acrescente perguntas.</b> Transforme cada título numa pergunta que você consiga responder de memória.</li>
<li><b>Liste palavras-chave</b> no final para revisão rápida.</li>
</ol>
<h2>Formatos que funcionam bem</h2>
<div class="table-scroll"><table>
<tr><th>Formato</th><th>Melhor para</th></tr>
<tr><td>Página no método Cornell (pistas, anotações, resumo)</td><td>A maioria das matérias; autoteste embutido</td></tr>
<tr><td>Tópicos hierarquizados</td><td>Aulas estruturadas e cheias de fatos</td></tr>
<tr><td>Mapa conceitual</td><td>Temas em que as relações importam</td></tr>
<tr><td>Resumo de um parágrafo + palavras-chave</td><td>Revisão semanal rápida</td></tr>
</table></div>
<p>Mais sobre isso em <a href="/pt/guias/metodos-de-anotacao/">métodos de anotação</a>.</p>
<div class="example"><b>Exemplo</b><p><i>Anotações originais (inventadas):</i> “oferta/demanda - preço sobe -> demanda cai (maioria dos bens) / exceções? luxo? / elasticidade = quanto a demanda reage / inelástica ex. alimentos básicos, remédios / elástica ex. refeições em restaurante / prof: provável questão de prova sobre elasticidade”</p><p><i>Resumo:</i> A demanda costuma cair quando o preço sobe, e a elasticidade mede a força dessa reação: itens essenciais, como alimentos básicos e remédios, são inelásticos, enquanto gastos opcionais, como refeições em restaurante, são elásticos.</p></div>
<h2>Erros comuns</h2>
<ul>
<li>Passar as anotações a limpo sem condensá-las.</li>
<li>Trocar definições por impressões gerais.</li>
<li>Nunca se testar - um resumo que você só relê é bem menos eficaz.</li>
<li>Deixar tudo para a semana da prova.</li>
</ul>
<h2>Transformar resumos em revisão</h2>
<p>Um resumo só ajuda se você usá-lo. Uma vez por semana, cubra o resumo e tente explicar cada título em voz alta ou numa folha em branco; depois confira o que ficou de fora. Antes das provas, junte os resumos semanais numa visão geral por tema e anote como os temas se conectam. Distribuir essas revisões curtas ao longo de várias semanas costuma funcionar muito melhor do que reler tudo no final, e mostra cedo quais aulas você precisa rever.</p>
<h2>Trabalhar com gravações</h2>
<p>Se as aulas são gravadas, use a gravação para completar lacunas e conferir definições, em vez de transcrever tudo. Anote os minutos das partes que quer rever.</p>
<h2>Usando um app</h2>
<p>Se você digita suas anotações, colá-las no Text Summary dá um Summary, um Highlight com o ponto principal da aula e uma lista de Keywords - um bom ponto de partida para fichas de revisão. Os resultados ficam em Summary Records com a data, então você encontra o resumo de cada semana de novo. Confira se definições e fórmulas continuam exatas e acrescente suas próprias perguntas: o aprendizado acontece quando você faz essa parte.</p>""",
     faq=[
        ("Qual deve ser o tamanho do resumo de uma aula?", "Cerca de uma página ou menos por aula. Se passar da metade das suas anotações originais, continue condensando."),
        ("Devo resumir os slides ou minhas anotações?", "Os dois: use os slides para garantir a precisão e suas anotações para o que o professor enfatizou ou explicou oralmente."),
        ("Vale a pena resumir se eu já tenho os slides?", "Sim. Os slides são o roteiro do professor; resumir obriga você a entender e ligar as ideias por conta própria."),
     ],
     related=["note-taking-methods", "students", "how-to-find-keywords"]),

dict(key="terms-and-conditions", kind="k1", lang="pt", path="/pt/resumir/termos-e-condicoes/", emoji="\U0001F4DC",
     title="Como ler e resumir termos e condições",
     desc="Dicas para ler e resumir termos e condições ou políticas de privacidade: o que conferir primeiro e o que anotar. Dicas gerais, não aconselhamento jurídico.",
     h1="Como ler e resumir termos e condições",
     intro="Pouca gente lê os termos de uso inteiros, mas um resumo focado nas partes que afetam você leva só alguns minutos. Estas são dicas gerais de leitura para ajudar a entender um documento - não são aconselhamento jurídico.",
     body="""<h2>Importante: isto não é aconselhamento jurídico</h2>
<p>Um resumo de termos e condições, feito por você ou por uma ferramenta, é apenas um apoio à leitura. O que vale é o texto completo, e as leis variam de país para país. Em contratos com consequências financeiras ou jurídicas reais - aluguel, emprego, empréstimo - leia o documento inteiro e consulte um profissional qualificado se algo não estiver claro.</p>
<h2>Onde olhar primeiro</h2>
<p>Termos de uso costumam ter títulos de seção parecidos. Use a busca do navegador para ir direto a eles:</p>
<div class="table-scroll"><table>
<tr><th>Seção</th><th>O que anotar</th></tr>
<tr><td>Pagamento, renovação, cancelamento</td><td>Como você é cobrado, se a renovação é automática, como e quando cancelar, reembolsos</td></tr>
<tr><td>Dados e privacidade</td><td>O que é coletado, como é usado, se é compartilhado ou vendido, como excluir</td></tr>
<tr><td>Seu conteúdo</td><td>Que direitos você concede sobre o que envia</td></tr>
<tr><td>Alterações nos termos</td><td>Se podem mudar sem aviso e como você é informado</td></tr>
<tr><td>Encerramento</td><td>Quando podem fechar sua conta e o que acontece com seus dados</td></tr>
<tr><td>Disputas</td><td>Onde e como os desacordos são resolvidos</td></tr>
</table></div>
<h2>Um método para resumir</h2>
<ol class="checks">
<li>Anote a data e a versão do documento - termos mudam.</li>
<li>Leia as seções acima e escreva uma linha em linguagem simples para cada uma.</li>
<li>Procure palavras como <i>automaticamente, taxa, terceiros, compartilhar, reter, renunciar, rescindir</i>.</li>
<li>Marque qualquer coisa surpreendente ou que você não esperaria.</li>
<li>Liste as perguntas que o texto não respondeu.</li>
</ol>
<div class="example"><b>Exemplo</b><p><i>Original (cláusula inventada):</i> “Sua assinatura será renovada automaticamente ao final de cada período de cobrança, a menos que você cancele com pelo menos 24 horas de antecedência do fim do período. O cancelamento passa a valer ao final do período atual, e os valores já pagos não são reembolsáveis, exceto quando exigido por lei.”</p><p><i>Resumo:</i> A assinatura se renova sozinha, a menos que seja cancelada pelo menos um dia antes do fim do período; cancelar impede a próxima renovação, mas não devolve o período atual, salvo quando a lei exigir.</p></div>
<h2>Dicas de linguagem simples</h2>
<ul>
<li>Traduza frases jurídicas longas para “você pode / você não pode / eles podem / eles vão”.</li>
<li>Mantenha as condições: “a menos que”, “exceto” e “pelo menos 24 horas” mudam completamente o sentido.</li>
<li>Não elimine exceções ao resumir - muitas vezes elas são a parte mais importante.</li>
<li>Cite a redação exata de tudo em que você possa precisar se apoiar depois.</li>
</ul>
<h2>Erros comuns</h2>
<ul>
<li>Confiar num resumo em vez do texto completo quando há muito em jogo.</li>
<li>Não perceber que os termos remetem a uma política de privacidade ou tabela de tarifas separada.</li>
<li>Resumir uma versão desatualizada.</li>
</ul>
<h2>Comparar dois serviços</h2>
<p>Se você está escolhendo entre apps ou serviços, resuma as mesmas seções de cada um numa pequena tabela: preço e renovação, cancelamento, compartilhamento de dados e exclusão da conta. Com os resumos lado a lado, as diferenças saltam aos olhos, e você só precisa voltar ao texto completo nos pontos que pesam na sua decisão.</p>
<h2>Usando um app</h2>
<p>Colar uma seção longa no Text Summary pode dar um Summary, um Highlight e Keywords rápidos para você se orientar antes da leitura atenta. Resumos de IA podem deixar de fora exceções e condições, que em textos jurídicos muitas vezes são o ponto principal, então sempre confirme na redação original qualquer detalhe que importe.</p>""",
     faq=[
        ("Posso confiar num resumo de termos e condições?", "Só como orientação. O que vale é o texto completo, e em acordos importantes você deve lê-lo inteiro ou buscar orientação profissional."),
        ("Qual parte dos termos é mais importante?", "Para a maioria das pessoas: pagamento e cancelamento, dados e privacidade, e quais direitos você concede sobre seu conteúdo."),
        ("Como acompanho as mudanças nos termos?", "Guarde uma cópia ou anote a data e a versão quando aceitar, e leia os avisos de atualização quando chegarem."),
     ],
     related=["check-ai-summaries", "professionals", "how-to-find-keywords"]),
]

# ---------------------------------------------------------------- k2: para quem
PAGES += [
dict(key="students", kind="k2", lang="pt", path="/pt/para-quem/estudantes/", emoji="\U0001F392",
     title="Resumo para estudantes: estude mais rápido e lembre mais",
     desc="Como estudantes podem usar resumos para ler mais rápido, revisar melhor e escrever trabalhos: técnicas práticas, dicas para provas e uso responsável de IA.",
     h1="Resumos para estudantes",
     intro="Saber resumir é uma das habilidades de estudo mais úteis que você pode desenvolver: ajuda a dar conta das leituras, a se preparar para provas e a escrever trabalhos melhores. Veja como fazer isso bem, com e sem IA.",
     body="""<h2>Onde os resumos ajudam mais</h2>
<ul>
<li><b>Leituras obrigatórias:</b> um resumo curto depois de cada texto ou capítulo evita ter que reler tudo para lembrar do conteúdo.</li>
<li><b>Revisão para provas:</b> condensar as anotações do semestre em poucas páginas mostra o que você já sabe e o que ainda não sabe.</li>
<li><b>Trabalhos e pesquisa:</b> resumos das suas fontes facilitam muito comparar autores e construir um argumento.</li>
<li><b>Trabalhos em grupo:</b> um resumo compartilhado deixa todo mundo alinhado rapidinho.</li>
</ul>
<h2>Resuma para aprender, não só para encurtar</h2>
<p>O aprendizado vem do esforço de decidir o que importa e explicar com suas próprias palavras. Alguns hábitos fazem esse esforço valer a pena:</p>
<ol class="checks">
<li><b>Feche o livro primeiro.</b> Depois de ler uma seção, escreva o que você lembra e só então confira e corrija.</li>
<li><b>Use suas próprias palavras.</b> Se você não consegue reformular uma ideia, provavelmente ainda não a entendeu.</li>
<li><b>Acrescente perguntas.</b> Transforme cada ponto principal em uma pergunta e teste-se depois.</li>
<li><b>Guarde definições e fórmulas exatas</b> - são os detalhes que as provas cobram.</li>
<li><b>Revise com frequência.</b> Revisões curtas espalhadas ao longo de dias e semanas rendem mais que uma única sessão longa.</li>
</ol>
<h2>Resumos para cada matéria</h2>
<div class="table-scroll"><table>
<tr><th>Matéria</th><th>Foque o resumo em</th></tr>
<tr><td>Ciências da natureza e exatas</td><td>Definições, processos, causa e efeito, fórmulas</td></tr>
<tr><td>História e ciências humanas</td><td>Fatos, causas, consequências, argumentos centrais e datas</td></tr>
<tr><td>Literatura</td><td>Enredo, transformação dos personagens, temas, citações-chave com número de página</td></tr>
<tr><td>Línguas</td><td>Ideias principais, vocabulário novo, expressões úteis</td></tr>
</table></div>
<div class="example"><b>Exemplo</b><p><i>Original (trecho de livro didático inventado):</i> “A fotossíntese ocorre principalmente nas folhas das plantas. Usando a energia da luz do sol, os cloroplastos transformam o gás carbônico do ar e a água do solo em glicose, que a planta usa como fonte de energia e para crescer. O oxigênio é liberado como subproduto.”</p><p><i>Resumo:</i> Na fotossíntese, as plantas usam a luz do sol para transformar gás carbônico e água em glicose, que lhes dá energia, liberando oxigênio.</p></div>
<h2>Como usar resumos de IA com responsabilidade</h2>
<p>Ferramentas de IA podem poupar tempo, mas trazem riscos reais para estudantes:</p>
<ul>
<li><b>Precisão:</b> resumos de IA podem perder nuances, misturar ideias ou errar fatos. Confira tudo o que for importante no texto original.</li>
<li><b>Integridade acadêmica:</b> entregar um resumo escrito por IA como se fosse seu pode violar as regras da sua escola ou faculdade. Leia as normas da disciplina e pergunte ao professor se tiver dúvida.</li>
<li><b>Citação:</b> cite a fonte original que você resumiu, não a ferramenta. Algumas instituições também pedem que você informe o uso de IA.</li>
<li><b>Aprendizado:</b> se a IA faz todo o resumo, você pula justamente a etapa que faz você memorizar.</li>
</ul>
<p>Um bom meio-termo: escreva seu próprio resumo primeiro e depois compare com um resumo de IA para ver o que ficou de fora - ou use o resumo de IA para decidir quais leituras merecem estudo mais aprofundado.</p>
<h2>Onde o Text Summary entra</h2>
<p>No iPhone ou iPad, cole um texto ou suas anotações digitadas no Text Summary e toque em "Summarize text". O resultado traz um parágrafo de Summary, um Highlight com o ponto principal e algumas Keywords - um jeito rápido de testar sua compreensão ou montar fichas de revisão. Os resultados anteriores ficam em "Summary Records" com a data, então os resumos do semestre inteiro são fáceis de encontrar de novo. Para extrair frases-chave sem o app, experimente o <a href="/pt/resumir-texto/">resumidor online gratuito</a>.</p>""",
     faq=[
        ("Usar um resumidor é cola?", "Usar para entender um texto costuma ser aceitável; entregar o resultado como trabalho seu muitas vezes não é. Quem decide são as regras da sua instituição, então confira."),
        ("Como citar algo que eu resumi?", "Cite o autor e a obra originais no padrão exigido (por exemplo, ABNT), exatamente como faria com uma paráfrase."),
        ("Qual é o melhor jeito de revisar usando resumos?", "Teste-se com perguntas tiradas dos seus resumos em vez de só relê-los, e distribua as revisões ao longo de vários dias."),
        ("Qual deve ser o tamanho dos meus resumos de estudo?", "Curtos o bastante para revisar rápido: mais ou menos uma página por aula ou capítulo é uma boa meta."),
     ],
     related=["lecture-notes", "summarize-without-plagiarism", "note-taking-methods"]),

dict(key="researchers", kind="k2", lang="pt", path="/pt/para-quem/pesquisadores/", emoji="\U0001F9EA",
     title="Resumos para pesquisadores: revisão de literatura mais fácil",
     desc="Como pesquisadores usam resumos para triar artigos, montar a revisão de literatura e organizar fichamentos, e onde os resumos de IA ajudam ou falham.",
     h1="Resumos para pesquisadores",
     intro="Pesquisar significa ler muito mais do que dá para lembrar. Um hábito consistente de resumir transforma essas leituras em um acervo pesquisável e reaproveitável para revisões de literatura, projetos e artigos.",
     body="""<h2>Resumos em três níveis de profundidade</h2>
<p>Nem todo artigo merece o mesmo esforço. Muitos pesquisadores trabalham em camadas:</p>
<div class="table-scroll"><table>
<tr><th>Etapa</th><th>Resumo</th><th>Objetivo</th></tr>
<tr><td>Triagem</td><td>Uma ou duas frases</td><td>Decidir se o artigo é relevante</td></tr>
<tr><td>Fichamento</td><td>Resumo estruturado, 100-200 palavras</td><td>Registrar pergunta, método, resultados e limitações</td></tr>
<tr><td>Síntese</td><td>Resumos temáticos que cruzam vários artigos</td><td>Comparar achados, identificar lacunas, construir argumentos</td></tr>
</table></div>
<h2>Uma ficha estruturada para cada artigo</h2>
<ol class="checks">
<li>Referência completa e um identificador estável, como o DOI.</li>
<li>Pergunta de pesquisa ou objetivo.</li>
<li>Desenho do estudo, amostra e contexto.</li>
<li>Principais resultados, com os números-chave copiados exatamente.</li>
<li>Conclusões dos autores.</li>
<li>Limitações - as apontadas pelos autores e as que você percebeu.</li>
<li>Relação com o seu projeto, em uma linha.</li>
<li>Palavras-chave ou tags para encontrar depois.</li>
</ol>
<p>Os dois últimos itens são os que mais gente pula - e de que mais se arrepende depois. Veja <a href="/pt/resumir/artigo-cientifico/">como resumir um artigo científico</a> para um passo a passo completo.</p>
<h2>Dos resumos à síntese</h2>
<p>Uma revisão de literatura não é uma lista de resumos. Quando você já tem fichas de muitos artigos, agrupe-os por tema, método ou resultado e escreva um resumo de cada grupo: onde os estudos concordam, onde divergem e por que podem divergir (amostra, instrumentos, contexto). Os resumos individuais são a matéria-prima; a síntese é a sua contribuição.</p>
<div class="example"><b>Exemplo</b><p><i>Original (resultados inventados de três estudos):</i> “O estudo A constatou que um aplicativo de leitura ampliou o vocabulário de crianças de 9 anos ao longo de 8 semanas. O estudo B não encontrou diferença em crianças de 12 anos em 4 semanas. O estudo C, com adultos, observou ganhos apenas entre os participantes que usaram o aplicativo todos os dias.”</p><p><i>Resumo de síntese:</i> As evidências sobre aplicativos de leitura são mistas: há ganhos com crianças mais novas, uso mais longo ou prática diária, o que sugere que idade e exposição pesam mais do que o aplicativo em si.</p></div>
<h2>Onde os resumos de IA ajudam - e onde não ajudam</h2>
<p><b>Úteis:</b> triar grandes volumes de resultados de busca, entender a ideia geral de um artigo fora da sua área, gerar um primeiro rascunho de ficha que você depois corrige, extrair palavras-chave para tags.</p>
<p><b>Arriscados:</b> reproduzir números exatos, separar resultados de especulação, captar ressalvas metodológicas e qualquer caso em que um detalhe sutil muda o sentido. Resumos de IA também podem afirmar com segurança coisas que o artigo não diz. Nunca cite um artigo com base apenas em um resumo.</p>
<p>Verifique as políticas da sua instituição, da agência de fomento e das revistas-alvo sobre o uso de IA, e não cole dados inéditos, confidenciais ou de participantes em ferramentas externas.</p>
<h2>Resumos fáceis de encontrar</h2>
<p>Um resumo que você não encontra é trabalho perdido. Guarde cada ficha junto com a referência, de preferência em um gerenciador de referências ou em um único sistema de notas pesquisável, e use tags consistentes para temas, métodos e populações. Anote a data da leitura e se você leu o artigo inteiro ou só fez a triagem. Quando voltar a um tema meses depois, essas informações mostram na hora em quais resumos você pode confiar e quais pedem uma nova olhada no artigo.</p>
<h2>Onde o Text Summary entra</h2>
<p>Para uma primeira leitura rápida no celular ou no tablet, cole um abstract, uma seção de discussão ou suas próprias anotações no Text Summary. Você recebe um Summary, um Highlight com o ponto central e Keywords que podem virar tags no seu gerenciador de referências. O "Summary Records" guarda cada resultado com a data. Trate tudo isso como apoio à triagem e confira cada informação no artigo antes de usá-la no seu texto.</p>""",
     faq=[
        ("Quão detalhado deve ser meu fichamento?", "O suficiente para você não precisar reabrir o artigo para citar corretamente o resultado principal - geralmente 100-200 palavras em uma estrutura fixa."),
        ("Resumos de IA podem substituir a leitura do artigo?", "Não para nada que você vá citar ou usar como base. Servem apenas para triagem e orientação."),
        ("Como organizar resumos para uma revisão de literatura?", "Marque cada um com temas e métodos e depois agrupe-os para comparar resultados, em vez de descrever os artigos um por um."),
     ],
     related=["research-paper", "how-to-write-an-abstract", "check-ai-summaries"]),

dict(key="professionals", kind="k2", lang="pt", path="/pt/para-quem/profissionais/", emoji="\U0001F4BC",
     title="Resumos no trabalho: relatórios, e-mails e reuniões",
     desc="Como profissionais usam resumos para ganhar tempo no trabalho: informar gestores, registrar reuniões, digerir relatórios e escrever e-mails que são lidos.",
     h1="Resumos para profissionais",
     intro="No trabalho, quem consegue dizer com clareza o que importa poupa o tempo de todo mundo. Resumos ajudam você a digerir relatórios e conversas mais rápido e tornam suas atualizações e e-mails muito mais fáceis de colocar em prática.",
     body="""<h2>Onde resumir compensa no trabalho</h2>
<ul>
<li><b>Reportar à liderança:</b> gestores e clientes querem a conclusão primeiro. Um resumo de três linhas muitas vezes decide se o seu documento longo será lido.</li>
<li><b>Reuniões:</b> um registro claro das decisões e próximos passos evita reuniões repetidas. Veja <a href="/pt/resumir/notas-de-reuniao/">como resumir notas de reunião</a>.</li>
<li><b>E-mail:</b> resumir uma longa troca de mensagens para um colega que acabou de entrar no assunto poupa meia hora dele. Veja <a href="/pt/resumir/email/">como resumir e-mails</a>.</li>
<li><b>Relatórios e pesquisas:</b> transformar um relatório setorial de 40 páginas em meia página que a equipe vai de fato ler.</li>
<li><b>Passagem de bastão:</b> um resumo de como está o projeto é o documento mais valioso que você pode deixar antes de sair de férias.</li>
</ul>
<h2>Comece pela conclusão</h2>
<p>Muitos guias de escrita profissional recomendam colocar a conclusão ou o pedido logo no início - o chamado BLUF, do inglês "bottom line up front". Compare:</p>
<div class="table-scroll"><table>
<tr><th>Conclusão escondida</th><th>Conclusão primeiro</th></tr>
<tr><td>“Após nossa análise dos dados do 2º trimestre de todas as regiões, e depois de várias conversas com os líderes de vendas, identificamos uma série de padrões...”</td><td>“Recomendação: transferir 15% da verba de eventos para campanhas online. Os dados do 2º trimestre mostram que os leads online converteram duas vezes mais, a um custo menor.”</td></tr>
</table></div>
<h2>Uma estrutura rápida para qualquer resumo profissional</h2>
<ol class="checks">
<li><b>Conclusão:</b> o resultado, a decisão necessária ou o pedido.</li>
<li><b>Por quê:</b> dois ou três fatos-chave que sustentam a conclusão.</li>
<li><b>Próximos passos:</b> ações, responsáveis, prazos.</li>
<li><b>Onde saber mais:</b> link ou anexo com os detalhes.</li>
</ol>
<div class="example"><b>Exemplo</b><p><i>Original (atualização de status inventada):</i> “Nesta semana terminamos os testes do novo checkout no Android e encontramos dois pequenos problemas de layout, ambos já corrigidos. Os testes no iOS começaram na quarta-feira e estão mais ou menos na metade. O provedor de pagamentos confirmou que o ambiente de testes dele ficará fora do ar para manutenção na segunda-feira, então passamos a rodada final de testes para terça.”</p><p><i>Resumo:</i> O checkout está dentro do prazo: os testes no Android terminaram e os ajustes foram feitos, o iOS está na metade, e o teste final passa de segunda para terça por causa da manutenção do provedor de pagamentos.</p></div>
<h2>Dicas para resumos que as pessoas leem</h2>
<ul>
<li>Escreva para um leitor específico. O que essa pessoa precisa decidir ou fazer?</li>
<li>Dê contexto aos números (“alta de 12% sobre o trimestre anterior”), não apenas valores soltos.</li>
<li>Corte o jargão que o leitor não domina.</li>
<li>Faça caber em uma tela.</li>
</ul>
<h2>Resumos de IA no trabalho</h2>
<p>A IA pode entregar um primeiro rascunho rápido de resumo, mas a responsabilidade pelo que você envia continua sendo sua. Confira números, nomes e compromissos na fonte e siga a política da sua empresa sobre quais documentos podem ser colados em ferramentas externas - dados de clientes, pessoais e confidenciais muitas vezes não podem.</p>
<h2>Resumos em apresentações</h2>
<p>O mesmo princípio vale para slides. Abra com um único slide que apresente a conclusão e a recomendação e use os demais como evidência. Se alguém da diretoria tiver só cinco minutos, esse primeiro slide é a sua apresentação inteira - garanta que ele se sustente sozinho e termine com uma breve recapitulação das decisões e dos próximos passos.</p>
<h2>Onde o Text Summary entra</h2>
<p>Quando você tem um artigo longo, uma seção de relatório ou uma newsletter para ler entre uma reunião e outra, cole o texto no Text Summary no iPhone ou iPad. O Summary, o Highlight e as Keywords trazem o essencial em segundos, o botão de leitura em voz alta permite ouvir em trânsito e o "Summary Records" guarda os resultados anteriores com a data. Reescreva o resultado com suas palavras antes de compartilhá-lo.</p>""",
     faq=[
        ("O que significa BLUF?", "Bottom line up front, ou “conclusão primeiro”: comece pela conclusão, recomendação ou pedido e depois traga os detalhes que a sustentam."),
        ("Qual deve ser o tamanho de um resumo para meu gestor?", "O ideal é que dê para ler em menos de um minuto - algumas linhas ou tópicos, com um link para o documento completo."),
        ("Posso colar documentos da empresa em ferramentas de IA?", "Só se a política da sua empresa permitir. Na dúvida, pergunte e remova as informações confidenciais."),
     ],
     related=["report", "email", "meeting-notes"]),

dict(key="writers", kind="k2", lang="pt", path="/pt/para-quem/escritores/", emoji="\U0001F58B️",
     title="Resumos para escritores: sinopses, textos de capa e pesquisa",
     desc="Como escritores e blogueiros usam resumos: pitch em uma frase, sinopse, texto de quarta capa, meta description, notas de pesquisa e revisão do rascunho.",
     h1="Resumos para escritores",
     intro="Escritores resumem o tempo todo: ao apresentar uma história, condensar a pesquisa, escrever um texto de capa ou uma meta description, ou ao verificar se um rascunho realmente transmite a ideia. Cada situação pede um tipo de resumo um pouco diferente.",
     body="""<h2>Os resumos de que um escritor precisa</h2>
<div class="table-scroll"><table>
<tr><th>Tipo</th><th>Tamanho típico</th><th>Objetivo</th></tr>
<tr><td>Logline ou pitch de uma frase</td><td>Uma frase</td><td>Dizer do que trata a obra e por que ela é interessante</td></tr>
<tr><td>Sinopse</td><td>Muitas vezes de uma a duas páginas para um romance, mas siga as orientações de cada agente ou editora</td><td>Mostrar a história completa, incluindo o final</td></tr>
<tr><td>Texto de quarta capa</td><td>Cerca de 100-200 palavras</td><td>Fisgar o leitor sem entregar o final</td></tr>
<tr><td>Linha fina ou subtítulo de matéria</td><td>Uma ou duas frases</td><td>Dizer ao leitor o que ele vai encontrar no texto</td></tr>
<tr><td>Meta description</td><td>Cerca de 150-160 caracteres</td><td>Resumir uma página da web nos resultados de busca</td></tr>
</table></div>
<p>Repare na diferença entre sinopse e texto de capa: a sinopse revela tudo, inclusive o final; o texto de capa vende a premissa e guarda o desfecho.</p>
<h2>Resuma o seu próprio rascunho</h2>
<p>Um dos melhores testes de revisão é escrever um resumo curto do seu rascunho <b>sem olhar para ele</b>. Se for difícil, talvez o texto ainda não tenha um centro claro. Depois compare o resumo com o rascunho: cada seção deve servir à ideia que você acabou de anotar. As que não servem são candidatas ao corte.</p>
<p>Outro teste útil é passar o rascunho por um resumidor e ver o que volta. Se o Highlight ou as frases-chave não correspondem ao que você acha que o texto diz, os leitores também podem não captar sua ideia.</p>
<h2>Resumos para pesquisa</h2>
<ol class="checks">
<li>Resuma cada fonte com suas palavras enquanto lê, junto com a referência completa.</li>
<li>Marque bem as citações literais para nunca confundi-las depois com a sua paráfrase.</li>
<li>Anote números de página ou URLs e a data de acesso.</li>
<li>Escreva uma linha sobre como a fonte se encaixa no seu texto.</li>
</ol>
<p>Separar citações e resumos desde o início é a forma mais simples de evitar plágio acidental. Veja <a href="/pt/guias/resumir-sem-plagio/">como resumir sem plágio</a>.</p>
<div class="example"><b>Exemplo</b><p><i>Original (premissa de história inventada):</i> “Depois da morte do avô, uma técnica de som herda a coleção de fitas antigas dele e descobre que uma das gravações registra uma conversa sobre o incêndio que destruiu o moinho da cidade cinquenta anos antes - um incêndio que todos sempre ouviram ter sido acidental.”</p><p><i>Pitch de uma frase:</i> Uma técnica de som encontra, entre as fitas do avô recém-falecido, uma gravação que indica que o famoso incêndio do moinho da cidade não foi acidente.</p></div>
<h2>Dicas para resumos enxutos</h2>
<ul>
<li>Use substantivos concretos e verbos na voz ativa; corte os adjetivos primeiro.</li>
<li>Nomeie o conflito ou a pergunta central.</li>
<li>No pitch, deixe claro o que está em jogo.</li>
<li>Conte: use um <a href="/pt/contador-de-palavras/">contador de palavras e caracteres</a> quando houver um limite rígido.</li>
</ul>
<h2>Resumindo entrevistas e fontes</h2>
<p>Depois de uma entrevista, escreva um resumo curto enquanto ela ainda está fresca: as três coisas mais importantes que a pessoa disse, os fatos que você precisa checar e as melhores falas diretas com a minutagem. Marque com clareza o que é citação e o que é paráfrase sua. Isso acelera a redação e protege você de citar alguém errado depois.</p>
<h2>Onde o Text Summary entra</h2>
<p>Cole um rascunho, a transcrição de uma entrevista ou notas de pesquisa no Text Summary no iPhone ou iPad para ver um Summary, um Highlight e Keywords. O Highlight é um bom teste para saber se sua ideia principal está aparecendo, e as Keywords podem sugerir tags ou termos de busca. Use o app como espelho, não como ghostwriter - seu pitch e seu texto de capa devem continuar soando como você.</p>""",
     faq=[
        ("Qual a diferença entre sinopse e texto de quarta capa?", "A sinopse resume a história inteira, incluindo o final, geralmente para agentes ou editores. O texto de capa é um texto de divulgação que fisga o leitor sem spoilers."),
        ("Qual o tamanho de uma meta description?", "Os buscadores costumam exibir cerca de 150-160 caracteres, então procure fazer um resumo completo dentro desse limite."),
        ("Como resumir pode me ajudar a revisar?", "Se você não consegue resumir o rascunho em uma ou duas frases, o foco pode estar confuso; seções que não servem ao resumo muitas vezes podem sair."),
     ],
     related=["tldr-meaning", "summary-vs-paraphrase", "how-to-find-keywords"]),

dict(key="teachers", kind="k2", lang="pt", path="/pt/para-quem/professores/", emoji="\U0001F34E",
     title="Como ensinar a fazer resumo: atividades e dicas para professores",
     desc="Como ensinar a escrever resumos: atividades para a sala de aula, uma rubrica simples, apoio para diferentes níveis e como falar de resumidores de IA.",
     h1="Resumos para professores",
     intro="Resumir é uma habilidade central de leitura e escrita, e muitas vezes os alunos acham mais difícil do que esperavam. Estas ideias ajudam você a ensiná-la passo a passo e a conversar com franqueza com a turma sobre resumidores de IA.",
     body="""<h2>Por que os alunos têm dificuldade com resumos</h2>
<p>É comum os alunos copiarem frases, incluírem todos os detalhes, darem a própria opinião ou deixarem escapar a ideia principal. No fundo, são duas habilidades: <b>identificar o que importa</b> e <b>reformular com outras palavras</b>. Ensiná-las separadamente ajuda.</p>
<h2>Atividades para a sala de aula</h2>
<ol class="checks">
<li><b>Vire manchete:</b> os alunos escrevem uma manchete de até oito palavras para um parágrafo. Isso os obriga a encontrar a ideia principal.</li>
<li><b>Resumo que encolhe:</b> resumir um texto em 50 palavras, depois em 25, depois em 10. Discuta o que foi cortado em cada etapa.</li>
<li><b>Manter, cortar, juntar:</b> entregue um parágrafo e peça que marquem cada frase como essencial, de apoio ou dispensável.</li>
<li><b>Alguém-Queria-Mas-Então-Por fim:</b> um roteiro clássico para textos narrativos que conduz os alunos mais novos por personagem, objetivo, problema, solução e desfecho.</li>
<li><b>Esconda o texto:</b> os alunos leem, fecham o livro e escrevem o que lembram; depois conferem e corrigem.</li>
<li><b>Compare resumos:</b> mostre dois ou três resumos do mesmo texto e deixe a turma avaliar qual é o melhor e por quê.</li>
</ol>
<h2>Uma rubrica simples</h2>
<div class="table-scroll"><table>
<tr><th>Critério</th><th>Resumo bem feito</th></tr>
<tr><td>Ideia principal</td><td>Apresenta o ponto central com precisão, logo no início</td></tr>
<tr><td>Apoio essencial</td><td>Inclui os pontos importantes, não detalhes secundários</td></tr>
<tr><td>Palavras próprias</td><td>Parafraseado; qualquer citação está marcada e referenciada</td></tr>
<tr><td>Neutralidade</td><td>Sem opinião pessoal; ideias atribuídas ao autor</td></tr>
<tr><td>Concisão</td><td>Dentro do limite de tamanho, sem repetições</td></tr>
</table></div>
<div class="example"><b>Exemplo</b><p><i>Original (texto de aula inventado):</i> “As abelhas são importantes para muitas lavouras. Ao passar de flor em flor coletando néctar, elas carregam pólen, de que as plantas precisam para produzir frutos e sementes. Quando o número de abelhas cai, os agricultores podem ter colheitas menores.”</p><p><i>Modelo de resumo do aluno:</i> As abelhas ajudam as lavouras a produzir ao levar pólen de uma flor a outra, por isso menos abelhas podem significar colheitas menores.</p></div>
<h2>Falando sobre resumidores de IA</h2>
<p>Os alunos vão encontrar resumidores de IA, sejam eles permitidos na sua aula ou não. Algumas conversas que ajudam:</p>
<ul>
<li><b>Deixe a regra explícita</b> em cada atividade: permitido, permitido com declaração de uso ou proibido.</li>
<li><b>Critiquem juntos o resultado da IA.</b> Peça aos alunos que comparem um resumo de IA com o texto original e encontrem o que falta, o que foi distorcido ou acrescentado. Isso desenvolve exatamente o senso crítico que um resumo exige.</li>
<li><b>Avalie o processo</b> além do produto - anotações, rascunhos e reflexões mostram a compreensão.</li>
<li><b>Discuta citação:</b> a fonte é sempre o autor original, qualquer que seja a ferramenta usada.</li>
</ul>
<h2>Diferenciando o ensino</h2>
<p>Para leitores mais novos ou menos seguros, ofereça inícios de frase (“O texto fala principalmente sobre...”, “O autor explica que...”) e textos mais curtos, com estrutura clara. Para alunos avançados, use textos argumentativos com contra-argumentos ou peça resumos com tamanho fixo.</p>
<h2>Dando devolutivas sobre resumos</h2>
<p>Uma devolutiva focada funciona melhor do que marcar todos os erros. Peça aos alunos que sublinhem a frase com a ideia principal e confira essa frase primeiro; se ela estiver errada, o resto também estará. Depois destaque os trechos copiados e as opiniões que escaparam. Fazer o aluno reescrever um resumo a partir da sua devolutiva ensina mais do que escrever vários resumos novos.</p>
<h2>Onde o Text Summary entra</h2>
<p>No iPhone ou iPad, o Text Summary gera um Summary, um Highlight e Keywords a partir de qualquer texto colado. Esse resultado em três partes pode virar um bom disparador em sala: o Highlight corresponde à ideia principal que os alunos encontraram? As Keywords são as certas? Usado para comparação e discussão, ele apoia a habilidade em vez de substituí-la. Siga as regras da sua escola sobre o uso de ferramentas de IA pelos alunos.</p>""",
     faq=[
        ("Com que idade os alunos podem aprender a resumir?", "O reconto simples começa cedo; o resumo estruturado de textos informativos costuma ser ensinado nos anos finais do ensino fundamental I e aperfeiçoado no fundamental II e no ensino médio."),
        ("Como fazer os alunos pararem de copiar frases?", "Peça que escrevam o resumo com o texto escondido e só depois confiram a precisão."),
        ("Os alunos devem poder usar resumidores de IA?", "Depende da política da escola e dos seus objetivos de aprendizagem. Deixar a regra clara em cada atividade funciona melhor do que uma proibição genérica."),
     ],
     related=["how-to-write-a-summary", "check-ai-summaries", "students"]),

dict(key="language-learners", kind="k2", lang="pt", path="/pt/para-quem/estudantes-de-idiomas/", emoji="\U0001F30D",
     title="Resumos para quem estuda idiomas: leia e escreva melhor",
     desc="Como quem estuda idiomas pode usar resumos para ler textos longos, ampliar o vocabulário e praticar a escrita em inglês, com dicas por nível e expressões.",
     h1="Resumos para quem estuda idiomas",
     intro="Resumir é um exercício poderoso para quem está aprendendo um idioma: junta compreensão de leitura, vocabulário e escrita em uma única tarefa. Também é um tipo de questão comum em muitos exames de proficiência.",
     body="""<h2>Por que resumir ajuda a aprender</h2>
<ul>
<li><b>Compreensão:</b> não dá para resumir o que você não entendeu, então o resumo mostra com honestidade onde estão as lacunas.</li>
<li><b>Vocabulário:</b> reformular ideias obriga você a usar sinônimos e estruturas novas.</li>
<li><b>Escrita:</b> o resumo é uma prática de escrita curta e focada, com um modelo claro - o texto original.</li>
<li><b>Exames:</b> muitos exames de idioma e de admissão em universidades incluem tarefas de resumo ou de leitura e escrita integradas.</li>
</ul>
<h2>Um método para estudantes de idiomas</h2>
<ol class="checks">
<li><b>Escolha o texto certo.</b> Um pouco acima do seu nível e curto o bastante para ler duas vezes.</li>
<li><b>Primeira leitura: só a ideia geral.</b> Não use dicionário. Do que o texto trata?</li>
<li><b>Segunda leitura: os detalhes.</b> Procure apenas as palavras de que você precisa para entender os pontos principais.</li>
<li><b>Encontre a ideia principal</b> e escreva-a em uma frase simples.</li>
<li><b>Escreva o resumo</b> com o texto fechado, usando frases que você domina.</li>
<li><b>Compare e corrija.</b> Confira o sentido no texto e a gramática com um professor, um colega ou material de referência.</li>
<li><b>Mantenha uma lista de vocabulário</b> com as palavras e expressões novas que você usou.</li>
</ol>
<h2>Expressões úteis para resumos em inglês</h2>
<div class="table-scroll"><table>
<tr><th>Função</th><th>Expressões</th></tr>
<tr><td>Apresentar o texto</td><td>The article / text is about... ; In this essay, the author...</td></tr>
<tr><td>Relatar ideias</td><td>The author argues / explains / suggests / points out that...</td></tr>
<tr><td>Acrescentar um ponto</td><td>She also notes that... ; In addition, ...</td></tr>
<tr><td>Contrastar</td><td>However, ... ; On the other hand, ...</td></tr>
<tr><td>Concluir</td><td>The author concludes that... ; Overall, the text shows...</td></tr>
</table></div>
<div class="example"><b>Exemplo</b><p><i>Original (texto inventado):</i> “Many people think learning a language as an adult is almost impossible. In fact, adults often learn grammar and vocabulary faster than children at first, because they can use strategies and study on purpose. Children tend to have an advantage mainly in pronunciation over the long term.”</p><p><i>Summary:</i> The text explains that adults can learn languages well and often progress faster than children at first, although children usually develop better pronunciation in the long run.</p><p><i>Em português, para conferir:</i> O texto explica que adultos podem aprender idiomas bem e muitas vezes avançam mais rápido que as crianças no início, embora as crianças costumem desenvolver uma pronúncia melhor a longo prazo.</p></div>
<h2>Dicas por nível</h2>
<p><b>Iniciante:</b> resuma textos bem curtos em duas ou três frases simples. Nessa fase, tudo bem usar algumas palavras do próprio texto.</p>
<p><b>Intermediário:</b> tente reformular a maior parte das ideias, use conectivos e respeite um limite de palavras.</p>
<p><b>Avançado:</b> resuma textos argumentativos com precisão, usando verbos de relato neutros e sem opinião pessoal.</p>
<h2>Erros comuns de quem estuda idiomas</h2>
<ul>
<li>Traduzir palavra por palavra na cabeça em vez de pensar no sentido.</li>
<li>Copiar expressões longas porque parecem corretas, o que esconde o que você realmente entendeu.</li>
<li>Acrescentar opiniões com “I think”, que não cabem em um resumo.</li>
<li>Esquecer os conectivos, fazendo o resumo parecer uma lista.</li>
<li>Escrever demais: escolha os pontos principais, pare e revise a gramática.</li>
</ul>
<h2>Usando um app para conferir</h2>
<p>A interface do app Text Summary é em inglês. Depois de escrever seu próprio resumo em inglês, você pode colar o texto original no app e comparar sua versão com o Summary, o Highlight e as Keywords. Você encontrou o mesmo ponto principal? As Keywords trazem palavras que você deveria aprender? O botão de leitura em voz alta também permite ouvir o resumo, o que ajuda na compreensão oral e na pronúncia. Faça seu resumo primeiro - é aí que o aprendizado acontece.</p>""",
     faq=[
        ("Devo resumir em português ou no idioma que estou aprendendo?", "Para praticar o idioma, escreva na língua que você está aprendendo. Resumir um texto em inglês em português pode ajudar a checar a compreensão, mas é outra habilidade."),
        ("Posso copiar palavras do original?", "No nível iniciante, copiar um pouco não tem problema. Conforme você avança, tente reformular, mantendo apenas os termos-chave que não têm sinônimo simples."),
        ("Com que frequência devo praticar resumos?", "Um resumo curto algumas vezes por semana desenvolve a habilidade mais rápido do que uma única sessão longa."),
     ],
     related=["summary-vs-paraphrase", "how-to-write-a-summary", "how-to-find-keywords"]),
]

# ---------------------------------------------------------------- k3: guias
PAGES += [
dict(key="how-to-write-a-summary", kind="k3", lang="pt", path="/pt/guias/como-fazer-um-resumo/", emoji="\U0001F9ED",
     title="Como fazer um resumo: 7 passos com exemplo",
     desc="Como fazer um resumo em sete passos claros: encontre a ideia principal, marque os pontos-chave, escreva com suas palavras e revise. Com exemplo e erros comuns.",
     h1="Como fazer um resumo",
     intro="Um resumo é uma reformulação curta e fiel da ideia principal e dos pontos-chave de um texto, escrita com suas próprias palavras. O método abaixo funciona para quase tudo, de uma notícia a um capítulo de livro didático.",
     body="""<h2>O que faz um bom resumo</h2>
<p>Um bom resumo é <b>fiel</b> (não muda o sentido), <b>completo</b> (cobre a ideia principal e os pontos de apoio mais importantes), <b>conciso</b> (sem exemplos, repetições ou detalhes menores), <b>neutro</b> (sem opiniões suas) e escrito com <b>suas próprias palavras</b>. Ele deve fazer sentido para alguém que não leu o original.</p>
<h2>Sete passos</h2>
<ol class="checks">
<li><b>Saiba o objetivo e o limite.</b> Para quem é o resumo e qual pode ser o tamanho dele?</li>
<li><b>Leia o texto inteiro uma vez</b> para entendê-lo como um todo. Não faça anotações ainda.</li>
<li><b>Encontre a ideia principal.</b> Pergunte: qual é a única coisa que o autor quer que eu entenda? Escreva isso em uma frase.</li>
<li><b>Identifique os pontos-chave.</b> Releia e marque as ideias que sustentam a ideia principal - normalmente uma por seção ou grupo de parágrafos.</li>
<li><b>Escreva sem olhar.</b> Feche o texto e escreva a ideia principal seguida dos pontos-chave com suas palavras. Isso evita a cópia.</li>
<li><b>Revise tamanho e fluidez.</b> Corte o que não for essencial, junte pontos relacionados e acrescente conectivos.</li>
<li><b>Confira com a fonte.</b> Cada afirmação está correta? Você acrescentou algo que não está lá? As expressões exatas estão entre aspas e com citação?</li>
</ol>
<h2>Como começar um resumo</h2>
<p>Em resumos acadêmicos ou formais, uma abertura comum cita o autor, o título e a ideia principal:</p>
<ul>
<li>"Em <i>Título</i>, Autor defende que..."</li>
<li>"O artigo <i>Título</i> (ano), de Autor, explica como..."</li>
<li>"Este relatório da Organização conclui que..."</li>
</ul>
<p>Em anotações ou resumos informais, comece direto pela ideia principal.</p>
<h2>O que deixar de fora</h2>
<div class="table-scroll"><table>
<tr><th>Geralmente se corta</th><th>Por quê</th></tr>
<tr><td>Exemplos, histórias, anedotas</td><td>Eles ilustram um ponto; fique com o ponto</td></tr>
<tr><td>Repetições</td><td>O autor pode dizer a mesma coisa de vários jeitos</td></tr>
<tr><td>Estatísticas detalhadas</td><td>Mantenha só o número que sustenta a conclusão</td></tr>
<tr><td>Citações longas</td><td>Parafraseie; cite só o que não dá para reformular</td></tr>
<tr><td>Sua opinião</td><td>Cabe numa resenha ou resposta, não num resumo</td></tr>
</table></div>
<div class="example"><b>Exemplo</b><p><i>Original (trecho inventado):</i> "As bibliotecas deixaram de ser apenas lugares para pegar livros emprestados. Muitas hoje emprestam ferramentas, oferecem internet gratuita e dão cursos sobre tudo, de como montar um currículo a programação. Para quem não tem computador em casa, a biblioteca pode ser o único lugar para preencher formulários on-line ou procurar emprego. Com cada vez mais serviços migrando para a internet, esse papel está ficando mais importante, e não menos."</p><p><i>Resumo:</i> As bibliotecas ampliaram sua função para além do empréstimo de livros, oferecendo internet, cursos e outros serviços, cada vez mais essenciais para quem não tem computador em casa à medida que os serviços migram para a internet.</p></div>
<h2>Erros comuns</h2>
<ul>
<li>Seguir o texto parágrafo por parágrafo e acabar com uma cópia encurtada.</li>
<li>Trocar só algumas palavras das frases originais (fica perto demais da fonte).</li>
<li>Perder a ideia principal porque o texto começa com uma história.</li>
<li>Acrescentar interpretação, julgamento ou informações de fora.</li>
<li>Ignorar o limite de palavras.</li>
</ul>
<h2>Ferramentas que ajudam</h2>
<p>Um contador de palavras ajuda a respeitar o limite, e o nosso <a href="/pt/resumir-texto/">resumidor on-line gratuito</a> mostra quais frases carregam mais informação, um bom mapa para o passo 4. Para um rascunho novo feito por IA no iPhone ou iPad, o Text Summary devolve um Summary, um Highlight e Keywords; compare com o seu resumo e confira com a fonte. Se o resumo for para a escola ou faculdade, siga as regras da instituição sobre ferramentas de IA.</p>""",
     faq=[
        ("Como encontro a ideia principal de um texto?", "Observe o título, a introdução e a conclusão e pergunte o que todos os parágrafos estão sustentando. Tente dizer isso em uma única frase."),
        ("Um resumo pode ter citações?", "Uma citação curta pode entrar se for essencial e vier com a referência, mas a maior parte do resumo deve estar com suas palavras."),
        ("O resumo precisa ter conclusão?", "Ele deve incluir a conclusão do autor. Não precisa de um parágrafo final com uma conclusão sua."),
        ("Em que tempo verbal escrevo?", "O presente é o padrão para relatar o que um texto diz: o autor defende, o estudo mostra."),
     ],
     related=["how-long-should-a-summary-be", "summary-vs-paraphrase", "summarize-without-plagiarism"]),

dict(key="summary-vs-paraphrase", kind="k3", lang="pt", path="/pt/guias/diferenca-entre-resumo-e-parafrase/", emoji="\U0001F501",
     title="Diferença entre resumo, paráfrase e citação (com exemplos)",
     desc="Diferença entre resumo e paráfrase: o que é cada um, qual o tamanho, quando usar e como citar, com exemplos lado a lado e uma tabela comparativa rápida.",
     h1="Diferença entre resumo e paráfrase (e citação)",
     intro="Resumir, parafrasear e citar são as três formas de usar ideias de outra pessoa no seu texto. Elas diferem em tamanho, redação e objetivo, e as três exigem referência à fonte.",
     body="""<h2>A resposta curta</h2>
<p>Um <b>resumo</b> condensa as ideias principais de um texto inteiro, ou de uma grande parte dele, numa versão bem mais curta e com suas palavras. Uma <b>paráfrase</b> reformula um trecho específico com suas palavras e com mais ou menos o mesmo nível de detalhe, por isso costuma ter quase o tamanho do original. Uma <b>citação</b> reproduz as palavras exatas entre aspas.</p>
<h2>Comparação lado a lado</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Resumo</th><th>Paráfrase</th><th>Citação</th></tr>
<tr><td>Abrange</td><td>Ideias principais de um texto ou seção</td><td>Um trecho ou uma ideia</td><td>Palavras exatas</td></tr>
<tr><td>Tamanho</td><td>Bem menor que o original</td><td>Mais ou menos o mesmo</td><td>Idêntico</td></tr>
<tr><td>Redação</td><td>Sua</td><td>Sua</td><td>Do autor, entre aspas</td></tr>
<tr><td>Detalhe</td><td>Só os pontos principais</td><td>Todas as ideias do trecho</td><td>Tudo</td></tr>
<tr><td>Precisa de referência?</td><td>Sim</td><td>Sim</td><td>Sim, muitas vezes com número da página</td></tr>
</table></div>
<h2>O mesmo trecho de três jeitos</h2>
<div class="example"><b>Exemplo</b><p><i>Original (inventado):</i> "O trabalho remoto deu a muitos funcionários mais controle sobre seus horários, mas também apagou a fronteira entre trabalho e casa. Sem o trajeto que marca o fim do expediente, algumas pessoas acabam checando mensagens até tarde da noite, o que pode dificultar o descanso."</p><p><i>Resumo:</i> O trabalho remoto traz flexibilidade, mas pode dificultar o desligamento do trabalho.</p></div>
<p><b>Paráfrase:</b> Trabalhar de casa permite que muita gente decida quando vai trabalhar, mas também pode misturar a vida profissional e a pessoal. Sem a volta para casa para encerrar o dia de trabalho, alguns funcionários continuam lendo mensagens à noite e têm dificuldade para se recuperar.</p>
<p><b>Citação:</b> O autor observa que o trabalho remoto "também apagou a fronteira entre trabalho e casa".</p>
<h2>Quando usar cada um</h2>
<ul>
<li><b>Resuma</b> quando precisar da essência de uma fonte - para contextualizar, numa revisão de literatura ou para comparar autores.</li>
<li><b>Parafraseie</b> quando uma ideia ou explicação específica importa e você quer explicá-la em detalhe com a sua voz.</li>
<li><b>Cite</b> quando as palavras exatas importam: uma definição, uma expressão marcante ou uma linguagem que você está analisando.</li>
</ul>
<p>A maior parte dos textos acadêmicos se apoia em resumo e paráfrase, com citações usadas com moderação.</p>
<h2>Patchwriting: a armadilha comum</h2>
<p>Trocar algumas palavras por sinônimos mantendo a estrutura da frase original não é paráfrase. Isso às vezes é chamado de <b>patchwriting</b> (uma espécie de "colcha de retalhos"), e muitas instituições tratam como plágio mesmo com referência. Uma paráfrase de verdade muda as palavras e a estrutura. O jeito mais seguro de evitar isso é fechar a fonte, escrever a partir do que você entendeu e depois comparar sua versão com o original. Veja mais em <a href="/pt/guias/resumir-sem-plagio/">como resumir sem plágio</a>.</p>
<h2>Os dois precisam de referência?</h2>
<p>Sim. Resumir ou parafrasear muda as palavras, não a autoria das ideias. Cite o autor original no padrão exigido pelo seu curso ou publicação, como ABNT ou APA. Alguns padrões, como a APA, recomendam o número da página em paráfrases quando ajuda, e o exigem em citações diretas.</p>
<h2>Onde entram as ferramentas</h2>
<p>O Text Summary para iPhone e iPad é um resumidor, não uma ferramenta de paráfrase: ele condensa seu texto num Summary curto, num Highlight e em Keywords. Se usar qualquer resultado de IA no seu trabalho, confira com a fonte, cite o original e siga as regras da sua instituição sobre IA.</p>""",
     faq=[
        ("A paráfrase é mais curta que o original?", "Não necessariamente. A paráfrase mantém todas as ideias do trecho, então costuma ter quase o mesmo tamanho. Quem é mais curto é o resumo."),
        ("Preciso citar a fonte de um resumo?", "Sim. Sempre que usar ideias de outra pessoa, resumidas, parafraseadas ou citadas, você precisa indicar a fonte."),
        ("Trocar algumas palavras já é parafrasear?", "Não. Trocar sinônimos mantendo a estrutura é patchwriting e pode contar como plágio."),
     ],
     related=["summarize-without-plagiarism", "how-to-write-a-summary", "essay"]),

dict(key="how-long-should-a-summary-be", kind="k3", lang="pt", path="/pt/guias/tamanho-do-resumo/", emoji="\U0001F4CF",
     title="Qual o tamanho ideal de um resumo? Palavras e regras",
     desc="Qual deve ser o tamanho de um resumo? Regras práticas por tipo de texto, do resumo de uma frase ao sumário executivo e ao abstract, e como cortar ou ampliar.",
     h1="Qual deve ser o tamanho de um resumo?",
     intro="Não existe um tamanho único correto, mas existem regras práticas confiáveis. O tamanho certo depende do texto original, do seu objetivo e, acima de tudo, de qualquer limite que tenham dado a você.",
     body="""<h2>Regra número um: o limite pedido sempre vale</h2>
<p>Se o professor, editor, revista ou plataforma define um tamanho, siga esse tamanho. Tudo o que vem abaixo serve de orientação quando não há limite.</p>
<h2>A regra prática geral</h2>
<p>Uma orientação comum é que o resumo tenha mais ou menos <b>10-25% do original</b>. Textos curtos tendem a ficar no topo dessa faixa - não dá para resumir um parágrafo de 200 palavras em 20 sem perder sentido -, enquanto textos longos, como livros ou relatórios, podem ser resumidos numa proporção bem menor.</p>
<h2>Tamanhos típicos por tipo</h2>
<div class="table-scroll"><table>
<tr><th>Tipo de resumo</th><th>Tamanho típico</th></tr>
<tr><td>Resumo de uma frase ou TL;DR</td><td>15-40 palavras</td></tr>
<tr><td>Resumo de notícia</td><td>1-3 frases</td></tr>
<tr><td>Resumo de artigo ou redação</td><td>Um parágrafo, cerca de 100-250 palavras</td></tr>
<tr><td>Anotação de artigo científico</td><td>100-200 palavras</td></tr>
<tr><td>Resumo acadêmico (abstract)</td><td>Muitas vezes 150-250 palavras; siga a revista ou a instituição</td></tr>
<tr><td>Resumo de capítulo de livro</td><td>150-300 palavras</td></tr>
<tr><td>Sumário executivo</td><td>Em geral uma página ou menos, muitas vezes cerca de 5-10% do relatório</td></tr>
<tr><td>Resumo de reunião</td><td>Meia página em tópicos</td></tr>
</table></div>
<p>Use nosso <a href="/pt/contador-de-palavras/">contador de palavras</a> para comparar seu resumo com o original.</p>
<h2>O objetivo muda o tamanho</h2>
<ul>
<li><b>Decidir se vale a pena ler algo:</b> uma ou duas frases.</li>
<li><b>Resumo para estudar:</b> detalhe suficiente para responder às perguntas da prova sem o original.</li>
<li><b>Passar informações a alguém:</b> o mais curto possível, desde que a pessoa consiga agir.</li>
<li><b>Revisão de literatura:</b> varia; estudos centrais ganham mais espaço que os periféricos.</li>
</ul>
<h2>Se o resumo ficou longo demais</h2>
<ol class="checks">
<li>Apague exemplos e anedotas.</li>
<li>Junte pontos que dizem coisas parecidas.</li>
<li>Corte o contexto que o leitor já conhece.</li>
<li>Troque expressões por uma palavra só ("devido ao fato de que" vira "porque").</li>
<li>Elimine rodeios e enchimento ("é interessante observar que").</li>
</ol>
<h2>Se ficou curto demais</h2>
<p>Verifique se incluiu cada ponto de apoio importante, a conclusão do autor e qualquer ressalva relevante. Um resumo que só diz o tema ("Este artigo é sobre política climática") é uma descrição, não um resumo.</p>
<div class="example"><b>Exemplo</b><p><i>Original (inventado, cerca de 70 palavras):</i> "As reuniões caminhando estão ficando populares em algumas empresas. Em vez de ficar numa sala de reunião, dois ou três colegas discutem um assunto enquanto caminham ao ar livre. Os defensores dizem que as pessoas ficam mais relaxadas e falam com mais franqueza, e que o movimento ajuda a pensar. O formato funciona menos para grupos grandes, para reuniões que exigem telas ou documentos ou para colegas com mobilidade reduzida."</p><p><i>Resumo (cerca de 30 palavras):</i> Reuniões caminhando podem deixar conversas pequenas mais leves e francas, mas não combinam bem com grupos grandes, assuntos cheios de documentos ou colegas com mobilidade reduzida.</p></div>
<h2>Tamanho em frases</h2>
<p>Se você pensa em frases e não em palavras, um padrão útil é uma frase para a ideia principal, uma para cada ponto de apoio e uma para a conclusão. Num artigo típico com três pontos-chave, isso dá um resumo de cinco frases - em geral o tamanho certo para anotações, e-mails e trabalhos curtos. Se um ponto precisar de duas frases para fazer sentido, tudo bem; só evite encher com exemplos.</p>
<h2>Usando um app</h2>
<p>O Text Summary para iPhone e iPad escreve um parágrafo curto de Summary e um Highlight de uma linha, o que dá dois tamanhos de uma vez: o Highlight funciona como versão de uma frase e o Summary como parágrafo. Se você precisa de um número exato de palavras, edite o resultado, confira com um contador e verifique o conteúdo com o original.</p>""",
     faq=[
        ("Quantas palavras deve ter o resumo de um artigo de 1.000 palavras?", "Normalmente entre 100 e 250 palavras, a menos que tenham dado um limite a você."),
        ("Um resumo pode ter uma frase só?", "Sim. Um resumo de uma frase com a ideia principal e o motivo central é útil para anotações, e-mails e TL;DRs."),
        ("Um resumo pode passar de 25% do original?", "Às vezes, em textos muito curtos ou muito densos. Se chegar perto da metade, você provavelmente está parafraseando, e não resumindo."),
     ],
     related=["how-to-write-a-summary", "tldr-meaning", "how-to-write-an-abstract"]),

dict(key="extractive-vs-abstractive", kind="k3", lang="pt", path="/pt/guias/resumo-extrativo-e-abstrativo/", emoji="\U0001F916",
     title="Resumo extrativo x abstrativo: as diferenças explicadas",
     desc="Resumo extrativo vs abstrativo de forma simples: como cada método de IA funciona, exemplos, pontos fortes e fracos e qual tipo de resumidor usar em cada caso.",
     h1="Resumo extrativo vs abstrativo",
     intro="Os resumidores automáticos funcionam de duas formas gerais: ou escolhem frases que já existem no texto, ou escrevem frases novas. Entender a diferença ajuda a escolher a ferramenta certa e a perceber seus erros típicos.",
     body="""<h2>Resumo extrativo</h2>
<p>Um resumidor <b>extrativo</b> seleciona as frases mais importantes do original e as junta, normalmente na ordem em que aparecem. Ele não escreve nada novo. Os métodos clássicos dão uma pontuação às frases com base em características como a frequência das palavras delas no texto, a posição ou a semelhança com outras frases, e ficam com as mais bem colocadas.</p>
<p>Nosso <a href="/pt/resumir-texto/">resumidor on-line gratuito</a> é extrativo: ele classifica as frases pelas palavras importantes que contêm e roda inteiramente no seu navegador.</p>
<h2>Resumo abstrativo</h2>
<p>Um resumidor <b>abstrativo</b> gera um texto novo que expressa as ideias principais, mais ou menos como uma pessoa faria. Os resumidores abstrativos modernos se baseiam em grandes modelos de linguagem treinados com enormes quantidades de texto. Eles conseguem juntar ideias de partes diferentes de um documento, reformular e simplificar.</p>
<p>O app Text Summary para iPhone e iPad é abstrativo: a IA escreve um Summary novo, com outras palavras, e acrescenta um Highlight e Keywords.</p>
<h2>Comparação</h2>
<div class="table-scroll"><table>
<tr><th></th><th>Extrativo</th><th>Abstrativo</th></tr>
<tr><td>Resultado</td><td>Frases originais, selecionadas</td><td>Frases novas, geradas</td></tr>
<tr><td>Redação</td><td>Exatamente como na fonte</td><td>Reformulada</td></tr>
<tr><td>Leitura</td><td>Pode ficar truncada ou sem contexto</td><td>Normalmente fluida e conectada</td></tr>
<tr><td>Erro típico</td><td>Perde ideias espalhadas por várias frases; referências soltas como "isso"</td><td>Pode afirmar coisas que a fonte não diz ou apagar nuances</td></tr>
<tr><td>Rastreabilidade</td><td>Fácil: cada frase está na fonte</td><td>Mais difícil: precisa ser conferido com a fonte</td></tr>
<tr><td>Processamento</td><td>Leve; pode rodar no navegador</td><td>Mais pesado; geralmente usa grandes modelos de IA</td></tr>
</table></div>
<div class="example"><b>Exemplo</b><p><i>Original (inventado):</i> "O museu vai fechar para reforma em janeiro. A obra inclui um telhado novo e uma climatização melhor para as galerias. Durante o fechamento, parte do acervo vai circular por museus parceiros. O museu prevê reabrir na primavera seguinte."</p><p><i>Extrativo:</i> "O museu vai fechar para reforma em janeiro. O museu prevê reabrir na primavera seguinte."<br><i>Abstrativo:</i> O museu fecha de janeiro até a primavera seguinte para trocar o telhado e melhorar a climatização, emprestando parte do acervo a museus parceiros nesse período.</p></div>
<h2>Qual usar?</h2>
<ul>
<li><b>Use o extrativo</b> quando precisar das palavras exatas para citar e localizar, quando o texto for bem estruturado ou quando a privacidade importar e você quiser o processamento no próprio aparelho.</li>
<li><b>Use o abstrativo</b> quando quiser um parágrafo fácil de ler, uma única mensagem central ou o resumo de um material pouco estruturado, como anotações ou transcrições.</li>
</ul>
<h2>O problema das alucinações</h2>
<p>Sistemas abstrativos podem produzir afirmações fluentes, mas sem respaldo na fonte - as chamadas <b>alucinações</b>. Elas podem ser pequenas (um número errado, dois nomes misturados) ou maiores (uma conclusão que o autor nunca tirou). Resumos extrativos não inventam conteúdo, mas ainda podem enganar ao deixar o contexto de fora. Em qualquer caso, confira os detalhes importantes com o original. Veja <a href="/pt/guias/verificar-resumos-de-ia/">como verificar um resumo feito por IA</a>.</p>
<h2>Abordagens híbridas</h2>
<p>Muitos sistemas práticos combinam os dois: primeiro encontram os trechos mais relevantes e depois geram um resumo a partir deles. Como leitor, você pode fazer o mesmo à mão - usar as frases-chave para achar o núcleo do texto e então escrever ou gerar um resumo com base nele.</p><p>Seja qual for o método, o texto original continua sendo a referência: resumos ajudam a decidir o que ler com atenção, não substituem a leitura.</p>
""",
     faq=[
        ("Resumos no estilo do ChatGPT são extrativos ou abstrativos?", "Resumos feitos por grandes modelos de linguagem são abstrativos: eles geram texto novo em vez de copiar frases."),
        ("Qual tipo é mais preciso?", "Resumos extrativos nunca inventam palavras, mas podem omitir contexto; os abstrativos são mais fáceis de ler, mas podem introduzir erros. Os dois precisam ser conferidos em usos importantes."),
        ("Um resumo extrativo pode ser plágio?", "As frases dele são copiadas literalmente; se você usá-las no seu trabalho, precisam ir entre aspas e com a referência."),
     ],
     related=["check-ai-summaries", "tldr-meaning", "how-to-write-a-summary"]),

dict(key="how-to-find-keywords", kind="k3", lang="pt", path="/pt/guias/como-encontrar-palavras-chave/", emoji="\U0001F511",
     title="Como encontrar palavras-chave em um texto: 6 métodos",
     desc="Como encontrar as palavras-chave de um texto: seis métodos práticos para achar os termos centrais de artigos e anotações para resumir, revisar e pesquisar.",
     h1="Como encontrar as palavras-chave de um texto",
     intro="Palavras-chave são os poucos termos que carregam os conceitos centrais de um texto. Encontrá-las ajuda a resumir, revisar, organizar documentos e buscar fontes relacionadas.",
     body="""<h2>O que conta como palavra-chave?</h2>
<p>Uma palavra-chave é uma palavra ou expressão curta que nomeia um conceito, entidade ou tema central do texto - "fotossíntese", "meta de inflação", "trabalho remoto". Boas palavras-chave são específicas: "aprendizagem" é amplo demais, enquanto "repetição espaçada" diz do que o texto realmente trata. Em geral são substantivos ou locuções substantivas.</p>
<h2>Seis métodos</h2>
<ol class="checks">
<li><b>Olhe os lugares óbvios.</b> Títulos, subtítulos, o primeiro e o último parágrafo, termos em negrito ou itálico, legendas de figuras. Os autores sinalizam o que importa pela estrutura.</li>
<li><b>Procure repetições.</b> Termos aos quais o autor volta várias vezes costumam ser centrais. Ignore palavras comuns como "o", "pessoas" ou "importante".</li>
<li><b>Encontre os termos definidos.</b> Expressões como "é definido como", "refere-se a" ou "conhecido como" marcam conceitos que o autor considera essenciais.</li>
<li><b>Faça o teste do resumo.</b> Escreva um resumo de uma frase; os substantivos que você não consegue tirar sem perder o sentido são suas palavras-chave.</li>
<li><b>Procure entidades nomeadas.</b> Pessoas, organizações, lugares, teorias, métodos e produtos em torno dos quais o texto gira.</li>
<li><b>Aproveite as palavras-chave existentes.</b> Artigos científicos costumam listar as palavras-chave dos autores logo abaixo do resumo. Use-as como ponto de partida, mas confira se servem para o que você precisa.</li>
</ol>
<h2>Quantas palavras-chave?</h2>
<p>Para a maioria dos textos, <b>de três a oito</b> bastam. Revistas acadêmicas costumam pedir aos autores algo entre quatro e seis. Com mais de dez, você provavelmente está listando assuntos citados de passagem.</p>
<div class="example"><b>Exemplo</b><p><i>Original (inventado):</i> "As ilhas de calor urbanas se formam quando as cidades trocam a vegetação por asfalto e concreto, que absorvem calor durante o dia e o liberam à noite. Com isso, os centros urbanos podem ficar bem mais quentes que as áreas rurais ao redor. Plantar árvores nas ruas, criar telhados verdes e usar pavimentos mais claros estão entre as formas mais comuns de reduzir o efeito."</p><p><i>Resumo:</i> As cidades ficam mais quentes que as áreas rurais porque superfícies duras acumulam calor, mas árvores, telhados verdes e pavimentos mais claros podem reduzir isso.<br><i>Palavras-chave:</i> ilha de calor urbana, asfalto e concreto, arborização urbana, telhados verdes, pavimento claro.</p></div>
<h2>Para que servem as palavras-chave</h2>
<div class="table-scroll"><table>
<tr><th>Objetivo</th><th>Como as palavras-chave ajudam</th></tr>
<tr><td>Resumir</td><td>Um resumo sem um termo-chave provavelmente perdeu uma ideia</td></tr>
<tr><td>Revisar para provas</td><td>Cada palavra-chave vira um flashcard ou uma pergunta de autoteste</td></tr>
<tr><td>Pesquisar</td><td>Combine palavras-chave e sinônimos para buscar em bases de dados</td></tr>
<tr><td>Organizar</td><td>Marque anotações, documentos e referências para achá-los depois</td></tr>
<tr><td>Escrever para a web</td><td>Mostra quais termos os leitores podem buscar</td></tr>
</table></div>
<h2>Palavras-chave para pesquisar</h2>
<p>Ao usar palavras-chave para encontrar fontes, liste sinônimos e termos relacionados para cada conceito ("trabalho remoto", "teletrabalho", "home office") e combine conceitos com AND e alternativas com OR. Muitas bases de dados de bibliotecas também permitem buscar expressões exatas entre aspas.</p>
<h2>Erros comuns</h2>
<ul>
<li>Escolher palavras frequentes, mas genéricas.</li>
<li>Pegar só palavras soltas quando o conceito é uma expressão.</li>
<li>Copiar as palavras-chave dos autores sem conferir o corpo do texto.</li>
</ul>
<h2>Ferramentas que ajudam</h2>
<p>Nosso <a href="/pt/resumir-texto/">resumidor on-line gratuito</a> mostra as palavras significativas mais frequentes junto com as frases-chave. O app Text Summary para iPhone e iPad devolve uma lista curta de Keywords com cada Summary e Highlight, útil para flashcards e marcações. Nos dois casos, revise a lista: ferramentas favorecem termos frequentes, e o conceito mais importante nem sempre é o mais repetido.</p>""",
     faq=[
        ("Qual a diferença entre palavra-chave e tema?", "O tema é o assunto geral; as palavras-chave são os termos e conceitos específicos que o texto usa para tratar dele."),
        ("Quantas palavras-chave um artigo acadêmico deve ter?", "As revistas costumam pedir entre quatro e seis. Confira as normas para autores para saber o número exato."),
        ("Palavras-chave podem ser expressões?", "Sim. Expressões curtas como “adaptação climática” muitas vezes são mais precisas que palavras soltas."),
     ],
     related=["how-to-write-an-abstract", "lecture-notes", "note-taking-methods"]),
dict(key="how-to-write-an-abstract", kind="k3", lang="pt", path="/pt/guias/como-escrever-um-abstract/", emoji="\U0001F9FE",
     title="Como escrever um abstract: estrutura, tamanho e exemplo",
     desc="Como escrever um abstract ou resumo acadêmico para artigo, TCC ou congresso: estrutura, 150 a 250 palavras, tipos informativo e descritivo, exemplo e erros.",
     h1="Como escrever um abstract",
     intro="O abstract (ou resumo acadêmico) é uma síntese curta e independente da sua própria pesquisa ou artigo. Muitas vezes é a única parte que as pessoas leem, por isso precisa dizer com clareza o que você fez, o que encontrou e por que isso importa.",
     body="""<h2>O que é um abstract (e o que não é)</h2>
<p>O abstract resume o trabalho inteiro: objetivo, método, resultados e conclusão. Ele não é uma introdução, uma chamada nem uma lista de tópicos. Leitores, avaliadores e bases de dados usam o abstract para decidir se o seu trabalho é relevante, então ele precisa se sustentar sozinho, sem depender do texto completo. No Brasil, trabalhos acadêmicos costumam trazer um resumo em português e um abstract em inglês, e muitas instituições seguem as normas da ABNT para formatá-los; confira sempre as regras da sua revista, programa ou universidade.</p>
<h2>Os dois tipos principais</h2>
<div class="table-scroll"><table>
<tr><th>Tipo</th><th>O que faz</th><th>Comum em</th></tr>
<tr><td>Informativo</td><td>Apresenta objetivo, métodos, principais resultados e conclusões</td><td>Ciências exatas e biológicas, ciências sociais, a maioria dos artigos de pesquisa</td></tr>
<tr><td>Descritivo</td><td>Descreve o que o trabalho aborda, sem apresentar resultados</td><td>Alguns trabalhos de humanidades, relatórios curtos</td></tr>
</table></div>
<p>Muitas revistas também usam <b>abstracts estruturados</b>, com subtítulos fixos como Contexto, Métodos, Resultados e Conclusões.</p>
<h2>Uma estrutura em quatro partes</h2>
<ol class="checks">
<li><b>Objetivo (1 a 2 frases):</b> o problema e a sua pergunta ou objetivo de pesquisa.</li>
<li><b>Método (1 a 2 frases):</b> o que você fez - desenho do estudo, dados, participantes, materiais.</li>
<li><b>Resultados (2 a 3 frases):</b> os principais achados, com os números-chave quando fizer sentido.</li>
<li><b>Conclusão (1 a 2 frases):</b> o que os resultados significam e por que importam, incluindo uma limitação importante, se houver.</li>
</ol>
<h2>Tamanho</h2>
<p>Abstracts costumam ter <b>entre 150 e 250 palavras</b>, mas os limites variam muito entre revistas, congressos e universidades, e algumas teses e dissertações permitem mais. Verifique sempre a exigência exata e use um <a href="/pt/contador-de-palavras/">contador de palavras</a> antes de enviar.</p>
<div class="example"><b>Exemplo</b><p><i>Abstract (estudo fictício):</i> “Pausas curtas costumam ser recomendadas durante as sessões de estudo, mas há poucas evidências sobre o melhor momento para fazê-las. Pedimos a 120 estudantes universitários que realizassem duas tarefas de leitura de 60 minutos, uma com pausa de 5 minutos no meio e outra sem pausa, em ordem aleatória. A compreensão foi medida com um teste de 20 questões após cada sessão. As notas foram maiores após a sessão com pausa (média de 15,2 contra 13,9 acertos). Como o estudo usou um único tipo de tarefa em um só ambiente, pesquisas futuras devem verificar se o efeito se mantém em outras disciplinas e com pausas de outras durações. Uma breve pausa no meio da sessão pode ser uma forma simples de favorecer a compreensão em leituras longas.”</p></div>
<h2>Dicas para escrever bem</h2>
<ul>
<li><b>Escreva por último,</b> depois que o trabalho estiver pronto, para que o abstract corresponda aos resultados reais.</li>
<li><b>Comece pelo problema,</b> e não por um contexto genérico.</li>
<li><b>Seja específico:</b> “as notas subiram 9%” é melhor do que “as notas melhoraram bastante”.</li>
<li><b>Use palavras-chave</b> que os leitores vão pesquisar, principalmente nas primeiras frases. Veja <a href="/pt/guias/como-encontrar-palavras-chave/">como encontrar palavras-chave</a>.</li>
<li><b>Evite</b> citações, siglas não explicadas, figuras e informações que não estão no trabalho.</li>
<li>Confira as convenções de tempo verbal da sua área; muitas usam o passado para métodos e resultados e o presente para as conclusões.</li>
</ul>
<h2>Erros comuns</h2>
<ul>
<li>Gastar metade do abstract com contexto.</li>
<li>Prometer resultados (“mostraremos que...”) em vez de apresentá-los.</li>
<li>Fazer afirmações mais fortes do que as evidências permitem.</li>
<li>Ultrapassar o limite de palavras.</li>
</ul>
<h2>A IA pode ajudar?</h2>
<p>Você pode colar uma versão quase final do seu próprio trabalho em um resumidor como o Text Summary para ver o que um leitor provavelmente vai entender - se o Highlight não for o seu achado principal, talvez o texto não o destaque com clareza suficiente. Mas escreva o abstract você mesmo: ele precisa ser preciso, e muitas revistas e universidades têm regras sobre textos gerados por IA que exigem declaração ou proíbem o uso. Nunca cole dados confidenciais ou inéditos em uma ferramenta que a sua instituição não aprovou.</p>""",
     faq=[
        ("Quantas palavras tem um abstract?", "Geralmente entre 150 e 250 palavras, mas siga sempre o limite definido pela revista, pelo congresso ou pela universidade."),
        ("Abstract é a mesma coisa que resumo?", "É um tipo específico de resumo: escrito pelo próprio autor, sobre o próprio trabalho, seguindo as convenções da área e da publicação."),
        ("O abstract deve ter citações?", "Normalmente não. O abstract deve se sustentar sozinho, sem referências."),
        ("Quando devo escrever o abstract?", "Por último, quando o trabalho e os resultados estiverem finalizados."),
     ],
     related=["research-paper", "how-long-should-a-summary-be", "researchers"]),

dict(key="tldr-meaning", kind="k3", lang="pt", path="/pt/guias/tldr-significado/", emoji="\U0001F4AC",
     title="TL;DR: significado, origem e como usar",
     desc="O que significa TL;DR: de onde vem a sigla, como usá-la com educação em e-mails e posts e como escrever um TL;DR que realmente ajude quem está lendo.",
     h1="O que significa TL;DR?",
     intro="TL;DR é a sigla em inglês de “too long; didn't read”, algo como “longo demais; não li”. Surgiu como gíria da internet e hoje é muito usada para identificar um resumo curto de um texto mais longo, em posts, e-mails e documentos.",
     body="""<h2>Os dois usos</h2>
<p><b>Como reação:</b> alguém responde “tl;dr” a um post longo, querendo dizer que não leu porque era comprido demais. Isso pode soar desdenhoso.</p>
<p><b>Como rótulo:</b> quem escreve coloca “TL;DR:” antes de um resumo de uma ou duas frases do próprio texto, para que os leitores captem a ideia rapidamente. Esse é o uso mais comum e mais útil hoje, e é assim que você vai encontrá-lo em e-mails, fóruns, documentação e atualizações de projetos.</p>
<h2>Grafia e variações</h2>
<ul>
<li>TL;DR, TLDR, tl;dr e TL:DR são todas usadas. TL;DR com ponto e vírgula é a forma mais comum por escrito.</li>
<li>Algumas pessoas escrevem “versão TL;DR” ou usam alternativas como “Resumo”, “Em resumo” ou “Principal conclusão”.</li>
<li>Em textos formais ou profissionais, “Resumo” ou “Em suma” costuma ser mais seguro do que TL;DR.</li>
</ul>
<h2>Onde colocar</h2>
<p>No <b>início</b> (o mais útil: o leitor pode parar ali se for tudo de que precisa) ou no <b>final</b> (comum em posts longos, como fechamento). Em e-mails de trabalho, um resumo no início geralmente é a melhor escolha.</p>
<h2>Como escrever um bom TL;DR</h2>
<ol class="checks">
<li>Diga a ideia principal ou a conclusão, não o assunto. “TL;DR: vamos adiar o lançamento para maio” é melhor do que “TL;DR: uma atualização sobre o lançamento”.</li>
<li>Inclua a ação necessária, se houver: “Por favor, aprove o orçamento até sexta-feira.”</li>
<li>Limite-se a uma ou duas frases, de preferência com menos de cerca de 40 palavras.</li>
<li>Seja fiel - o TL;DR não deve exagerar nem mudar o sentido do texto completo.</li>
<li>Escreva depois do texto principal, para que reflita o que você realmente escreveu.</li>
</ol>
<div class="example"><b>Exemplo</b><p><i>Original (post fictício, resumido):</i> “Neste verão testei três formas de regar os tomates da minha varanda: à mão todo dia, um kit de gotejamento e vasos autoirrigáveis. O gotejamento gastou menos água, mas entupiu duas vezes. Regar à mão funcionou, mas virou um peso nas ondas de calor. Os vasos autoirrigáveis deram o crescimento mais uniforme e só precisavam ser reabastecidos a cada poucos dias.”</p><p><i>TL;DR:</i> Os vasos autoirrigáveis foram a melhor opção para os tomates da varanda - crescimento uniforme com pouco esforço -, enquanto o gotejamento economizou água, mas entupiu.</p></div>
<h2>TL;DR e outros formatos de resumo</h2>
<div class="table-scroll"><table>
<tr><th>Formato</th><th>Contexto típico</th><th>Tamanho</th></tr>
<tr><td>TL;DR</td><td>Posts, chats, e-mails informais</td><td>1 a 2 frases</td></tr>
<tr><td>Sumário executivo</td><td>Relatórios empresariais</td><td>Até uma página</td></tr>
<tr><td>Abstract</td><td>Artigos acadêmicos</td><td>Muitas vezes 150 a 250 palavras</td></tr>
<tr><td>Pontos principais</td><td>Artigos, apresentações</td><td>3 a 5 tópicos</td></tr>
</table></div>
<h2>Etiqueta</h2>
<p>Incluir um TL;DR na sua própria mensagem longa é uma gentileza. Responder “tl;dr” à mensagem de outra pessoa pode parecer grosseiro; se você precisa de um resumo, peça com educação, ou ofereça você mesmo um resumo e confirme se entendeu corretamente.</p>
<h2>Onde você vai ver TL;DR</h2>
<p>Além de fóruns e chats, o rótulo TL;DR aparece em documentação de projetos, pull requests, atualizações de produto e newsletters. Alguns autores também o usam em posts longos nas redes sociais ou em artigos de blog, seja como um quadro curto no topo, seja como uma linha no final. Onde quer que apareça, a regra é a mesma: o TL;DR deve permitir que um leitor ocupado entenda a ideia e qualquer ação necessária sem ler o resto.</p>
<h2>Como conseguir um TL;DR rapidamente</h2>
<p>Quando você tem um artigo longo e quer só a essência, o Highlight do app Text Summary no iPhone e no iPad funciona como um TL;DR: uma linha com o ponto mais importante, ao lado de um Summary mais longo e das Keywords. Confira com o texto original antes de repassar.</p>""",
     faq=[
        ("O que significa a sigla TL;DR?", "Too long; didn't read, ou “longo demais; não li”. É usada como reação a um texto longo ou, de forma mais útil, como rótulo de um resumo curto."),
        ("TL;DR é falta de educação?", "Responder “tl;dr” a alguém pode ser. Já incluir um TL;DR na sua própria mensagem longa costuma ser visto como algo útil."),
        ("Posso usar TL;DR em um e-mail de trabalho?", "Em ambientes informais, sim. Em contextos formais, “Resumo” ou “Em suma” geralmente é uma escolha melhor."),
     ],
     related=["email", "how-long-should-a-summary-be", "extractive-vs-abstractive"]),

dict(key="note-taking-methods", kind="k3", lang="pt", path="/pt/guias/metodos-de-anotacao/", emoji="\U0001F4DD",
     title="5 métodos de anotação: Cornell, tópicos, mapa mental e mais",
     desc="Compare cinco métodos de anotação - Cornell, tópicos, mapa mental, tabelas e frases - e veja como transformar suas anotações em resumos que ajudam a aprender.",
     h1="Métodos de anotação comparados",
     intro="O jeito como você faz anotações define o quanto será fácil resumi-las e revisá-las depois. Veja cinco métodos conhecidos, para que cada um serve e como transformar anotações em resumos úteis.",
     body="""<h2>1. O método Cornell</h2>
<p>Criado na Universidade Cornell, este método divide a página em três áreas: uma coluna larga de <b>anotações</b> à direita, uma coluna estreita de <b>pistas</b> à esquerda e uma seção de <b>resumo</b> na parte de baixo. Durante a aula ou a leitura, você anota na coluna da direita. Depois, acrescenta perguntas ou palavras-chave na coluna de pistas e escreve um resumo curto no rodapé. Para revisar, cubra as anotações e responda às pistas de memória.</p>
<p><b>Ideal para:</b> a maioria das matérias, principalmente quando você quer autoteste e resumo já embutidos.</p>
<h2>2. O método de tópicos</h2>
<p>Os temas principais ficam à esquerda, com subtemas e detalhes recuados abaixo deles. É rápido de ler e gera uma hierarquia clara.</p>
<p><b>Ideal para:</b> aulas e livros didáticos bem organizados. <b>Menos indicado para:</b> discussões rápidas que pulam de um assunto para outro.</p>
<h2>3. Mapas (mapas mentais, mapas conceituais)</h2>
<p>Comece com o tema central no meio da página e crie ramificações para as ideias relacionadas, ligando-as entre si. Nos mapas conceituais, as ligações recebem rótulos (“causa”, “faz parte de”).</p>
<p><b>Ideal para:</b> temas em que as relações importam, brainstorming e quem aprende melhor visualmente.</p>
<h2>4. O método de tabelas</h2>
<p>Uma tabela com colunas para categorias que você já conhece de antemão - por exemplo, teorias, principais autores, pontos fortes e pontos fracos.</p>
<p><b>Ideal para:</b> comparar vários itens segundo as mesmas características.</p>
<h2>5. O método de frases</h2>
<p>Cada ideia nova ganha sua própria linha numerada ou uma frase curta. É simples e registra bastante coisa, mas precisa ser organizado depois.</p>
<p><b>Ideal para:</b> conteúdos acelerados em que não dá para prever a estrutura.</p>
<h2>Comparação rápida</h2>
<div class="table-scroll"><table>
<tr><th>Método</th><th>Velocidade durante a aula</th><th>Facilidade de revisão</th><th>Resumo embutido</th></tr>
<tr><td>Cornell</td><td>Média</td><td>Alta</td><td>Sim</td></tr>
<tr><td>Tópicos</td><td>Média</td><td>Alta</td><td>Não</td></tr>
<tr><td>Mapas</td><td>Média</td><td>Média</td><td>Em parte (o centro)</td></tr>
<tr><td>Tabelas</td><td>Rápida, se preparada antes</td><td>Alta para comparações</td><td>Não</td></tr>
<tr><td>Frases</td><td>Rápida</td><td>Baixa até ser organizado</td><td>Não</td></tr>
</table></div>
<h2>À mão ou no computador?</h2>
<p>Os dois funcionam. Digitar é mais rápido, mas dá a tentação de transcrever tudo palavra por palavra; alguns estudos sugerem que quem anota à mão processa mais o conteúdo, porque precisa condensar enquanto escreve. Seja qual for a sua escolha, o importante é colocar as ideias com as suas próprias palavras em vez de copiar tudo.</p>
<h2>Das anotações ao resumo</h2>
<ol class="checks">
<li>Revise suas anotações em até um dia.</li>
<li>Preencha lacunas e esclareça abreviações confusas.</li>
<li>Escreva a pergunta ou o tema principal no topo.</li>
<li>Resuma em poucas frases no final, como no método Cornell.</li>
<li>Acrescente perguntas e palavras-chave para se autotestar.</li>
</ol>
<div class="example"><b>Exemplo</b><p><i>Anotações originais (fictícias, método de frases):</i> “1. Ciclo da água = movimento contínuo da água. 2. Evaporação de oceanos, lagos. 3. Condensação forma nuvens. 4. Precipitação - chuva, neve. 5. Acúmulo em rios, lençóis freáticos, volta ao mar.”</p><p><i>Resumo:</i> O ciclo da água movimenta a água continuamente por meio da evaporação, da condensação em nuvens, da precipitação e do acúmulo, até ela voltar ao mar.</p></div>
<h2>Onde um app ajuda</h2>
<p>Se você digita suas anotações, pode colá-las no Text Summary no iPhone ou no iPad para receber um Summary, um Highlight e Keywords, e depois usar as Keywords como pistas para se autotestar. O resultado fica salvo em Summary Records com a data. O seu próprio resumo continua sendo a melhor ferramenta de aprendizado; use a versão do app para comparar e preencher lacunas. Veja mais em <a href="/pt/resumir/anotacoes-de-aula/">como resumir anotações de aula</a>.</p>""",
     faq=[
        ("Qual é o melhor método de anotação?", "Não existe um único melhor. O Cornell é um ótimo coringa; tópicos combinam com conteúdo estruturado, mapas com ideias conectadas e tabelas com comparações."),
        ("É melhor anotar à mão ou no notebook?", "Os dois funcionam se você condensar as ideias com as suas próprias palavras. Evite digitar tudo literalmente."),
        ("Com que frequência devo revisar minhas anotações?", "Logo depois da aula e, em seguida, em intervalos cada vez maiores, por exemplo alguns dias e uma semana depois."),
     ],
     related=["lecture-notes", "students", "how-to-find-keywords"]),

dict(key="check-ai-summaries", kind="k3", lang="pt", path="/pt/guias/verificar-resumos-de-ia/", emoji="✅",
     title="Como verificar se um resumo de IA está correto: checklist",
     desc="Resumos de IA podem perder nuances ou inventar detalhes. Use este checklist prático para conferir fatos, números, citações, autoria e tom com o texto original.",
     h1="Como verificar um resumo feito por IA",
     intro="Resumidores de IA economizam tempo, mas podem deixar de fora condições importantes, misturar ideias ou afirmar coisas que a fonte nunca disse. Alguns minutos de verificação pegam a maioria dos problemas antes que eles cheguem às suas anotações, ao seu trabalho ou à sua caixa de entrada.",
     body="""<h2>Por que resumos de IA erram</h2>
<p>Resumidores de IA abstrativos geram um texto novo com base em padrões aprendidos a partir de enormes volumes de escrita. Na maioria das vezes o resultado é uma condensação justa, mas as falhas típicas incluem:</p>
<ul>
<li><b>Omissão:</b> deixar de fora uma exceção, uma limitação ou o outro lado de um argumento.</li>
<li><b>Exagero:</b> “pode reduzir” vira “reduz”; uma correlação vira uma causa.</li>
<li><b>Atribuição errada:</b> a opinião de um crítico aparece como se fosse do autor, ou uma citação é atribuída à pessoa errada.</li>
<li><b>Erros de números:</b> valores, unidades, datas ou períodos incorretos.</li>
<li><b>Invenção:</b> afirmações fluentes que simplesmente não estão na fonte, muitas vezes chamadas de alucinações.</li>
<li><b>Perda de tom:</b> ironia, humor ou incerteza achatados em frases neutras.</li>
</ul>
<h2>O checklist</h2>
<ol class="checks">
<li><b>Ideia principal:</b> o ponto central do resumo corresponde à tese do autor? Encontre a frase da fonte que o sustenta.</li>
<li><b>Números e datas:</b> confira cada valor com o original, incluindo unidades e períodos.</li>
<li><b>Nomes e citações:</b> pessoas, organizações e palavras citadas estão exatamente corretas?</li>
<li><b>Ressalvas:</b> palavras como “pode”, “alguns”, “preliminar” ou “nesta amostra” foram mantidas?</li>
<li><b>Autoria:</b> as afirmações continuam atribuídas a quem as fez?</li>
<li><b>Equilíbrio:</b> se a fonte apresenta vários pontos de vista, o resumo também apresenta?</li>
<li><b>Nada a mais:</b> cada afirmação pode ser rastreada até a fonte? Apague ou confirme o que não puder.</li>
<li><b>Adequação:</b> o tamanho e o nível de detalhe servem para o uso que você vai fazer?</li>
</ol>
<div class="example"><b>Exemplo</b><p><i>Original (fictício):</i> “Em um pequeno projeto-piloto em duas escolas, os alunos que usaram o novo programa de leitura leram um pouco mais de livros no bimestre do que os que não usaram. Os pesquisadores alertam que as escolas se ofereceram como voluntárias e podem ser diferentes das demais.”</p><p><i>Resumo falho, no estilo de IA:</i> “O novo programa de leitura faz os alunos lerem mais livros.”<br><i>Resumo corrigido:</i> Em um pequeno piloto em duas escolas, os alunos do programa de leitura leram um pouco mais de livros, embora as escolas voluntárias possam não ser representativas.</p></div>
<h2>Técnicas rápidas</h2>
<ul>
<li><b>Pesquise na fonte</b> os termos e números do resumo com a função de busca do navegador ou do app.</li>
<li><b>Leia a conclusão e as limitações</b> do original - as partes que a IA mais costuma comprimir.</li>
<li><b>Compare com um resumo extrativo.</b> O nosso <a href="/pt/resumir-texto/">resumidor de texto online</a> gratuito mostra as frases-chave com as palavras da própria fonte; se o resumo de IA enfatiza algo que essas frases não enfatizam, olhe com mais atenção.</li>
<li><b>Pergunte-se o que está faltando</b>, e não apenas se o que está ali é verdade.</li>
</ul>
<h2>Quando a verificação importa mais</h2>
<div class="table-scroll"><table>
<tr><th>Pouco em jogo</th><th>Muito em jogo</th></tr>
<tr><td>Decidir se vale a pena ler um artigo</td><td>Qualquer coisa que você vá citar ou entregar</td></tr>
<tr><td>Lembretes pessoais</td><td>Informações de saúde, jurídicas ou financeiras</td></tr>
<tr><td>Pegar a essência de uma newsletter</td><td>Resumos compartilhados com colegas ou clientes</td></tr>
</table></div>
<p>Quando há muito em jogo, leia você mesmo as partes relevantes do original e, em decisões de saúde, jurídicas ou financeiras, consulte um profissional qualificado.</p>
<h2>Usando o Text Summary com cuidado</h2>
<p>O Text Summary gera um Summary, um Highlight e Keywords para qualquer texto que você colar no iPhone ou no iPad. As Keywords servem como uma primeira checagem rápida - se um conceito importante do original não aparece, talvez o resumo o tenha deixado de lado. Use o checklist acima antes de confiar em um resultado, cite a fonte original e não o resumo, e siga as regras da sua escola ou empresa sobre IA.</p>""",
     faq=[
        ("Resumos de IA são confiáveis?", "Costumam ser úteis, mas não há garantia de que estejam corretos. Confira fatos, números, citações e conclusões importantes com a fonte."),
        ("O que é uma alucinação de IA em um resumo?", "Uma afirmação fluente que não tem base no texto original - por exemplo, um número inventado ou uma conclusão que o autor nunca tirou."),
        ("Posso citar um resumo feito por IA?", "Cite a obra original que você resumiu. Algumas instituições também exigem que você declare o uso de IA."),
     ],
     related=["extractive-vs-abstractive", "summarize-without-plagiarism", "research-paper"]),

dict(key="summarize-without-plagiarism", kind="k3", lang="pt", path="/pt/guias/resumir-sem-plagio/", emoji="\U0001F6E1️",
     title="Como resumir sem plágio: guia prático",
     desc="Como resumir um texto sem cometer plágio: escreva a partir do que entendeu, evite a paráfrase colada, cite a fonte e use IA dentro das regras da instituição.",
     h1="Como resumir sem plágio",
     intro="Resumir o trabalho de outra pessoa é legítimo e esperado na escrita acadêmica e profissional, desde que as palavras sejam suas e o crédito seja do autor. Estes hábitos mantêm seus resumos claramente do lado certo da linha.",
     body="""<h2>O que conta como plágio em um resumo?</h2>
<p>Plágio é apresentar palavras ou ideias de outra pessoa como se fossem suas. Em resumos, isso costuma acontecer de três formas:</p>
<ul>
<li><b>Sem citação:</b> resumir as ideias de uma fonte sem mencioná-la.</li>
<li><b>Texto copiado:</b> reaproveitar expressões ou frases sem aspas, mesmo citando a fonte.</li>
<li><b>Paráfrase colada (patchwriting):</b> manter a estrutura das frases originais e só trocar palavras por sinônimos.</li>
</ul>
<p>Entregar um texto gerado por uma ferramenta de IA como se fosse seu também pode violar as regras de integridade acadêmica, dependendo da sua instituição.</p>
<h2>Um método que evita a cópia</h2>
<ol class="checks">
<li><b>Leia até entender.</b> Não dá para resumir com as próprias palavras o que você não consegue explicar.</li>
<li><b>Anote com as suas palavras,</b> e marque qualquer trecho copiado literalmente com aspas e o número da página.</li>
<li><b>Feche a fonte</b> e escreva o resumo a partir das suas anotações e da sua memória.</li>
<li><b>Compare com o original</b> para checar a precisão e eventuais ecos acidentais da redação do autor.</li>
<li><b>Cite a fonte</b> no padrão exigido, no texto e nas referências.</li>
</ol>
<h2>Paráfrase colada x resumo de verdade</h2>
<div class="example"><b>Exemplo</b><p><i>Original (fictício):</i> “Hortas comunitárias podem fortalecer bairros ao oferecer aos moradores um espaço compartilhado para se encontrar, cooperar e se orgulhar do lugar onde vivem.”</p><p><i>Paráfrase colada (evite):</i> Hortas comunitárias podem reforçar bairros ao dar aos residentes um espaço comum para se reunir, colaborar e sentir orgulho do seu entorno.<br><i>Resumo de verdade:</i> Segundo o autor, hortas comunitárias ajudam a aproximar os vizinhos.</p></div>
<p>A versão colada acompanha o original palavra por palavra. O resumo condensa a ideia e a apresenta com uma estrutura nova, indicando a autoria.</p>
<h2>Como citar resumos</h2>
<div class="table-scroll"><table>
<tr><th>Situação</th><th>O que fazer</th></tr>
<tr><td>Resumir uma fonte inteira</td><td>Cite autor e ano (ou o equivalente no seu padrão, como ABNT ou APA) e inclua a obra nas referências</td></tr>
<tr><td>Resumir uma parte específica</td><td>Acrescente a página ou a seção, se o seu padrão recomendar</td></tr>
<tr><td>Manter uma expressão marcante</td><td>Coloque entre aspas, com a citação</td></tr>
<tr><td>Conhecimento geral</td><td>Fatos amplamente conhecidos em geral dispensam citação; na dúvida, cite</td></tr>
</table></div>
<h2>Expressões de atribuição ajudam</h2>
<p>Expressões como “Silva argumenta que...” ou “Segundo o relatório...” deixam claro quais ideias vêm da fonte e tornam a sua própria contribuição mais fácil de enxergar. Use-as no início e, em resumos mais longos, relembre o leitor de tempos em tempos.</p>
<h2>Ferramentas de IA e integridade acadêmica</h2>
<ul>
<li>Verifique a política da sua disciplina ou instituição antes de usar resumidores de IA em trabalhos avaliados.</li>
<li>Se o uso de IA for permitido, cumpra as exigências de declaração.</li>
<li>Cite a fonte original, e não a ferramenta de resumo, pelas ideias.</li>
<li>Confira o resumo com a fonte - a responsabilidade pelos erros é sua.</li>
<li>Lembre-se de que detectores de similaridade e professores podem sinalizar textos que não parecem escritos por você.</li>
</ul>
<h2>Onde o Text Summary se encaixa</h2>
<p>O Text Summary no iPhone e no iPad foi feito para ajudar você a entender textos rapidamente: cole uma leitura e receba um Summary, um Highlight e Keywords. Usado assim - para captar a ideia principal antes de escrever o seu próprio resumo a partir das suas anotações -, ele apoia o aprendizado. Copiar o resultado em trabalhos avaliados pode não ser permitido, então siga as regras da sua instituição. Veja também <a href="/pt/guias/diferenca-entre-resumo-e-parafrase/">a diferença entre resumo e paráfrase</a>.</p><p>Se tiver dúvida sobre a necessidade de citar algo, pergunte ao professor ou consulte as orientações de integridade acadêmica da sua instituição; citar demais raramente é problema, citar de menos muitas vezes é.</p>
""",
     faq=[
        ("Preciso citar a fonte se escrevi o resumo com as minhas palavras?", "Sim. As palavras são suas, mas as ideias são da fonte, então a citação é obrigatória."),
        ("O que é paráfrase colada (patchwriting)?", "Reescrever um trecho trocando palavras por sinônimos e mantendo a estrutura original. Muitas instituições consideram isso plágio."),
        ("Um detector de plágio consegue identificar resumos de IA?", "Algumas ferramentas tentam, com confiabilidade variável. Independentemente da detecção, siga a política da sua instituição sobre o uso de IA."),
     ],
     related=["summary-vs-paraphrase", "check-ai-summaries", "students"]),
]

