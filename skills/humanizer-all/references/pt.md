# Portuguese (pt)

Norms checked against official orthographic references for Brazil and Portugal. Scan rules tested on about 290,000 words of human-written text from both countries: news, blogs, marketing and opinion.

**Settle the variety before the first edit.** The default is Brazilian (BR); European (PT) has its own section below. Tags `BR` and `PT` mark patterns for one variety; no tag means both. Several fixes are right in one and wrong in the other. Go by the target country or site locale, then the vocabulary and spelling of the text.

Run the scan with the variety: `scan.py --lang pt --variant br` or `--variant pt`. Without the switch it assumes Brazil, so European text gets ordinary words such as `registo` listed as foreign. The single-variety checks report as medium because they are only right once the variety is settled. Rule `pt-41` (forms of both varieties in one text) works with or without it.

## What is specific to this language

- **Models lean Brazilian.** Text meant for Portugal drifts to `está fazendo`, `usuário`, `Me diga`. The reverse also happens: Brazilian copy picks up `permite-nos`.
- **The gerund tail** (`..., reforçando o compromisso com...`) is the English "-ing" clause in Portuguese and the most productive tell. The Brazilian progressive (`estou fazendo`) is plain grammar; never touch it in BR.
- **English scaffolding hides in small words**: a pronoun in every clause, possessives with obvious owners, `um/uma` before professions, evaluative adjectives before the noun.
- **Flight from `é`, `tem`, `está`, `fica`**: `configura-se como`, `conta com`, `encontra-se`.
- **School-essay and office layer.** Models imitate the Brazilian exam essay (`Diante do exposto`, `É inegável que`) and the public notice (`cumpre salientar`, `no âmbito de`).
- **Formal is not machine.** Legal, academic and institutional Portuguese is naturally nominal and impersonal. English plain-style thresholds over-flag it.
- **The travessão is a native mark** for dialogue and asides. Only density is a finding.
- **Loanwords cut both ways in BR.** Tech and marketing people say `deploy`, `churn`, `feedback`. Literal calques (`acionável`, `no final do dia`) are the problem, not the loans.
- **BR `bilhão` is 10⁹; PT `bilião` is 10¹².** 10⁹ in PT is `mil milhões`. A slip here is a factual error.

## Patterns

Strengths are defined in SKILL.md. "Also" lines are variants of the same habit that need their own repair.

**Tests for a doubtful sentence**
- *Cut it.* If nothing is lost, leave it out.
- *Swap the subject.* If it would fit another company, city or product unchanged, it says nothing about this one. Use a fact the text already has, or cut.
- *Say it aloud.* If the author would put it more plainly to a colleague, write that. The register stays; only the padding goes.

### A. Vocabulary

### A1. Stacked prestige words — strength: medium
`Crucial`, `robusto`, `cenário`, `jornada`, `impulsionar`, `potencializar`, `holístico`: they praise instead of describing. The signal is several in one passage; `essencial` once is nothing.
Before: Um atendimento robusto é crucial para potencializar a jornada do cliente no cenário atual.
After: Um bom atendimento faz diferença para o cliente.
Legitimate when: literal or technical (`estimador robusto`, `jornada de trabalho`, `cenário` for a forecast).

### A2. Inflated importance — strength: strong; a single `papel fundamental` is medium
Ordinary facts become milestones, legacies or turning points.
Before: A abertura da segunda loja representa um marco decisivo na trajetória da padaria e reafirma seu papel fundamental no bairro.
After: A padaria abriu a segunda loja no bairro.
Legitimate when: the text shows the consequence, or a named source makes the claim. `Marco legal`, `marco regulatório`, `marco temporal` are fixed terms.
Also, a revolution announced (`mudança de paradigma`, `está transformando a forma como`, `redefine o conceito de`). Before: O pagamento por aproximação está transformando a forma como compramos: em 2023 a feira passou a aceitar cartão. After: Em 2023 a feira passou a aceitar cartão por aproximação.
Also, played down and then inflated. Before: Embora pareça um detalhe simples, a etiqueta é um dos pilares mais poderosos da loja. Ela traz o preço e o tamanho. After: A etiqueta traz o preço e o tamanho. (If the author does rank the label that high, keep it: `A etiqueta importa muito na loja`.)

### A3. Avoiding é / tem / está / fica — strength: medium
`Configura-se como`, `constitui-se em`, `conta com`, `dispõe de`, `encontra-se`. In series it reads as a press release.
Before: O hostel configura-se como opção econômica, conta com doze quartos e encontra-se a duas quadras da praia.
After: O hostel é uma opção econômica, tem doze quartos e fica a duas quadras da praia.
Legitimate when: legal definitions (`constitui crime`), `contar com` meaning "rely on", or a single instance.

### A4. Brochure praise — strength: strong
`De tirar o fôlego`, `experiência única`, `solução completa`, `sob medida para as suas necessidades`. Fits any place or product.
Before: Viva uma experiência única em uma pousada encantadora no coração da serra, com café da manhã incluído.
After: A pousada fica na serra e inclui o café da manhã.
Legitimate when: the adjective is followed by its proof. Selling is fine; empty praise is the fault.
Also, detail as a slogan (`cada detalhe importa`, `cada minuto conta`) and the frame `nós acreditamos que`. Before: Acreditamos que cada detalhe conta. Por isso, revisamos cada bicicleta antes da entrega. After: Revisamos cada bicicleta antes da entrega.

### A5. Empty intensifiers — strength: medium
`Significativamente`, `extremamente`, `verdadeiramente`. The long suffix makes clusters audible.
Before: O aplicativo é extremamente simples e melhora significativamente a rotina.
After: O aplicativo é simples e melhora a rotina.
Legitimate when: the adverb carries information (`parcialmente pago`, `estatisticamente significativo`). Spoken `muito bom` is normal.
Also, `real`, `verdadeiro`, `genuíno`, `honesto` before a noun, with no false version named. Before: O plano traz uma economia real: custa R$ 12 a menos por mês. After: O plano custa R$ 12 a menos por mês. (Keep `receita real, já sem as devoluções`: the contrast is stated.)

### A6. Synonym cycling — strength: medium
One referent, a new name in each sentence.
Before: A cooperativa comprou dois caminhões. A entidade contratou motoristas. A organização também alugou um galpão.
After: A cooperativa comprou dois caminhões, contratou motoristas e alugou um galpão.
Legitimate when: the new name adds a fact. News style tolerates one alternation.

