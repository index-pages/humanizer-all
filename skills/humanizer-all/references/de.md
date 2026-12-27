# German (de)

Norms checked against Duden-style references and official German and Swiss style guides. Scan rules tested on about 480,000 words of human-written text.

Germany is the default; Austria (AT) and Switzerland with Liechtenstein (CH) are
noted where they differ. Settle the variety before editing: `ß` or `ss`, `„“` or
`«»`, *Januar* or *Jänner*, EUR or CHF.

## What is specific to this language

- **The giveaway is English sentence planning, not wrong grammar.** Subject first, verb right after it, everything heavy to the right. German puts known information in the first slot of the sentence (Vorfeld) and new information late, before the closing verb.
- **Direct copies of English structure**: a comma after an opening phrase, *in 2024*, *ermöglicht es Ihnen, … zu*, open compounds (*KI Strategie*), capitals in headings, `„` closed with `”`.
- **Upgraded verbs**: *fungiert als, verfügt über, stellt … dar* where *ist* and *hat* do the job.
- **Two bureaucratic layers.** Noun style is native to German offices, law and science. On a landing page it is a register error; in a contract it is correct.
- **du or Sie is a decision.** Drafts drift between the two, most often in buttons and imperatives.
- **Home-grown ad formulas** that have no English original: *Genau hier kommt X ins Spiel, punktet mit, lässt keine Wünsche offen, – ganz ohne …*.
- **Long sentences and the passive are fine.** A well-built 35-word sentence is no defect. The passive is a problem only when it hides an actor the reader needs.

## Patterns

### A. Leftovers and evidence

### de-1. Chat residue — strong
Service phrases, model self-reference, citation tokens, tracking parameters.
Before: Gerne! Hier ist Ihr überarbeiteter Text: Der Kurs beginnt am Montag. Ich hoffe, das hilft!
After: Der Kurs beginnt am Montag.
Legitimate when: a real reply to a person.
Also the reasoning trail and refusals: *Gehen wir das Schritt für Schritt durch, Soweit mir bekannt ist*. Before: Gehen wir das Schritt für Schritt durch: Die Miete beträgt 900 Euro.
After: Die Miete beträgt 900 Euro.

### de-2. Unfilled placeholder — strong
Leave the slot as it is and ask the user for the item. Never guess.
Before: Ihr Ansprechpartner ist [Name einfügen].
After: (unchanged; the missing name goes into the questions to the user)
Legitimate when: the document is a template.

### de-3. Authority without a source — medium
*Studien belegen, Experten sind sich einig.* Cut the drum roll, keep the attribution, and ask which source is meant. Dropping the attribution would turn the claim into the author's own.
Before: Zahlreiche renommierte Studien belegen eindrucksvoll, dass kurze Formulare öfter ausgefüllt werden.
After: Studien zufolge werden kurze Formulare öfter ausgefüllt. (ask: which studies?)
Legitimate when: the source follows in the paragraph or a footnote.

### de-4. Gap filled with speculation — medium
Where the material is silent, the text supplies motives or background: *dürfte geprägt haben, hält sich bewusst bedeckt*.
Before: Über die Gründerin ist wenig bekannt; ihre Kindheit auf dem Land dürfte sie jedoch tief geprägt haben.
After: Über die Gründerin ist wenig bekannt. Aufgewachsen ist sie auf dem Land.
Legitimate when: the inference is argued from facts in the text. Then it is a claim with a hedge: keep both.

### de-46. Invented first-hand experience — strong
An anecdote or a claim of practice added to sound personal, often by an earlier "humanising" edit. A story that would fit any other article unchanged is the usual sign. Do not write a new one; ask whether it happened.
Before: Neulich erzählte mir eine Kundin genau davon. Wer zwei Kalender führt, vergisst leicht einen Termin.
After: Wer zwei Kalender führt, vergisst leicht einen Termin. (ask: is the customer real? If so, the sentence stays.)
Legitimate when: the author supplied the story, or the text is a signed personal piece.

### de-47. Reference that does not hold up — strong
A study missing from the text's own source list, a future date, a search-result link used as a source, a quotation with no origin. Report it; do not repair, replace or silently delete it.
Before: Der Umsatz stieg um 12 % (Brandt 2021). [In the source list there is no Brandt.]
After: (unchanged, with a question to the user: which source is meant?)
Legitimate when: never your call. Say a source does not support a claim only if you have read it.

### B. Vocabulary

### de-5. Buzzword cluster — medium
*ganzheitlich, nahtlos, innovativ, maßgeschneidert, vielschichtig, beleuchten.* One means nothing; three in a short text say nothing. Keep the facts between them.
Before: Unser ganzheitliches, maßgeschneidertes Konzept umfasst Netzwerk, Telefonie und Support.
After: Unser Konzept umfasst Netzwerk, Telefonie und Support.
Legitimate when: literal or technical: *nahtloses Rohr, robuste Schätzer, dynamisches Routing*.

### de-6. Inflated significance — medium
*spielt eine entscheidende Rolle, Meilenstein, Paradigmenwechsel, auf das nächste Level heben.* State the effect.
Before: Die neue Dämmung spielt eine entscheidende Rolle: Sie senkte den Verbrauch um ein Fünftel.
After: Die neue Dämmung senkte den Verbrauch um ein Fünftel.
Legitimate when: the text goes on to show why; *Meilenstein* in a project plan. *Eine Rolle spielen* by itself is plain German.
Also a virtue read into a plain fact: *spiegelt … wider, zeugt von, steht für das Engagement*. Before: Die lange Garantie spiegelt unser Engagement für Qualität wider: Sie gilt zehn Jahre.
After: Die Garantie gilt zehn Jahre.

### de-7. Brochure adjectives — medium
*atemberaubend, einzigartig, faszinierend, malerisch, unvergesslich.*
Before: Das Hotel besticht durch seine atemberaubende Lage am Hang mit Blick auf den See.
After: Das Hotel liegt am Hang, mit Blick auf den See.
Legitimate when: a personal review, or a slogan the client owns.

### de-8. Avoiding *ist* and *hat* — medium
*fungiert als, stellt … dar, verfügt über, zeichnet sich durch … aus*, one after another.
Before: Der Raum fungiert als Lager und verfügt über zwei Fenster.
After: Der Raum dient als Lager und hat zwei Fenster.
Legitimate when: a single case; formal or legal prose. *Dient als* for a real function is ordinary.
Also plain verbs dressed up, all through a plain text: *verfassen, versterben, erwerben, beinhalten* for *schreiben, sterben, kaufen, enthalten*. Before: Sie verfasste drei Romane, erwarb ein Haus in Husum und verstarb 1998.
After: Sie schrieb drei Romane, kaufte ein Haus in Husum und starb 1998. (Right as it stands in an obituary or an official text.)

### de-9. Umbrella nouns — medium
*Maßnahmen, Aspekte, Lösungen, Faktoren, Herausforderungen* standing in for the thing itself.
Before: Die Schule ergriff verschiedene Maßnahmen: Sie verlegte die Pause und sperrte den Parkplatz.
After: Die Schule verlegte die Pause und sperrte den Parkplatz.
Legitimate when: the noun counts a real list (*drei Maßnahmen: …*) or is a defined category. If the detail is missing, ask.

### de-48. Filler phrases — medium
Several words for one: *aufgrund der Tatsache, dass* (weil), *zum jetzigen Zeitpunkt* (jetzt), *es besteht die Möglichkeit, zu* (können), *im Laufe der Zeit*, *in vielerlei Hinsicht*, *grundsätzlich* as a warm-up.
Before: Aufgrund der Tatsache, dass die Pumpe ausfiel, ist das Bad zum jetzigen Zeitpunkt geschlossen.
After: Weil die Pumpe ausfiel, ist das Bad derzeit geschlossen.
Legitimate when: legal and administrative wording; *grundsätzlich* meaning "as a rule, with exceptions".

### de-49. Empty intensifiers and sincerity — medium
*wirklich, absolut, echt, extrem, unglaublich; ehrlich gesagt, seien wir ehrlich, die unbequeme Wahrheit*. They vouch for a sentence that should stand alone.
Before: Seien wir ehrlich: Das neue Schloss ist wirklich leiser und spart echte Zeit.
After: Das neue Schloss ist leiser und spart Zeit.
Legitimate when: the word contrasts with something (*echtes Leder*), or a real admission follows (*Ehrlich gesagt habe ich den Termin vergessen*).

### de-50. Overstretched metaphors — weak-alone
*Das Argument trägt, der Satz trägt den Text, eine tragende Idee, ein Hebel, Reibung, das Fundament, ein Baustein*, and new compounds the text never explains. The reader has to guess the literal meaning. Repair each by its own sense; one replacement everywhere is the next tic.
Before: Die Befragung trägt die These, und die Fallzahl trägt auch.
After: Die Befragung stützt die These, und die Fallzahl reicht aus.
Legitimate when: fixed phrases (*Kosten, Verantwortung, Früchte tragen*); a single *das Argument trägt nicht*; an image the author develops.

### de-51. Abstract noun as decision-maker — weak-alone
*Die Strategie entschied, die Kennzahl erzwang, die Kultur duldet nicht.* It matters when the reader needs to know who decided and the text says so elsewhere.
Before: Der Vorstand tagte zwei Tage. Am Ende entschied die Strategie gegen den Standort Kiel.
After: Der Vorstand tagte zwei Tage und entschied sich am Ende gegen den Standort Kiel.
Legitimate when: ordinary metonymy (*die Studie zeigt, das Gesetz verlangt, das Gericht entschied*). No actor in the text: ask, do not supply *wir*.

### de-10. Rotating names for one thing — medium
*die Studie, die Untersuchung, die Analyse; Köln, die Domstadt.* The reader has to check whether something new is meant. German schools teach this variation, so people do it too.
Before: Der Verein sucht Trainer. Der Klub zahlt 20 Euro pro Stunde. Die Organisation bildet auch aus.
After: Der Verein sucht Trainer. Er zahlt 20 Euro pro Stunde und bildet auch aus.
Legitimate when: the second name adds information; sports reporting, where it is house style.

### de-11. Review and shop formulas — medium
*punktet mit, überzeugt durch, lässt keine Wünsche offen, das Herzstück, rundet das Angebot ab.* Copywriters use them; the fault is the pile-up.
Before: Der Mixer punktet mit einem Motor, der auch gefrorene Beeren schafft, und lässt keine Wünsche offen.
After: Der Motor des Mixers schafft auch gefrorene Beeren.
Legitimate when: one per article.

### de-52. Prestige and self-certified quality — medium
*höchste Standards, sorgfältig recherchiert, führend, bekannt aus Presse und Fernsehen*: rank and praise stand in for what was done.
Before: Unsere Werkstatt arbeitet nach höchsten Standards. Jedes Rad prüfen zwei Mechaniker.
After: In unserer Werkstatt prüfen zwei Mechaniker jedes Rad.
Legitimate when: a named norm or test follows (*nach ISO 9001 zertifiziert*); press pages and biographies. Named outlets and awards are facts: ask before thinning the list.

### C. Syntax and calques

### de-12. Comma after a fronted phrase — strong
German never separates an opening adverbial from its verb.
Before: Nach der Umstellung, sank der Verbrauch. Zudem, ist die Wartung einfacher.
After: Nach der Umstellung sank der Verbrauch. Zudem ist die Wartung einfacher.
Legitimate when: a clause or infinitive group comes first (*Um Strom zu sparen, schalten wir …*), or a comment stands outside the sentence (*Ehrlich gesagt, das …*).

### de-13. *ermöglicht es Ihnen, … zu* — strong
The default rendering of "allows you to".
Before: Die App ermöglicht es Ihnen, Belege zu scannen.
After: Mit der App können Sie Belege scannen.
Legitimate when: an obstacle is really removed (*Das Stipendium ermöglichte ihr das Studium*).

### de-14. *in 2024* — strong
Standard German uses the bare year or *im Jahr*.
Before: Das Werk wurde in 2019 eröffnet.
After: Das Werk wurde 2019 eröffnet.
Legitimate when: dense tables and internal financial reporting, where it is common. If bare years next to other figures get confusing, use *im Jahr*.