### A7. Forced purism — strength: medium, BR tech and marketing
Translating terms the field uses in English.
Before: Depois da implantação em produção, a retroalimentação dos usuários foi boa e a rotatividade de clientes caiu.
After: Depois do deploy em produção, o feedback dos usuários foi bom e o churn caiu.
Legitimate when: general public, government, school material, house style. PT translates more. `Fluxo de trabalho`, `computação em nuvem`, `aprendizado de máquina` are ordinary Portuguese and stay.
### A8. One worn metaphor all the way through — strength: medium
`Ecossistema`, `jornada`, `cenário`, `pilar`, `panorama` return in every paragraph, and the image explains nothing. Name the thing the word stands for.
Before: O ecossistema da feira cresceu. Nesse ecossistema, o produtor precisa de barraca própria, e o ecossistema cobra taxa.
After: A feira cresceu. O produtor precisa de barraca própria e paga taxa.
Legitimate when: it is the term of the field (`ecossistema costeiro`, `jornada do cliente` in a UX text), or the author develops the image. Then the same word throughout is right.

### A9. Coined labels — strength: weak-alone
`O paradoxo da…`, `a armadilha da…`, `o déficit de…`: a phrase made up on the spot and dressed as a known concept.
Before: É o paradoxo da agenda aberta: quanto mais horários o salão oferece, mais clientes faltam.
After: Quanto mais horários o salão oferece, mais clientes faltam.
Legitimate when: the concept exists (`paradoxo de Simpson`), or the author defines the label and goes on using it. If you cannot tell what it means, ask.

### A10. Filler phrases — strength: medium
Several words doing the work of one. A clarity fault in any writer, human or not.
Before: Devido ao fato de que o elevador parou, o porteiro tem a capacidade de liberar a escada no presente momento.
After: Como o elevador parou, o porteiro já pode liberar a escada.
Legitimate when: legal and procedural wording. The replacements are in the word list.

### A11. Reputation in place of facts — strength: medium
A row of outlets, `presença ativa nas redes`, `amplamente reconhecida`, `referência no setor` stand in for what the person did or said.
Before: Amplamente reconhecida e com presença marcante nas redes, Lívia dá aulas de cerâmica em Olinda desde 2011.
After: Lívia dá aulas de cerâmica em Olinda desde 2011. (Tell the user which praise went.)
Legitimate when: press pages, bios, credits. Named outlets and follower counts are facts: thin a long list only with the user's agreement, and ask what one of the outlets reported.

### B. Syntax and calques

### B1. Gerund tail — strength: strong
Comma + `destacando / reforçando / evidenciando / refletindo / garantindo` + abstract noun. It poses as analysis and adds an unsupported claim.
Before: A prefeitura trocou a iluminação de quatro praças, reforçando seu compromisso com a segurança.
After: A prefeitura trocou a iluminação de quatro praças.
Legitimate when: the gerund gives manner, means, simultaneity or a real result (`reduziu o prazo cortando uma etapa`). If the tail holds a claim the author means, keep it with a finite verb: `e diz que quer melhorar a segurança`.

### B2. Not just X but Y — strength: medium
`Não é apenas X, é Y`, `Não se trata de X, mas de Y`, `vai muito além de`, also split in two sentences. It rejects something nobody said.
Before: Cozinhar não é apenas preparar alimentos. É criar memórias.
After: Cozinhar também cria memórias.
Legitimate when: it corrects a real misconception, or `não só… como também` joins two facts. One per text is fine.
Also, a countdown of denials. Before: Não foi o preço. Não foi o cardápio. Foi o barulho que afastou os clientes. After: O que afastou os clientes foi o barulho, não o preço nem o cardápio.
Also, a clipped negative tail or a run of `sem`. Before: Sem cadastro. Sem taxa. Só a sua lista de compras. After: Dá para usar a lista de compras sem cadastro e sem taxa.

### B3. "Não é sobre X, é sobre Y" — strength: strong
`Ser sobre` here renders English *to be about*. Books and films are `sobre` something; actions and companies are not.
Before: Liderar não é sobre mandar. É sobre servir.
After: Liderar é servir, não mandar.
Legitimate when: subject matter (`o filme é sobre a ditadura`) or irony.

### B4. Calqued idioms — strength: strong
`No final do dia` (figurative), `mudança de jogo`, `levar ao próximo nível`, `desbloquear o potencial`, `navegar pelos desafios`, `estar na mesma página`, `um lembrete gentil`, `isso ressoa comigo`.
Before: No final do dia, precisamos estar na mesma página para levar o projeto ao próximo nível.
After: No fim das contas, o projeto só melhora se a gente se entender.
Legitimate when: literal (`entregamos no final do dia`), or the author's own office slang.
Also, verbs and links carried over word by word: `isso ressoa`, `baseado nisso, decidimos`, `correr um experimento`, `colocar de outra forma`, `tomar vantagem de`, `performar`. Before: Baseado nisso, vamos correr um teste para ver se o anúncio performa. After (BR): Com base nisso, vamos rodar um teste para ver se o anúncio dá resultado. (`Performar` is everyday slang in Brazilian marketing teams: leave it there.)

### B5. False friends — strength: strong once the meaning is confirmed
`Eventualmente` means "possibly, now and then", not *eventually*. `Atualmente` is "currently", not *actually*. Also `endereçar um problema` (tratar, resolver), `aplicar para uma vaga` (candidatar-se), `compreensivo` for *comprehensive* (completo), `realizar que` (perceber que).
Before: Ela aplicou para a vaga e eventualmente foi contratada.
After: Ela se candidatou à vaga e acabou sendo contratada.
Legitimate when: the word has its Portuguese meaning. Changing `eventualmente` alters the claim, so check the source text or ask. `Assumir que` and `suportar` in software are now common; change only in careful prose.

### B6. Pronoun in every clause — strength: medium
The verb already carries the person.
Before: Nós somos uma equipe pequena. Nós acreditamos em prazos curtos e nós respondemos rápido.
After: Somos uma equipe pequena, acreditamos em prazos curtos e respondemos rápido.
Legitimate when: contrast (`eu cozinho, você lava`), ambiguity, emphasis. Spoken BR keeps `eu` and `você` more than written BR; do not strip dialogue or chat.

### B7. Surplus possessives and articles — strength: medium
English needs *your hands*, *is a nurse*; Portuguese does not. `Seu/sua` can also mean "his/her".
Before: Lave as suas mãos antes de abrir a sua embalagem. Meu irmão é um enfermeiro.
After: Lave as mãos antes de abrir a embalagem. Meu irmão é enfermeiro.
Legitimate when: ownership matters, or the noun is qualified (`é um enfermeiro experiente`).