### de-15. Literal English idioms — medium
English phrases rebuilt word for word; see the calque table.
Before: Am Ende des Tages müssen wir diese Herausforderung navigieren.
After: Letztlich müssen wir dieses Problem lösen.
Legitimate when: quoted or spoken-style text. *Sinn machen* is established; change it only in formal prose.

### de-16. False friends — strong
A change of meaning in any register. *eventuell* = possibly, not "eventually"; *aktuell* = current, not "actually"; *kritisch* is rarely "crucial"; *konsequent* is not always "consistent"; *sensibel* = sensitive, not "sensible"; *dezidiert* = firm, not "dedicated"; English *billion* = *Milliarde*.
Before: Sicherungen sind eine kritische Komponente. (source: "a crucial component")
After: Sicherungen sind eine unverzichtbare Komponente.
Legitimate when: fixed terms such as *kritische Infrastruktur, kritischer Fehler*. Never change a number without the source: flag it.

### de-17. Broken compounds — strong
One word, or hyphens all the way through.
Before: Unsere KI Strategie für Social Media Kampagnen
After: Unsere KI-Strategie für Social-Media-Kampagnen
Legitimate when: registered names and brand spellings.

### de-18. Participle tail — strong
The English "-ing" ending. In German it is literary or wrong.
Before: Die Firma stellte um, Kosten senkend und Abläufe vereinfachend.
After: Die Firma stellte um. Das senkte die Kosten und vereinfachte die Abläufe.
Legitimate when: attributive (*die steigenden Kosten*); literary prose.

### de-19. Pseudo-analysis tail — medium
*…, was die Bedeutung von X unterstreicht; … und zeigt damit, wie wichtig X ist.* Remove it; if nothing is lost, leave it out.
Before: Der Verein gewann 40 Mitglieder, was seine Beliebtheit unterstreicht.
After: Der Verein gewann 40 Mitglieder.
Legitimate when: the clause adds a fact (*…, was die Halle an ihre Grenze brachte*).

### de-20. Noun chains — medium
Put the action back into a verb. Name the actor only if the text does; otherwise a plain passive is fine.
Before: Nach Durchführung der Prüfung des Antrags durch unser Team erfolgt die Zusendung des Bescheids.
After: Sobald unser Team den Antrag geprüft hat, wird der Bescheid verschickt.
Legitimate when: law, administration, science, headings, fixed terms.

### de-21. Stretched verb phrases — medium
*eine Auswahl treffen, in der Lage sein, zur Verfügung stellen* where one verb is enough.
Before: Sie sind in der Lage, eine Auswahl zu treffen.
After: Sie können auswählen.
Legitimate when: the phrase means something else (*in Frage stellen* is not *fragen*) or is a legal term.

### de-22. *Wenn es um … geht* as an opener — medium
"When it comes to …" for any topic.
Before: Wenn es um Reifen geht, ist der Luftdruck wichtig.
After: Bei Reifen ist der Luftdruck wichtig.
Legitimate when: it states a real condition (*Wenn es um Geld geht, wird er still*).

### de-23. Subject-first monotony — medium
Sentence after sentence opens with the subject. Move time, place, condition or the known element to the front, so that it links back. No random shuffling.
Before: Wir liefern dienstags. Wir liefern im Norden auch freitags. Wir berechnen dafür nichts.
After: Wir liefern dienstags, im Norden auch freitags. Dafür berechnen wir nichts.
Legitimate when: instructions, specifications. Most human sentences are subject-first too.

### de-53. Verb bracket avoided — weak-alone
German holds the sentence open until the closing verb. Text planned in English closes it early and hangs the rest on the end.
Before: Wir haben gesprochen mit dem Vermieter über die Heizung.
After: Wir haben mit dem Vermieter über die Heizung gesprochen.
Legitimate when: a long phrase or a clause is moved out so that the verb does not come too late, or in speech. Good prose does this often.
Also the English relative clause. Before: Das Werk, welches gegründet wurde in Trier, baut Pumpen.
After: Das Werk, das in Trier gegründet wurde, baut Pumpen. (*Welcher* alone is only stiff; it is useful to avoid *die, die*.)

### de-54. Padding with *werden* and *kann dabei helfen* — weak-alone
Announced futures (*werden wir uns ansehen*) where German uses the present, and *kann dazu beitragen, … zu* on every benefit. Thin out the wording; the possibility itself stays.
Before: Im nächsten Teil werden wir uns die Kosten ansehen. Eine Dämmung kann dabei helfen, sie zu senken.
After: Im nächsten Teil geht es um die Kosten. Eine Dämmung kann sie senken.
Legitimate when: a real forecast or promise; a contribution among several causes (*trägt dazu bei*), which must not become the only cause.

### de-55. Hidden actor and dropped subject — weak-alone
*Es wurde entschieden, es wird empfohlen* just where the reader wants to know who; clipped *Keine Konfiguration nötig.*
Before: Uns ist ein Fehler unterlaufen: Ihre Karte wurde von uns zweimal belastet. Es wird empfohlen, die Abrechnung zu prüfen.
After: Uns ist ein Fehler unterlaufen: Wir haben Ihre Karte zweimal belastet. Bitte prüfen Sie die Abrechnung.
Legitimate when: the actor is unknown, obvious or unimportant; science, law, interface labels, changelogs.

### D. Rhetoric

### de-24. Pasted-on closeness — weak-alone
Emoji, *Hey, Hand aufs Herz, Spoiler:* on top of office prose, or *Kurz vorab* and *lg* around a formal report.
Before: Hey! 👋 Hand aufs Herz: Die Aktualisierung der Preisliste ist zum 1. März erfolgt.
After: Hallo zusammen, die Preisliste wurde zum 1. März aktualisiert.
Legitimate when: the author writes like that throughout.

### de-56. Praise and recap of the reader — medium
*Gute Frage! Sie haben völlig recht. Sie möchten also wissen, ob …* before the answer.
Before: Das ist eine spannende Frage, die viele beschäftigt! Ab 40 Euro liefern wir kostenlos.
After: Ab 40 Euro liefern wir kostenlos.
Legitimate when: the agreement carries information (*Da haben Sie recht, der Termin überschneidet sich*), or a complaint needs one specific sentence of acknowledgement.

### de-25. Unasked diagnosis of the reader — medium
*Du bist nicht zu empfindlich. Deine Gefühle sind berechtigt.* The text claims to know the reader's inner life.
Before: Du bist nicht faul. Dir hat nur nie jemand gezeigt, wie eine Steuererklärung geht.
After: Vielleicht hat dir nie jemand gezeigt, wie eine Steuererklärung geht.
Legitimate when: counselling, or the reader named the feeling first.

### de-26. *nicht nur …, sondern auch* and staged negation — medium
Also *Kein X. Kein Y. Nur Z.* and *Es geht nicht um X, es geht um Y.* The denied half is something nobody claimed. The correlative itself is normal German: act on repetition or an empty contrast.
Before: Der Laden ist nicht nur eine Bäckerei, sondern auch ein Treffpunkt.
After: Der Laden ist Bäckerei und Treffpunkt.
Legitimate when: it corrects a real error (*nicht am Montag, sondern am Dienstag*) or the second half surprises.
Also the mirrored pair, the relabelled problem and the clipped tail: *X ist das eine, Y das andere; kein X-Problem, sondern ein Y-Problem; …, kein Raten.* Before: Die Adresse kommt aus dem Kundenkonto, kein Abtippen, kein Raten.
After: Die Adresse kommt aus dem Kundenkonto, Sie müssen sie nicht abtippen.

### de-57. Comparison instead of description — medium
*weniger X als vielmehr Y, eher X als Y, fühlt sich mehr nach X als nach Y an, mehr Lager als Laden.* The frame sounds nuanced and leaves open what is meant.
Before: Der Laden ist weniger ein Geschäft als vielmehr ein Wohnzimmer. Es gibt Sofas und Kaffee.
After: Im Laden gibt es Sofas und Kaffee.
Legitimate when: the comparison can be checked (*eher 40 als 30 Gäste*), or corrects a real misreading. *Eher* can also be a hedge: then keep it.

### de-27. Announcing instead of saying — strong
*Es ist wichtig zu beachten, dass; In diesem Artikel erfahren Sie; Schauen wir uns … an; Tauchen wir ein.*
Before: Es ist wichtig zu beachten, dass das Büro freitags geschlossen ist.
After: Freitags ist das Büro geschlossen.
Legitimate when: *Bitte beachten Sie* before a real warning; spoken scripts. *Es ist wichtig, dass …* with a real demand is ordinary.

### de-58. Announcing cleft and stock reaction — weak-alone
*Was auffiel, war …; Was mich am meisten überrascht hat: …* One point after another gets a drum roll.
Before: Was auffiel, war der Lärm. Was fehlte, war ein Aufzug.
After: Der Lärm fiel auf. Ein Aufzug fehlte.
Legitimate when: one cleft for real contrast, or an answer to a question just asked. A reaction that says what the author had expected is content.

### de-59. Reveal labels and stamped importance — medium
*Die gute Nachricht: … Der Clou: … Das Entscheidende: …* in front of a plain fact; *Und genau das ist der Punkt, Das macht den Unterschied, Das ändert alles* behind it.
Before: Die gute Nachricht: Der Antrag geht auch online. Und genau das macht den Unterschied.
After: Der Antrag geht auch online.
Legitimate when: one label where the ranking is the author's opinion (*Das Beste daran*), or the reason follows (*wichtig, weil der Nachttarif niedriger ist*). Then lead with the reason.

### de-60. Insider framing — strong
*Was Ihnen niemand sagt, Was die meisten übersehen, das bestgehütete Geheimnis*, usually before something well known.
Before: Was die meisten übersehen: Hefeteig geht in einer kalten Küche langsamer auf.
After: Hefeteig geht in einer kalten Küche langsamer auf.
Legitimate when: the text shows that people do get it wrong (a survey, a common error it then explains).

### de-28. Zeitgeist opener — strong
*In der heutigen schnelllebigen Welt, Im Zeitalter der Digitalisierung.* Delete the phrase, keep the claim.
Before: In der heutigen digitalen Welt braucht jeder Betrieb eine Website. Viele haben nur ein Facebook-Profil.
After: Jeder Betrieb braucht eine Website. Viele haben nur ein Facebook-Profil.
Legitimate when: a dated, specific comparison follows.
Also the history of mankind and the invitation to imagine: *Seit jeher suchen Menschen, Schon die alten Römer, Haben Sie sich jemals gefragt*. Before: Seit jeher suchen Menschen nach Wegen, Lebensmittel haltbar zu machen. Zum Einkochen brauchen Sie Gläser mit Gummiring.
After: Zum Einkochen brauchen Sie Gläser mit Gummiring.

### de-29. *Genau hier kommt X ins Spiel* — strong
The stock bridge from problem to product.
Before: Belege gehen verloren. Genau hier kommt BelegBox ins Spiel: Die App speichert sie als Foto.
After: Belege gehen verloren. BelegBox speichert sie als Foto.
Legitimate when: *ins Spiel kommen* in mid-argument.

### de-61. Staged product entrance — medium
*Entdecken Sie, Lernen Sie … kennen, Sagen Sie Tschüss zu, Wir freuen uns, Ihnen … vorstellen zu dürfen*, then stacked calls to action (*Überzeugen Sie sich selbst, Starten Sie noch heute, Tausende zufriedene Kunden*).
Before: Wir freuen uns sehr, Ihnen unsere neue Funktion vorstellen zu dürfen! Entdecken Sie die Warteliste, die freie Termine automatisch vergibt.
After: Neu ist eine Warteliste, die freie Termine automatisch vergibt.
Legitimate when: one warm line in a real announcement; one call to action, which the page needs. Customer counts are claims: keep them.

### de-30. Staged question and answer — medium
*Das Ergebnis? Mehr Zeit. / Klingt kompliziert? Ist es nicht.*
Before: Und das Beste daran? Die Lieferung ist kostenlos.
After: Die Lieferung ist kostenlos.
Legitimate when: FAQ, interview, or a question the text seriously works through.
Also the question as a bridge: *Aber was bedeutet das konkret? Warum ist das wichtig?* Before: Doch was heißt das für Mieter? Die Miete ist künftig am 5. fällig.
After: Für Mieter heißt das: Die Miete ist künftig am 5. fällig.