### B8. Fronted evaluative adjectives — strength: medium
Default order is noun + adjective; fronting is literary or subjective.
Before: Oferecemos uma inovadora plataforma com avançados recursos.
After: Oferecemos uma plataforma inovadora, com recursos avançados.
Legitimate when: short common adjectives (`boa ideia`, `novo prazo`) and pairs where position changes meaning (`velho amigo / amigo velho`).

### B9. Passive chains — strength: medium
`Foi realizada`, `foram identificados`, several in a row, with a known agent.
Before: A vistoria foi realizada pelos bombeiros e foram identificadas duas falhas.
After: Os bombeiros fizeram a vistoria e encontraram duas falhas.
Legitimate when: the agent is unknown or irrelevant, or the topic is the patient (`o museu foi reaberto`). Never invent the agent. Do not swap mechanically to `identificaram-se`: stiffer still in BR.

### B10. Verbs turned into nouns — strength: medium
`Realizar a análise de`, `efetuar o pagamento`, `proceder à verificação`.
Before: Realizamos a verificação dos dados e procedemos à correção dos erros.
After: Verificamos os dados e corrigimos os erros.
Legitimate when: the noun is the event itself (`realizar uma cirurgia`) or takes modifiers the verb cannot carry.

### B11. "Permite que você…", serial "você pode" — strength: medium
*Allows you to* and *you can* carried over.
Before: O painel permite que você acompanhe os pedidos, e você pode exportar os dados em CSV.
After: No painel, você acompanha os pedidos e exporta os dados em CSV.
Legitimate when: a real permission or option (`você pode cancelar até sexta`). There the modal is content and stays.

### B13. `O mesmo` as a pronoun — strength: medium
Native officialese that models copy.
Before: Recebemos o formulário e o mesmo será analisado.
After: Recebemos o formulário, que será analisado.
Legitimate when: it means "the same thing" (`penso o mesmo`), or in quoted rules.
### B14. Chains of `de` — strength: weak-alone
Four or five nouns hung on `de/da/do` hide the action. Typical of office prose and of translated English noun stacks.
Before: A proposta trata da melhoria do processo de gestão de pedidos de troca de produtos.
After: A proposta quer melhorar o modo de atender os pedidos de troca.
Legitimate when: official names (`Secretaria de Estado da Cultura`), legal terms, technical terms with a fixed form.

### B15. Range without a scale — strength: weak-alone
`De X a Y`, `desde X até Y, passando por Z` join things with nothing between them, to sound wide.
Before: A oficina ensina desde poda até contabilidade, passando por irrigação.
After: A oficina ensina poda, irrigação e contabilidade.
Legitimate when: there is a real scale or route (`de 5 a 40 alunos`, `de Santos a Itanhaém`).

### C. Rhythm and structure

### C1. Connective at the head of every paragraph — strength: strong when stacked
`Além disso… Nesse sentido… Dessa forma… Por fim…`: the link is announced, not made.
Before: O frete ficou mais barato. Nesse sentido, as vendas subiram. Dessa forma, a loja contratou mais gente.
After: O frete ficou mais barato e as vendas subiram; por isso, a loja contratou mais gente.
Legitimate when: isolated. Keep every connective that carries real cause or contrast, or use a lighter one: `mas`, `por isso`, `só que` (BR, informal).

### C2. Exam-essay opening — strength: strong
`Em um mundo cada vez mais…`, `No cenário atual`, `Desde os primórdios`, `Na era digital`, `É inegável que`.
Before: Em um mundo cada vez mais conectado, a segurança é um tema de extrema relevância. Comece trocando a senha do e-mail.
After: Comece trocando a senha do e-mail.
Legitimate when: an actual exam essay, or a time phrase that introduces a dated comparison.
Also, an audience of everyone (`seja você iniciante ou experiente`, `independentemente do seu setor`). Before: Seja você iniciante ou veterano, a corrente precisa de óleo a cada 200 km. After: A corrente precisa de óleo a cada 200 km.
Also, the invitation to imagine (`Imagine um mundo onde…`, `E se eu te dissesse que…`). Before: Imagine um mundo onde a sua horta se rega sozinha. O temporizador custa R$ 80 e faz isso. After: O temporizador custa R$ 80 e rega a horta sozinho.

### C3. Announced conclusion — strength: medium
`Em suma`, `Em resumo`, `Diante do exposto`, then what was just said.
Before: O aluguel subiu e a procura caiu. Em suma, há menos gente alugando e os preços estão mais altos.
After: O aluguel subiu e a procura caiu.
Legitimate when: papers, legal opinions (`Ante o exposto, requer`), long reports, or an ending that adds a decision.

### C4. Generic hopeful closer — strength: strong
`O futuro é promissor`, `O céu é o limite`, `O melhor ainda está por vir`.
Before: A associação tem 80 sócios e segue firme rumo a um futuro promissor.
After: A associação tem 80 sócios.
Legitimate when: a dated plan or a reasoned forecast. Letters may close warmly.
Also, a forecast nobody could check (`tem tudo para marcar a próxima década`). Cut it, or ask what it rests on. Dated plans stay.

### C5. Forced triads — strength: weak-alone
Three adjectives, three nouns, paragraph after paragraph.
Before: Um processo ágil, rápido e veloz, com qualidade e excelência.
After: Um processo rápido e bem-feito.
Legitimate when: there really are three things. Drop near-synonyms only, never a distinct claim.

### C7. Self-answered questions and staged reveals — strength: strong for reveals, medium for a lone question
`O resultado? …`, `O segredo? …`, `E é aí que tudo muda`, `Spoiler:`.
Before: O problema? Ninguém avisou o porteiro. E é aí que tudo muda.
After: O problema é que ninguém avisou o porteiro.
Legitimate when: FAQ headings, video scripts, or one real surprise.
Also, the colon reveal (`Eis a questão:`, `A grande sacada é:`, `E é aí que entra…`). Before: O forno liga em 5 minutos. Mas aqui está o detalhe: ele só funciona em 220 V. After: O forno liga em 5 minutos, mas só funciona em 220 V.