### de-31. Fake depth — medium
*Im Kern geht es um, Die eigentliche Frage ist, Vertrauen ist die Währung der …*
Before: Vertrauen ist die Währung guter Nachbarschaft. Man gibt einander den Hausschlüssel.
After: Gute Nachbarn vertrauen einander den Hausschlüssel an.
Legitimate when: an essay in which the reframing changes the argument.
Also the follow-up that promises precision and repeats the claim in softer words (*Genauer gesagt, Fairerweise muss man sagen*). Before: Der Umzug lief gut. Genauer gesagt lief er in vielerlei Hinsicht gut.
After: Der Umzug lief gut. (Keep it when a number, condition or exception follows: *Genauer gesagt kamen 12 von 15 Kisten an.*)

### de-32. Everyone is meant — medium
*vom Einsteiger bis zum Profi, Egal, ob Sie X oder Y sind.* It selects nobody.
Before: Egal, ob Einsteiger oder Profi: Mit 140 Gramm liegt das Messer gut in der Hand.
After: Mit 140 Gramm liegt das Messer gut in der Hand.
Legitimate when: a true scale (*von 2 bis 40 Personen*), or two groups the text then treats separately.
Also a span with nothing between its ends: *von der Beratung bis zur Umsetzung, von Tradition bis Moderne*. Before: Das Museum zeigt alles von antiker Keramik bis zu modernen Fahrrädern.
After: Das Museum zeigt unter anderem antike Keramik und moderne Fahrräder.

### de-33. Challenges and outlook — medium
*Trotz dieser Erfolge steht X vor Herausforderungen*, then an empty future.
Before: Trotz seines Wachstums steht der Verein vor Herausforderungen: Ihm fehlen Trainer. Die Zukunft bleibt spannend.
After: Der Verein wächst, aber ihm fehlen Trainer.
Legitimate when: problems and plans are named and dated.
Also the forecast nobody can check: *Die Weichen sind gestellt, wird die Branche nachhaltig prägen, Spannende Zeiten stehen bevor.* Before: Mit der neuen Halle sind die Weichen für eine erfolgreiche Zukunft gestellt. Sie öffnet im Mai.
After: Die neue Halle öffnet im Mai.

### de-34. Stacked hedges — medium
Keep one hedge that matches the evidence, never zero.
Before: Das könnte unter Umständen eventuell am Kabel liegen.
After: Das könnte am Kabel liegen.
Legitimate when: two hedges cover two different doubts. The reverse fault, *zweifellos* or *garantiert* without support, needs a question to the user.
Also conditions in a row in a conclusion. Before: Falls die Zahlen stimmen und sofern man dieser Lesart folgt, könnte die Maßnahme gewirkt haben, wenn auch nur teilweise.
After: Wenn die Zahlen und diese Lesart stimmen, könnte die Maßnahme teilweise gewirkt haben. (Every condition survives; only the pile goes.)

### de-62. Answer put off — medium
*Das hängt von verschiedenen Faktoren ab, Eine pauschale Antwort gibt es nicht, Es gibt Vor- und Nachteile, einerseits … andererseits* before an answer the text does have; in a reply, the whole history first and the decision last.
Before: Welcher Mulch passt, hängt von verschiedenen Faktoren ab. Auf Lehmboden nehmen Sie Rinde.
After: Auf Lehmboden nehmen Sie Rindenmulch.
Legitimate when: the factors are then named and weighed, or bad news needs a sentence of context first. Never drop the side that speaks against the answer.
Also an objection nobody raised (*Man könnte nun einwenden, Manche mögen denken*), often left over from the prompt. Before: Man könnte nun einwenden, dass Papier überholt ist. Wir verschicken Rechnungen auf Wunsch per Post.
After: Wir verschicken Rechnungen auf Wunsch per Post. (Real alternatives in an essay, an FAQ or a decision record stay.)

### de-63. Routine caveat — weak-alone
*Ergebnisse können variieren, Konsultieren Sie stets einen Fachmann* on something harmless.
Before: Ich habe den Schuppen blau gestrichen. Im Zweifelsfall sollten Sie immer einen Fachmann hinzuziehen.
After: Ich habe den Schuppen blau gestrichen.
Legitimate when: health, safety, law, money, or a real limit of the claim. Then it is frozen. If unsure, keep it.

### E. Rhythm, register, layout

### de-35. Connector at every start — medium
*Darüber hinaus, Zudem, Des Weiteren, Gleichzeitig, Folglich.* Order often carries the logic. Do not swap one for another.
Before: Der Kurs dauert zwei Tage. Darüber hinaus kostet er 90 Euro. Zudem gibt es Mittagessen.
After: Der Kurs dauert zwei Tage und kostet 90 Euro. Mittagessen gibt es auch.
Legitimate when: legal and scholarly argument, where the relation must be explicit.

### de-36. Verdict at the end of a paragraph — medium
A paragraph may end on a fact.
Before: Der Umbau kostete 40.000 Euro. Damit wurde ein wichtiger Schritt getan.
After: Der Umbau kostete 40.000 Euro.
Legitimate when: the last sentence draws a new conclusion.

### de-37. The *ganz ohne* tail — medium
A benefit, a dash, then *ganz ohne …*, bullet after bullet.
Before: Alle Termine in einem Kalender – ganz ohne Zettelwirtschaft.
After: Alle Termine stehen in einem Kalender.
Legitimate when: once, and the absence is the selling point (*ohne Anmeldung*). Then it is a fact: keep it.
Also the cost denied: *ohne Kompromisse, ohne Abstriche bei der Qualität*. It is a claim, so state it plainly or ask what backs it. Before: Der Ofen backt doppelt so viele Brote – ganz ohne Kompromisse bei der Qualität.
After: Der Ofen backt doppelt so viele Brote, und sie sind so gut wie vorher.

### de-38. du/Sie drift — strong
Check imperatives, buttons, captions and possessives.
Before: Laden Sie die App herunter und melde dich an.
After: Laden Sie die App herunter und melden Sie sich an.
Legitimate when: quoted speech. Which form is right is the client's decision; without a hint, follow the majority in the text.

### de-39. Summary formula — strong
Before: Zusammenfassend lässt sich sagen, dass sich der Wechsel lohnt.
After: Der Wechsel lohnt sich.
Legitimate when: the heading *Fazit* itself is normal in German blogs, tests and papers. Keep it if a judgement stands under it.
Also *Insgesamt, Alles in allem, Kurz gesagt* closing a paragraph with what it has just said. Before: Der Ort hat zwei Ärzte, eine Apotheke und eine Klinik. Insgesamt ist die Versorgung somit gut.
After: Der Ort ist medizinisch gut versorgt: Es gibt zwei Ärzte, eine Apotheke und eine Klinik.

### de-40. Letter calques — medium
*Zögern Sie nicht, uns zu kontaktieren.*
Before: Bei Fragen zögern Sie bitte nicht, uns zu kontaktieren.
After: Bei Fragen melden Sie sich gern.
Legitimate when: *Für Rückfragen stehe ich gern zur Verfügung* is worn but native: leave it in formal letters.
Also the English greeting and sign-off: *Ich hoffe, diese E-Mail erreicht Sie wohlauf; Ich freue mich darauf, von Ihnen zu hören.* Before: Ich hoffe, diese E-Mail erreicht Sie gut. Anbei die Rechnung für März.
After: Anbei erhalten Sie die Rechnung für März.

### de-64. Generic engagement ending — medium
*Was denkst du? Schreib es in die Kommentare!*, a row of hashtags, *Sind Sie bereit für den nächsten Schritt?*
Before: So packen wir ein Paket in neun Minuten. Was denkst du? Schreib es in die Kommentare! #Logistik #Erfolg #Mindset #Zukunft #Teamwork
After: So packen wir ein Paket in neun Minuten. #Logistik
Legitimate when: the author wants a specific answer, or a call to action was ordered. Then make it specific.

### de-41. Bold labels as list items — medium
The label repeats the sentence. Turn the list into prose or a plain list.
Before: - **Preis:** Der Preis beträgt 20 Euro. - **Dauer:** Die Dauer beträgt zwei Stunden.
After: Zwei Stunden kosten 20 Euro.
Legitimate when: glossary, parameters, lists with real content.
Also bullets that only name virtues. Before: - Stabile Leistung - Schnellere Exporte - Optimierte Suche
After: Die neue Version läuft stabil, exportiert schneller und hat eine bessere Suche. (Ask for figures; in a changelog the list can stay.)

### de-42. English title case — strong
Before: ## Die Besten Tipps Für Ihren Garten
After: ## Die besten Tipps für Ihren Garten
Legitimate when: proper names, original English titles.

### de-43. Structure as decoration — medium
Emoji headings, a motto under a heading, one-row tables, the same colon heading again and again (*Miete: Was gilt? Kaution: Was gilt?*).
Before: ## 🚀 Tempo / Geschwindigkeit zählt. / Die Seite lädt in einer Sekunde.
After: ## Tempo / Die Seite lädt in einer Sekunde.
Legitimate when: the platform calls for it; FAQ and serial formats.
Also a rule above every heading, a jump from `##` to `####`, headings for every two sentences, stray `**` in an e-mail.

### de-65. Standard section with nothing in it — medium
*Bedeutung, Chancen und Risiken, Ausblick, Zukunftsperspektiven* over general remarks that fit any topic. Look for a concrete statement first and move it where it belongs; an empty rest can go, and the report says so.
Before: ## Ausblick / Die Zukunft der Bäckerei ist vielversprechend. Im Herbst kommt eine zweite Filiale hinzu.
After: Im Herbst kommt eine zweite Filiale hinzu. (moved to the end of the previous section)
Legitimate when: the section has facts, or the format requires it (theses, reports). Then rename it only on request.

### de-66. Bold scattered through prose — weak-alone
Phrases in mid-sentence are bold with no rule the reader can see.
Before: Der Verein stellt **jedem Haushalt** eine Tonne und leert sie **kostenlos** am Montag.
After: Der Verein stellt jedem Haushalt eine Tonne und leert sie kostenlos am Montag.
Legitimate when: interface labels, defined terms, warnings; German web guides bold one key phrase per section for skimming readers.

### de-44. Dash clusters — medium
The spaced en dash is correct German; several in one paragraph are too many. Fix the syntax, do not swap the glyph.
Before: Der Markt – seit 1970 am Fluss – zieht um – leider.
After: Der Markt, seit 1970 am Fluss, zieht leider um.
Legitimate when: one or two per paragraph; an author who likes dashes.
Also semicolons in series, often put in where dashes were removed. One is good German; for several, use a full stop or name the relation (*weil, aber*).

### de-45. Staccato and even rhythm — medium
*Einfach. Schnell. Sicher.*, or one short sentence of equal length after another. Merge what belongs together. Over-edited text falls into this too.
Before: Der Weg ist steil. Der Belag ist rau. Die Aussicht ist gut. Der Abstieg ist leicht.
After: Der Weg ist steil und der Belag rau, aber die Aussicht ist gut. Der Abstieg ist leicht.
Legitimate when: a slogan, one fragment for effect, reference text.

### de-67. Forced triad — weak-alone
Three adjectives, tips or clauses whatever the subject. Merge items that mean the same; never cut a real third.
Before: Der Kurs ist praktisch, praxisnah und direkt anwendbar.
After: Der Kurs ist praxisnah: Sie können das Gelernte direkt anwenden.
Legitimate when: there are three things. German uses triads freely, so a single one is never a finding.

### de-68. Treadmill and interchangeable paragraphs — medium
One idea in fresh words, or closed blocks of equal length (definition, benefits, drawbacks, tips) that could be swapped without damage. Ask what each sentence adds; merge what shares a point.
Before: Datensicherung ist wichtig. Datenverlust ist ärgerlich. Ohne Kopie sind Ihre Dateien in Gefahr.
After: Ohne Sicherung können Sie Ihre Dateien verlieren.
Legitimate when: reference pages, FAQ, teaching material that repeats on purpose. If the link between points is missing, report it; do not add a *deshalb* the text does not support.