### C8. Broken-line drama and slogans — strength: medium
One-sentence paragraphs for suspense, then `Simples assim.` or `E está tudo bem.` (the therapeutic *and that's okay*).
Before: Eu errei.⏎⏎Feio.⏎⏎E está tudo bem.
After: Eu errei feio, e tudo bem.
Legitimate when: chat, fiction, ads, quoted proverbs, or a writer whose samples do it.

### C10. Announcing instead of saying — strength: strong
`Vale ressaltar que`, `É importante destacar que`, `Neste artigo, vamos explorar`, `Sem mais delongas`.
Before: Vale ressaltar que o prazo termina na sexta-feira.
After: O prazo termina na sexta-feira.
Legitimate when: a thesis introduction that states its plan, or a warning that must stand out. `Vale lembrar` once in journalism and `importa referir` once in PT are normal.
Also, the same map in every section: `Nesta seção, veremos…`, then `Como vimos…`. Before: Como vimos nesta seção, o adubo entra em março. Na próxima, abordaremos a poda. After: O adubo entra em março. (The next heading announces the pruning.)
Also, `Vamos destrinchar`, `Vamos por partes`, `Vou te mostrar como`: start with the first part.

### C11. Trouble raised to be dismissed — strength: medium
`Apesar dos desafios, segue…`, `Embora X seja impressionante, Y ainda é um desafio`, often under a heading such as `Desafios e perspectivas`. Vague trouble balanced by vague success. Keep the concrete half.
Before: O mercado enfrenta desafios como a falta de vagas. Apesar desses desafios, continua prosperando.
After: O mercado continua cheio, mas faltam vagas para estacionar.
Legitimate when: both sides are concrete and weighed. Every real limitation and every verdict of the author's stays.

### C12. Same point restated — strength: medium
One idea returns with a new connective: `De fato…`, `Em outras palavras…`, `Isso significa que…`, `Ou seja…`. Ask what each sentence adds and merge the ones that share a point.
Before: Fazer backup é essencial. De fato, quem não copia os arquivos corre riscos. Em outras palavras, sem cópia você pode perder tudo.
After: Sem backup, você pode perder tudo.
Legitimate when: teaching material, a definition for lay readers, a summary for people who skip.
Also, borrowed weight from history: `assim como a eletricidade…, como a internet…, como o celular…`. Keep the comparison the text develops and offer to cut the rest.

### C13. List written out as prose — strength: medium
`O primeiro aspecto é… O segundo ponto é… Por fim, o quinto fator…`: a numbered list pretending to be an argument.
Before: O primeiro ponto a considerar é o peso. O segundo ponto é o preço. O terceiro ponto é a garantia.
After: Considere o peso, o preço e a garantia.
Legitimate when: legal reasoning, exam essays, speech, or items that each take a paragraph. Real steps become a numbered list.

### C14. Objections and options nobody raised — strength: medium
The text defends itself (`não estou dizendo que…`, `não me entenda mal`) or rejects an option no one proposed (`uma saída tentadora seria…, mas`). Often a leftover from the prompt or an earlier draft.
Before: Seria tentador mandar os recibos por fax, mas isso não faria sentido. Mandamos os recibos por e-mail no dia 5.
After: Mandamos os recibos por e-mail no dia 5.
Legitimate when: design documents, FAQs and essays that weigh real options, or an objection with a named author. A rejected option may be a decision record: ask before cutting.

### C15. Same opening, sentence after sentence — strength: weak-alone
`Precisamos… Precisamos… Precisamos…` or the same subject named each time.
Before: Precisamos rever o contrato. Precisamos ouvir os vizinhos. Precisamos marcar a data.
After: Precisamos rever o contrato, ouvir os vizinhos e marcar a data.
Legitimate when: speeches, manifestos, parallel steps, a rhythm the author wants.

### C16. Maxims and quotable closers — strength: strong as a closer, otherwise medium
`X é a moeda de Y`, `X é o novo Y`, `não é ferramenta, é espelho`, and the paragraph that ends on `Pequenas mudanças, grandes resultados.` Delete the closer; a rewritten maxim is still a maxim. If a claim is inside, state it with the condition the maxim hid.
Before: Pusemos a lixeira perto da porta e o lixo no chão caiu pela metade. Pequenos gestos, grandes mudanças.
After: Pusemos a lixeira perto da porta e o lixo no chão caiu pela metade.
Before: Confiança é a moeda de uma oficina.
After: Uma oficina depende da confiança dos clientes.
Legitimate when: a proverb, a quotation, a columnist who ends this way.

### C17. Question as a bridge — strength: medium
`Mas o que isso significa para você?`, `E por que isso importa?`: the next sentence answers at once.
Before: O que isso significa para o inquilino? O aluguel passa a vencer no dia 5.
After: Para o inquilino, o aluguel passa a vencer no dia 5.
Legitimate when: FAQs, interviews, classes, headings, or a question the text works to answer. An open question stays open.

### C18. Blocks that could change places — strength: medium
Every paragraph has the same length and shape (topic, elaboration, wrap-up), every list has three items, and no paragraph leans on the one before. Work on content: delete the wrap-ups, join paragraphs that share a point. Do not vary lengths for their own sake.
Before: As vagas são poucas. São apenas doze. Isso torna o estacionamento um desafio.
After: Estacionar é difícil: são apenas doze vagas.
Legitimate when: reference entries, listings, forms, petitions. If the link between two points is missing, report it; do not invent a `porque`.

### C19. An answer that does not answer — strength: medium
`Depende de vários fatores`, `há prós e contras`, `por um lado… por outro` with nothing chosen, when the text does have the answer.
Before: O melhor adubo depende de vários fatores. Em solo argiloso, use composto.
After: Em solo argiloso, use composto.
Legitimate when: the answer really depends and the factors follow, or the author is undecided. Never decide for the author.

### C20. The answer comes last — strength: medium
A reply retells the background to someone who knows it and decides in the last line.
Before: Como combinamos, esperamos a vistoria. O fiscal veio na segunda e aprovou a fiação. Então, sim, pode mudar na sexta.
After: Pode mudar na sexta, sim. O fiscal aprovou a fiação na segunda.
Legitimate when: the text stands alone, the reader is new to it, or bad news needs a sentence of context.

### D. Register and voice

### D1. Office language outside offices — strength: strong in informal text, otherwise medium
`Venho por meio deste`, `cumpre salientar`, `no que tange a`, `outrossim`, `supracitado`.
Before: Venho por meio deste informar que, no que tange ao seu pedido, o mesmo já foi despachado.
After: Seu pedido já foi despachado.
Legitimate when: petitions, contracts, official letters, public calls. There `sem prejuízo de`, `nos termos do art.`, `para os devidos efeitos` can have legal force and stay.

### D2. Telemarketing gerund — strength: strong, BR
`Vou estar enviando`. A call-centre habit and a national joke; a style fault, human or not.
Before: Vamos estar entrando em contato na segunda.
After: Vamos entrar em contato na segunda.
Legitimate when: an action in progress at a future moment (`às dez vou estar dirigindo`). Not to be confused with `estou enviando`.

### D3. Clitics from the other grammar — strength: medium
BR prose prefers the pronoun before the verb: `isso nos permite`. Models write `isso permite-nos` or mesoclisis (`enviar-lhe-emos`).
Before (BR): O cartão permite-lhe pagar depois e o app avisa-o do vencimento.
After: O cartão permite pagar depois, e o app avisa do vencimento.
Legitimate when: PT, where this is the rule. In formal BR, `Trata-se de` and `Sabe-se que` at the start of a sentence and `avisá-lo` after an infinitive are standard. `Me avisa` in informal BR is right: do not turn it into `Avise-me`.

### D4. Chatbot residue — strength: strong
`Claro!`, `Ótima pergunta!`, `Espero ter ajudado`, `Quer que eu…?`, unfilled `[Seu nome]`, `até a minha última atualização`.
Before: Claro! Aqui está a legenda: Hoje tem feijoada.
After: Hoje tem feijoada.
Legitimate when: real correspondence. `Fico à disposição` and `Qualquer dúvida, me chama` are normal human sign-offs.
Also, praise and recap of the reader (`Você tem toda a razão`, `Excelente observação`). Before: Excelente ponto sobre o frete! Sua preocupação faz todo o sentido. Acima de R$ 150, a entrega é grátis. After: Acima de R$ 150, a entrega é grátis. (A complaint still deserves one specific sentence of acknowledgement.)
Also, reasoning or raw Markdown left on the page (`**`, `##` in an e-mail): keep the words, drop the marks.

### D5. Translated e-mail courtesy — strength: strong
`Espero que este e-mail o encontre bem`, `Sinta-se livre para`.
Before: Espero que este e-mail o encontre bem. Sinta-se livre para responder por aqui.
After (BR): Bom dia, tudo bem? Se quiser, responda por aqui.
After (PT): Bom dia. Se quiser, responda por aqui.
Legitimate when: `Espero que esteja bem` and `Não hesite em contactar-nos` (PT) are natural and stay.

### D6. Vague authority — strength: medium
`Especialistas afirmam`, `estudos apontam`, `é amplamente reconhecido`.
Before: Estudos apontam que caminhar todos os dias ajuda a dormir.
After: Caminhar todos os dias pode ajudar a dormir. (Then ask which studies.)
Legitimate when: the source follows. Dropping the attribution raises certainty, so keep a hedge or keep the attribution and flag it. Never supply a source.
Also, a figure with no base (`aumento de 300%`) or a test nobody names (`testes comprovam`). Leave the claim and ask: over what period, compared with what, which test.
Also, in legal texts, `conforme entendimento consolidado` with no ruling cited: report the gap, never fill in an article or a precedent.

### D7. Stacked hedges — strength: medium
Before: A mudança talvez possa eventualmente gerar algum atraso.
After: A mudança pode gerar algum atraso.
Legitimate when: one hedge matching the real doubt. Collapse to one, never to zero.
Also, routine warnings no one asked for (`os resultados podem variar`, `consulte sempre um profissional`). Before: Pintei o portão de verde. Os resultados podem variar. After: Pintei o portão de verde. (Warnings on safety, health, law or money are frozen.)

### D8. Staged sincerity — strength: weak-alone
`Vou ser honesto:`, `Confesso que`, `A verdade é que` before something banal.
Before: Vou ser bem honesto com vocês: organizar festa dá trabalho.
After: Organizar festa dá trabalho.
Legitimate when: a real admission. `Olha`, `sinceramente`, `na real` in BR speech are ordinary.
Also, `Sinceramente?` or `Olha,` as a staged pause, and the announced simple truth (`A verdade é simples:`, `No fundo, tudo se resume a`). Before: Preciso mesmo de luva? Olha, sinceramente? No inverno, sim. After: No inverno, a luva é necessária.

### D9. Register collage — strength: medium
Street and notary in one breath, from asking a model for a "casual" voice.
Before: E aí, pessoal! Informamos que a unidade encontra-se fechada, beleza?
After: Pessoal, a unidade está fechada.
Legitimate when: irony, or a real author's mix.
Also, personality added by an editor: `bora`, `tipo assim`, a joke or an opinion the author never had. Take it out; warmth has to come from the author's own text.

### D10. BR/PT mixture — strength: strong
`Equipa` beside `usuário`, `está fazendo` beside `telemóvel`. Not proof of a machine (migrants and translators mix too), but it needs fixing or reporting.
Before (PT): A equipa está analisando o seu cadastro.
After (PT): A equipa está a analisar o seu registo.
Legitimate when: quotes, names, dialogue, or an author with a mixed background who wants it.
### D11. Insider framing — strength: strong
`O que ninguém te conta sobre…`, `o erro que 90% das pessoas cometem`, `poucos sabem, mas`: a secret that any manual contains.
Before: O que ninguém te conta sobre pão caseiro é que cozinha fria atrasa a fermentação.
After: Cozinha fria atrasa a fermentação do pão caseiro.
Legitimate when: the text shows that others did miss it. A percentage with no source goes to the user as a question.

### D12. Knowledge-gap filler — strength: strong
A cutoff notice, or a guess that covers a missing fact: `embora os detalhes sejam escassos`, `mantém uma vida discreta`, `tudo indica que tenha estudado em…`.
Before: Embora os detalhes sejam limitados, o fundador provavelmente cresceu entre artesãos. Ele abriu o ateliê em 2008.
After: Ele abriu o ateliê em 2008. (Tell the user that the guess was cut.)
Legitimate when: a researcher states a real limit of the evidence. Then keep the limit and the hedge.

### D13. Reference that does not hold up — strength: strong; report, don't repair
A source missing from the text's own list, one DOI on two works, a page or a journal that cannot be found, a quotation with no origin. Models invent these, and people mistype them.
Before: A frequência subiu 12% (Moura, 2021). [No Moura in the list.]
After: Unchanged, with a question to the user: which source is this? If it does not exist, the 12% goes with it.
Legitimate when: never your call. Do not swap the name or the year, and do not blur it into `segundo estudos`.

### D14. Generic call to engage — strength: medium
`Salve este post`, `Compartilhe com quem precisa ler isso`, `E você, o que acha? Conte nos comentários`, six hashtags.
Before: Foi assim que cortamos a embalagem para nove minutos. E você, o que acha? Comente aqui embaixo! #Foco #Gestão #Sucesso
After: Foi assim que cortamos a embalagem para nove minutos.
Legitimate when: a call to action was requested, or the author wants a specific answer. Then ask the specific thing.

### D15. Importance stamped on — strength: medium
`E isso importa`, `faz toda a diferença`, `as implicações são profundas`: the text grades its own point.
Before: Uma bomba roda à noite e a outra só de dia, e isso faz toda a diferença.
After: Uma bomba roda à noite e a outra só de dia.
Legitimate when: the consequence follows. Then lead with it: `à noite a energia é mais barata`.

### D16. Benefit with the cost denied — strength: medium
`Sem abrir mão da qualidade`, `sem comprometer a segurança`: sounds like a guarantee and gives nothing to check. It is still a claim, so state it plainly or ask how it is done.
Before: O forno novo assa o dobro de pães sem abrir mão da qualidade.
After: O forno novo assa o dobro de pães, tão bons quanto antes.
Legitimate when: the means are given (`sem parar o serviço, porque a cópia roda à noite`), or the wording is contractual.

### D17. Product making an entrance — strength: medium
`Diga adeus a…`, `Conheça o seu novo…`, `É com grande satisfação que anunciamos`, `Chegou a hora de`, and rows of exclamation marks.
Before: É com grande satisfação que anunciamos o modo noturno! Diga adeus ao cansaço nos olhos. Ele fica em Configurações.
After: O aplicativo agora tem modo noturno, que cansa menos os olhos. Ele fica em Configurações.
Legitimate when: introducing a person, a formal invitation, one warm line in a personal announcement.

### D18. Reaction and moral instead of the fact — strength: weak-alone
`O que mais me surpreendeu foi`, `Fiquei fascinado ao descobrir`; then `A lição?`, `O que isso me ensinou sobre liderança`. Common in LinkedIn posts.
Before: Perdi o último trem e voltei a pé. A lição? Sempre confira o horário.
After: Perdi o último trem e voltei a pé.
Legitimate when: the reaction is the author's own and says something, or the reader came for the advice. When unsure, keep it. Never replace it with an invented gesture.

### E. Formatting

### E1. Dashes in series — strength: weak-alone
Several asides per paragraph, or a dash before each punchline.
Before: O bairro mudou — e mudou rápido — com lojas novas — e aluguel mais caro.
After: O bairro mudou rápido, com lojas novas e aluguel mais caro.
Legitimate when: dialogue, a paired aside, a list item, the author's habit. Thin out, do not ban.

### E2. Bold labels and emoji bullets — strength: weak-alone
Before: ✅ **Praticidade:** peça pelo celular. ✅ **Rapidez:** receba no mesmo dia.
After: Peça pelo celular e receba no mesmo dia.
Legitimate when: documentation, comparisons, or chat and social posts by an author who uses emoji.
Also, bullets that only name virtues (`Gestão eficiente`, `Atendimento personalizado`, `Relatórios avançados`): turn them into sentences about what happens, from facts in the text, or ask.
Also, arrows and dividers as decoration (`→`, `▸`, `│`). Before: → Entrega em 2 dias → Troca grátis After: A entrega leva 2 dias e a troca é grátis. (An arrow in a real sequence, `Menu → Ajustes`, and status marks on a board stay.)

### E3. Title Case — strength: strong
Before: Como Escolher o Melhor Colchão Para Sua Casa
After: Como escolher o melhor colchão para sua casa
Legitimate when: names of works, brands, institutions, laws, events.
Also, common nouns capitalised in the middle of a sentence. Before: A Inteligência Artificial ajuda o setor de Marketing Digital. After: A inteligência artificial ajuda o setor de marketing digital. (A department's name, a course title and terms defined in a contract keep the capital.)

### E4. Imported punctuation — strength: weak-alone
A comma before the last `e/ou` of a simple list; a full stop inside a partial quote.
Before: Leve água, boné, e protetor. O guia chamou a trilha de "moderada."
After: Leve água, boné e protetor. O guia chamou a trilha de "moderada".
Legitimate when: `e` joins clauses with different subjects (`Ela saiu, e o cachorro ficou`), `e… e…` is repeated, or an aside closes before `e`.
Also, semicolons gluing sentence to sentence in ordinary prose. Before: O frio chegou; a loja encheu; os casacos acabaram. After: O frio chegou, a loja encheu e os casacos acabaram. (In legal lists and long enumerations the semicolon is the norm.)

### E5. Headings that echo or say nothing — strength: medium
The first line repeats the heading, three headings in 200 words, or labels that fit any text: `Introdução`, `Visão geral`, `Considerações finais`, `Desafios e perspectivas`.
Before: "Horário", followed by: O horário é um ponto importante. Abrimos às nove.
After: "Horário", followed by: Abrimos às nove.
Legitimate when: academic papers, reports and petitions (`DOS FATOS`, `DO DIREITO`) with prescribed sections, or help pages where each section stands alone.

### E6. Bold scattered through prose — strength: weak-alone
Common nouns in bold with no rule the reader can see.
Before: O plano dá a **cada família** uma lixeira e **coleta grátis** às segundas.
After: O plano dá a cada família uma lixeira e coleta grátis às segundas.
Legitimate when: defined terms, interface labels, warnings, deadlines, or one key phrase per section on a page people scan.

### E7. Text about its own earlier version — strength: weak-alone
Documentation that tells what the thing replaced when the reader wants to know what it does.
Before: Este módulo entrou no lugar do laço antigo. Ele procura cada nome em um índice.
After: Este módulo procura cada nome em um índice.
Legitimate when: changelogs, release notes, migration guides, decision records, or a warning that keeps someone from repeating a mistake.

## Word and phrase list

Tier 1: usually a fault outside its genre. Tier 2: only in clusters.

| Word / phrase | Plainer choice | Tier |
|---|---|---|
| no cenário atual, na era digital, em um mundo cada vez mais | cut | 1 |
| vale ressaltar, cumpre salientar, é importante destacar | cut | 1 |
| vamos mergulhar, sem mais delongas | cut | 1 |
| no final do dia (figurative) | no fim das contas; cut | 1 |
| mudança de jogo, divisor de águas | say what changed | 1 |
| levar ao próximo nível, elevar a outro patamar | melhorar, ampliar | 1 |
| desbloquear / destravar o potencial | aproveitar | 1 |
| navegar pelos desafios | lidar com, enfrentar | 1 |
| marca indelével, legado duradouro, rica tapeçaria | cut or name the parts | 1 |
| em constante evolução | cut | 1 |
| desempenha um papel crucial / fundamental | say what it does | 1 |
| configura-se como, afigura-se | é | 1 |
| insights acionáveis | something you can use | 1 |
| lembrete gentil | lembrete; só lembrando | 1 |
| endereçar (um problema) | tratar, resolver | 1 |
| o que realmente importa é, a verdadeira questão é | cut the frame | 1 |
| outrossim, destarte, nesse diapasão | também, por isso | 1 (legal: keep) |
| a nível de (figurative) | em, quanto a | 1 |
| crucial, fundamental, primordial | importante, necessário; or why | 2 |
| robusto, abrangente, holístico | sólido, completo; or the feature | 2 |
| panorama, ecossistema, jornada, pilar | mercado, situação, processo, base | 2 |
| inovador, disruptivo, revolucionário | what is new | 2 |
| vibrante, deslumbrante, imperdível | the concrete detail | 2 |
| alavancar, potencializar (PT: potenciar), impulsionar | usar, aumentar, melhorar | 2 |
| fomentar, viabilizar, otimizar | apoiar, permitir, melhorar + object | 2 |
| ressaltar, evidenciar, sublinhar | dizer, mostrar | 2 |
| sinergia, nuances, multifacetado, intrincado | cut or specify | 2 |
| entregar / gerar valor | name the result | 2 |
| utilizar, efetuar, possuir | usar, fazer, ter | 2 |
| no âmbito de, no que diz respeito a | em, sobre, quanto a | 2 |
| com o intuito de, no sentido de | para | 2 |
| devido ao fato de que (PT: ao facto de) | porque | 2 |
| além disso, ademais, adicionalmente | e, também; or nothing | 2 |
| nesse sentido, dessa forma, diante disso | por isso, então; or nothing | 2 |
| em suma, em resumo, em última análise | cut | 2 |
| seja você X ou Y | pick the reader | 2 |
| faz-se necessário | é preciso | 2 |
| mudança de paradigma, ponto de inflexão | say what changed | 1 |
| é um testemunho de, prova viva de | mostra; or cut | 1 |
| neste momento atual, no presente momento | agora, hoje; or cut | 1 |
| tem / possui a capacidade de | pode, consegue; or the verb | 1 |
| profundamente enraizado, encravado em, no coração de (figurative) | give the place or the origin | 1 |
| catalisador, orquestrar, pedra angular | causa, coordenar, base | 2 |
| desvendar, desmistificar, elucidar | explicar, mostrar | 2 |
| dinâmico, escalável, estratégico, poderoso | name the feature or the limit | 2 |
| meticuloso, renomado, notável, fascinante | cut, or say why | 2 |
| significativo, expressivo (no figure) | ask how much; keep the hedge | 2 |
| exponencial (figurative) | rápido; or the figure | 2 |
| empoderar, capacitar | dar meios para, treinar | 2 |
| aprendizados | lições, o que aprendemos | 2 |
| soluções (vague) | name the thing: site, app, serviço | 2 |
| sob a ótica de, à luz de, em termos de | para, com base em, quanto a | 2 |
| em virtude de, tendo em vista que, haja vista que | por causa de, porque, já que | 2 |
| com vistas a, com o fito de | para | 2 |
| dito isto, posto isto, não à toa | mas, por isso; or nothing | 2 |
| aquando de (PT) | quando, em | 2 |
| pleitear, ensejar, auferir, dirimir, aferir | pedir, causar, receber, resolver, medir | 2 (legal: keep) |
| em consonância com, via de regra | de acordo com, em geral | 2 |

## Typography and orthography

- **Quotation marks.** BR: “ ”, with ‘ ’ inside. PT: « », then “ ”, then ‘ ’; “ ” alone is also widespread. Straight quotes are normal on the web, curly ones are correct and no tell. Keep the document's choice.
- **Full stop and quotes.** Outside when only part of the sentence is quoted; inside when the whole sentence is. After a colon usage varies: leave it.
- **Travessão.** Opens a line of dialogue and sets off asides in spaced pairs. Both `—` and spaced `–` are in use, official Brazilian manuals included. Not `-` or `--`.
- **No space before** `: ; ? !`. Percent: BR `20%`. PT varies: `20 %` in EU and standards style, `20%` in most public and web copy.
- **Decimal comma** in both. Thousands: BR point (`12.357`). PT standard: a non-breaking space and no separator in four digits (`12 357`, `2500`), though a point is common in general copy. Years take none. Do not touch versions, IPs or code.
- **Large numbers.** BR: `1,5 milhão` (singular below two), `2,3 bilhões`. PT: 10⁹ = `mil milhões`, 10¹² = `bilião`. Convert with the variety and double-check.
- **Currency.** BR `R$ 1.500,00`, `US$ 20`: symbol first, spaced. PT: usually after, spaced (`1500 €`), or `1500 euros` in running text; keep a house style that puts it first.
- **Dates.** `25 de dezembro de 2026`, `25/12/2026`, day first. BR writes `1º de janeiro`; PT `1 de janeiro`.
- **Time.** 24-hour. BR `14h30`, `9h`, no space. PT `14h30` or `14:30`. No `am/pm`.
- **Ordinals.** BR `1º`, `2ª`; PT with a point: `1.º`, `n.º`. Never the degree sign or `1st`.
- **Lower case** for months, weekdays, seasons, languages, nationalities. The scan looks for capitalised months in BR only; in PT they often belong to the older spelling (see below), so check by reading.
- **Porquês.** BR: `por que` in direct and indirect questions, `por quê` at the end of the clause, `porque` for because, `o porquê` as a noun. PT: the interrogative adverb is one word (`Porque não vens?`, `Porquê?`), but `por que razão` stays two. Do not split the PT form.
- **1990 spelling agreement.** Accepts double spellings: `fato/facto`, `recepção/receção`, `econômico/económico`. No trema; `ideia`, `voo`; no hyphen in `fim de semana`, `dia a dia`. A PT text in the older spelling (`acção`, `óptimo`, `Janeiro`) usually reflects the author's choice: keep it consistent, do not modernise.

## Register notes

### Brazilian (default)

- **Address.** `Você` is neutral, B2B included. `O senhor / a senhora` for age, courts, high formality. `Tu` is regional, often with third-person verbs: voice, not error.
- `Te` with `você` (`você sabe que eu te aviso`) is ordinary informal BR.
- **`A gente`** (third-person singular) suits conversational copy; `nós` or a bare verb suits formal text. `A gente` with `nosso` is fine.
- **Existential `ter`** (`tem muita gente`) is right in speech-like text, `há` in formal text.
- **Future.** `Vou enviar` is everyday; `enviarei` sounds stiff in chat and right in a contract.
- Keep `pra`, `tá`, `né`, `uai`, `oxe`, `tchê`, `mano`, diminutives and digressions where the author wrote them. Never sprinkle them in.
- **Plain language** is a legal duty for text that public bodies address to citizens (Lei 15.263/2025): direct order, short sentences, one idea per paragraph, common words, technical terms explained, the active voice, no nouns in place of verbs, no foreign words outside current use. Repeat the noun when a pronoun could point to two things, turn a long aside into its own sentence, put required documents or steps in a list, and prefer `se for preciso` to `caso haja necessidade`. There it overrides A6 and A7. Never drop a condition or a `pode` to get there.

- **Work chat and status notes.** The answer, the request or the blockage goes first; steps in a numbered list. `Conforme alinhado` and `dando seguimento` add nothing. An unknown status or date is written as unknown.
- **Interface and error messages.** Cause and way out, no `Ops!` or `Infelizmente` unless that is the product's voice. Imperative buttons (`Salvar`, `Enviar`).
- **Law.** Section headings in capitals, numbered requests, articles and rulings with number and date are the form of the genre. Trim only empty frames such as `cumpre salientar`.
- **Press.** Direct order, attribution kept, no evaluative adjectives added.

### European (PT)

- **Progressive**: `estamos a testar`. Gerund clauses are still grammatical, and the south and the islands use the gerund progressive in speech: keep it in dialogue.
- **Clitics**: after the verb by default (`Envio-te amanhã`, `Chama-se Rita`). Before it after negation, in subordinate clauses, after question words, after `ninguém`, `tudo`, `alguém`, and after adverbs such as `já`, `também`, `só`, `ainda`, `sempre`, `talvez`: `Não te envio`, `Já se foi embora`. Do not "Europeanise" to `não envio-te`: wrong in both varieties. A pause cancels the pull (`Depois, enviou-me a fatura`). Mesoclisis (`dir-lhe-ei`) is formal, not an error.
- **Address**: `tu` with second-person verbs, or third person with no pronoun (`Pretende marcar uma reunião?`). Spelled-out `você` strikes many readers as impolite: drop the pronoun, keep the verb. Do not mix `tu` and third person for one reader.
- **Articles** before possessives (`a minha equipa`) and first names (`o Rui`) are the norm.
- **-ámos**: `testámos` (past) against `testamos` (present). The accent is optional in the spelling agreement but usual in PT; BR writes only `testamos`.
- Funding and institutional vocabulary (`dinamizar`, `de forma transversal`, `no âmbito do projeto`) mirrors official forms. Leave it there.

### BR ↔ PT pairs most often mixed

For consistency within the chosen variety, never a blind find-and-replace. Words marked * have another valid meaning in the other variety.

| BR | PT | BR | PT |
|---|---|---|---|
| usuário | utilizador | tela* | ecrã |
| time*, equipe | equipa | celular* | telemóvel |
| arquivo* (file) | ficheiro | cadastro, registro | registo |
| gerenciar | gerir | planejamento | planeamento |
| aplicativo | aplicação, app | mídia | media, meios |
| ônibus | autocarro | trem* | comboio* |
| fato* | facto | contato | contacto |
| recepção | receção | controle | controlo |
| econômico, gênero | económico, género | esporte | desporto |
| banheiro* | casa de banho | café da manhã | pequeno-almoço |
| baixar (file) | descarregar | salvar (file) | guardar |
| bilhão | mil milhões | endereço* (postal) | morada |
| caminhão | camião | engajamento | envolvimento, *engagement* |
| geladeira | frigorífico | açougue | talho |
| suco | sumo | aposentadoria | reforma* |

`Exceção`, `projeto`, `objeto`, `ação` are the same in both.

## Frozen words

Count these before and after; a lost one can change the claim.

- **Negation:** não, nem, nunca, jamais, ninguém, nenhum, nenhuma, sem
- **Hedges:** talvez, pode, podem, poderá, poderia, poderiam, provavelmente, possivelmente, aparentemente, parece, parecem, cerca de, aproximadamente, quase, em geral, costuma, costumam
- **Limits and conditions:** até, no máximo, no mínimo, pelo menos, ao menos, apenas, só, somente, mais de, menos de, exceto, salvo, desde que, a menos que, a não ser que, a partir de

Removing "não é apenas X" lowers the negation and limit counts without changing the meaning; `freeze.py` will still warn.

## Do not over-correct

- **The Brazilian gerund** (`estamos testando`, `saiu correndo`) is not a finding. Only the abstract tail and `vou estar -ndo` are.
- **Ordinary connectives** (`portanto`, `assim`, `no entanto`, `já que`) stay. Stripping them leaves choppy, translated-sounding prose.
- **`Bem como`, `sendo que`, `através de`, `onde`** are used by many educated writers. Tidy one that blurs the sentence; do not hunt them.
- **Naturalised phrases** stay: `quando se trata de`, `fazer sentido`, `dar uma olhada`, `tecnologia de ponta`.
- **Sentence length.** Portuguese tolerates longer sentences than English. Do not chop.
- **The travessão, the semicolon and curly quotes** are correct Portuguese punctuation.
- **BR clitics** (`Me avisa`, `te mando`) are right in informal text; PT enclisis is right in PT. Never move one towards the other.
- **Contractions and particles** (`pra`, `tá`, `né`): neither expand them nor add them.
- **The exact word stays.** Do not trade the author's precise term, brand, acronym or odd image for a safe general one (`o ORM` → `a ferramenta`): that is how a text loses its content while getting smoother.
- **Everyday Brazilian syntax** (`chegar em casa`, `assistir o jogo`, `tem gente que`) stays in informal text; correct it only where formal standard is expected.
- **The person stays.** Mixed feelings, self-corrections, asides, dated jokes and self-mockery belong to the author.
- **One formula for another.** Dashes turned into semicolons, `não só X, mas Y` into `mais do que X, Y`, a cut maxim into a soberer maxim: no gain.