### de-69. Jump in register — medium
One passage suddenly speaks in another voice, usually where generated text was pasted into someone's own.
Before: Das Tor klemmt wieder, sorry. Die genannte Mechanik bedarf einer wöchentlichen Schmierung.
After: Das Tor klemmt wieder, sorry. Es muss jede Woche geschmiert werden.
Legitimate when: quotations, standard clauses, several named authors. Move the odd passage towards the author's voice, not the reverse.

### de-70. Text about its own revision — medium
*wurde nun ergänzt, neu hinzugefügt, ersetzt die bisherige Lösung* where the reader wants to know what applies now.
Before: Die Suche wurde nun um einen Datumsfilter erweitert.
After: Die Suche hat einen Datumsfilter.
Legitimate when: changelog, release note, news item, migration guide.

## Word and phrase list

Tier 1: almost always worth fixing. Tier 2: only in clusters (three or more in a
short text) or when empty. Inflected forms count. Formulas already named in the
patterns are not repeated.

| Tier 1 | Instead |
|---|---|
| Es sei darauf hingewiesen, dass | cut |
| Seit Menschengedenken, Seit Anbeginn der Zeit | cut, or give the date |
| ein Zeugnis für, steht sinnbildlich für | zeigt, or cut |
| Die Möglichkeiten sind grenzenlos | cut |
| bestens aufgestellt für die Zukunft | cut, or name the plan |
| die Art und Weise, wie … verändern | state the change |
| Game-Changer, Paradigmenwechsel | name the change |
| bahnbrechend, wegweisend, zukunftsweisend | say what is new |
| Die Zeit wird es zeigen, Man darf gespannt sein | cut |
| revolutionär, revolutionieren | say what changes |
| Das ändert alles | cut, or say what it changes |
| in einer sich schnell wandelnden Welt | cut |
| Wichtiger denn je | cut, or say what changed |

| Tier 2 | Instead |
|---|---|
| ganzheitlich, nahtlos, maßgeschneidert | name the parts, the step, the option |
| innovativ, dynamisch, robust, effizient (non-technical) | the concrete property |
| nachhaltig (not environmental) | dauerhaft |
| maßgeblich, entscheidend, essenziell, unerlässlich | wichtig, nötig, or show why |
| vielschichtig, facettenreich, vielfältig | name the parts |
| spannend, faszinierend | say what is interesting |
| beleuchten, unterstreichen, verdeutlichen | untersuchen, zeigen |
| gewährleisten, sicherstellen | sorgen für, sichern |
| optimieren, transformieren, vorantreiben | the exact verb: verbessern, umbauen, ausbauen |
| Mehrwert, Synergien | Nutzen, or name it |
| Herausforderung, Potenzial | Problem; what is possible |
| Landschaft, Ökosystem, Reise (figurative) | Markt, Angebot, Weg |
| Zusammenspiel, Spannungsfeld | name the relation |
| eine Vielzahl an, eine breite Palette an, zahlreiche | viele, or the number if given |
| im Rahmen von, im Bereich, im Hinblick auf | bei, in, für |
| somit, folglich, infolgedessen | also, deshalb, or cut |
| letztendlich, schlussendlich, im Grunde genommen | cut |
| umfassend (Lösung, Leitfaden) | name what it covers |
| zukunftssicher, skalierbar, proaktiv | name the capacity, the date, the action |
| hochwertig, erstklassig, modernste | the material, the test, the year |
| tiefgreifend, bemerkenswert, signifikant (no figure) | ask how large, or cut |
| wertvolle Einblicke, tieferes Verständnis | say what one learns |
| Expertise, Leidenschaft (of a company) | the training, the years; cut |
| ermöglichen, fördern, dazu beitragen | the exact effect, at the same strength |
| eröffnet neue Möglichkeiten, ebnet den Weg | say what becomes possible |
| ein wichtiger Baustein, ein zentraler Pfeiler | Teil, or say what it does |
| prägen, mitgestalten (figurative) | beeinflussen, or name the change |
| lebendig, pulsierend (city, scene) | a detail |
| auf Ihre Bedürfnisse zugeschnitten | say what can be adapted |
| vor dem Hintergrund, seitens | wegen; von |
| nichtsdestotrotz, demzufolge | trotzdem, also |

### Calques

| Translated | English behind it | Native |
|---|---|---|
| am Ende des Tages | at the end of the day | letztlich |
| Potenzial freischalten/entfesseln | unlock/unleash potential | Möglichkeiten nutzen |
| Veränderung umarmen | embrace change | sich darauf einlassen |
| einen Unterschied machen | make a difference | etwas bewirken |
| Fühlen Sie sich frei, … zu | feel free to | gern, einfach |
| Willkommen zu unserem Blog | welcome to | Willkommen in unserem Blog |
| Ich erinnere das | I remember that | Ich erinnere mich daran |
| für eine lange Zeit | for a long time | lange |
| Basierend auf den Daten empfehlen wir | based on | Auf Grundlage der Daten empfehlen wir |
| Ich freue mich darauf, von Ihnen zu hören | look forward to hearing from you | Ich freue mich auf Ihre Antwort |
| Lassen Sie mich wissen, ob | let me know if | Sagen Sie mir Bescheid, ob |
| Das gesagt, | that said | trotzdem, allerdings |
| etwas auf den Tisch bringen | bring to the table | beitragen, mitbringen |
| Es ist Zeit, … zu (opener) | it's time to | cut, or an imperative |
| das große Bild | the big picture | das Ganze, der Überblick |
| OpenAI's Schnittstelle | OpenAI's API | die Schnittstelle von OpenAI |

Established, do not flag: *basiert auf, in Bezug auf, realisieren, adressieren*
(business), *Meeting, Team, Feedback, Update*.

## Typography and orthography

- **Quotation marks.** DE/AT: `„…“`, inner `‚…‘`; in books also `»…«`, inner `›…‹`. CH: `«…»`, inner `‹…›`, no spaces inside. The closing mark `“` looks like the English opening one; `”` is wrong. Consistent straight quotes usually come from the editor or CMS: harmless.
- **Dash.** Spaced en dash ( – ) for asides; `—` is not usual in German. Ranges without spaces: `2020–2024`. Write *von 5 bis 9*, not *von 5–9*.
- **Apostrophe.** None in the ordinary genitive (*Peters Rad*) or in plurals (*die PDFs*). Names ending in an s sound take a bare one: *Hans’ Rad, Beatrice’ Mann*. When the whole phrase is a proper name, both forms are allowed (*Eva’s Blumenladen, Evas Blumenladen*): never "correct" a business name.
- **Numbers.** Decimal comma: `3,5`. Grouping from five digits, by a narrow no-break space (`15 000`) or a point (`15.000`): keep the one the text uses. AT: both occur, with the point usual in money (`€ 1.985`). CH: a space in federal style, the apostrophe (`15’000`) still common; decimal comma in general, but a point in money (`Fr. 327.65`). English `1,500` reads as one and a half: check the source.
- **Currency and percent.** `20 €`, `20 Euro`, `25 %` with a no-break space. In AT and CH the symbol or code often comes first: `€ 100`, `Fr. 20.–`, `CHF 20`. *25%* is common online: unify, do not hunt.
- **Dates and time.** `12. Mai 2026`, `12.05.2026`. `14:30 Uhr` or `14.30 Uhr`; CH prefers the point. AT *Jänner*. No a.m./p.m.
- **Large numbers.** million = *Million*, billion = *Milliarde*, trillion = *Billion*.
- **Capitals.** After a colon: capital before a full sentence, otherwise lower case except for nouns. Formal *Sie, Ihnen, Ihr* always capitalised, *sich* never. *du, dein* lower case, optionally capital in letters: keep the author's choice.
- **Commas.** None before *und* in a simple list; one before and after every subordinate clause. Since the official rules of July 2024, extended infinitive groups with *zu* must be set off too (*Sie plant, mit dem Zug zu verreisen*); with a bare infinitive it is optional (*Sie plant(,) zu verreisen*). Dates with a weekday take a closing comma: *Am Montag, dem 24. Januar, findet …*. Older texts without these commas were correct when written.
- **Lists.** Full sentences: capital and full stop. Fragments: lower case except for nouns, no full stop. One form per list matters more than which one.
- **Abbreviations.** `z. B., d. h., u. a.` with a narrow no-break space.
- **Letters.** DE/AT: *Sehr geehrte Frau Kern,* then lower case. CH: usually no comma, then a capital. No punctuation after *Mit freundlichen Grüßen* (CH more often *Freundliche Grüsse*).
- **ß and ss.** DE and AT: `ß` after a long vowel or diphthong (*Straße, heiß*), `ss` after a short one (*dass, Fluss*). CH and LI: always `ss`; never "correct" it, and treat any `ß` in a Swiss text as a slip, except in quoted names. *daß, muß* predate 1996: leave them in quotations.
- **Umlauts.** *ue, oe, ae* only in URLs, file names and names (*Goethe*).

## Register notes

- **du/Sie/ihr.** *Sie* is the default for B2B, health, finance and authorities; *du* is common in tech, sport, retail, recruiting and social media. Do not switch to sound friendlier.
- **Past tense.** Informal German tells the past in the perfect (*Ich habe das Café ausprobiert*), especially in the south, AT and CH; *war, hatte* and modal verbs stay in the preterite. News and narrative use the preterite. Change it only when a casual text reads stiff throughout.
- **Legal and official text.** Fix only leftovers and real errors. *muss, darf, soll, kann, hat zu* are not synonyms; *unverzüglich* is not *schnell*; *grundsätzlich* means "with exceptions". Defined terms are repeated, never varied.
- **Gendered forms.** *Mitarbeiterinnen und Mitarbeiter, Nutzer:innen, Studierende* are the author's or house policy. Keep the system in use; never remove or introduce one.
- **Loanwords.** Follow the trade: *Deployment, Onboarding* stay in tech.
- **Austria.** *Jänner, heuer, Matura, Obmann, am Programm stehen* are standard there; some words keep `ß` where Germany writes `ss` (*Geschoß*).
- **Switzerland.** *parkieren, Offerte, Traktanden, allfällig, Velo, Spital, der Entscheid, innert* are standard. Never replace them in a Swiss text.

## Frozen words

If one of these disappears or appears, check that the claim kept its strength.

- **Negation:** nicht, nichts, kein (keine, keinen, keinem, keiner, keines), nie, niemals, niemand, weder, ohne
- **Hedges:** möglicherweise, vermutlich, wahrscheinlich, vielleicht, eventuell, voraussichtlich, könnte(n), dürfte(n), ungefähr, rund, ca., circa, unter Umständen, in der Regel, meist, meistens, oft, häufig, manchmal, teilweise
- **Limits and conditions:** nur, höchstens, mindestens, maximal, bis zu, sofern, falls, es sei denn, außer, ausschließlich, solange, spätestens, frühestens

Watch by eye, because they have other uses: *kann, soll, wohl, etwa, wenn, ab,
erst, noch, grundsätzlich*. *Soll* often means "is said to" and is then an
attribution.

## Do not over-correct

- Do not strip *kann* from claims to make them brisk: *kann helfen* and *hilft* are two different claims.
- Do not chop long sentences or avoid subordinate clauses. The verb at the end is how German works.
- Do not ban *nicht nur …, sondern auch*, *zudem*, *außerdem* or *jedoch*. One is normal; a series is the finding.
- Do not break up every group of three, delete every *Fazit*, or cut a question in an FAQ.
- Do not push subject-first sentences below what is normal: well over half of all sentences in good German prose start with the subject.
- Do not turn every passive into *wir* or *man*. If the text names no actor, do not invent one.
- Do not add modal particles (*ja, doch, halt, eben, mal*) to sound human. Keep the author's.
- Do not replace the spaced en dash, `„“`, `»«` or Swiss `«»` with English punctuation, or remove required commas.
- Do not "fix" regional standard words, Swiss `ss`, or a business name with an apostrophe.
- Do not treat *Herausforderung, Potenzial, nachhaltig, verwenden, durchführen* or *dient als* as faults in themselves.
