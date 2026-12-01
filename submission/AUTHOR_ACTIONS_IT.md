# Cosa resta da fare a te

Quattro caricamenti, in quest'ordine. Paper I cita la nuova versione di
Paper II, quindi Paper II va per primo. Prima di tutto ci sono due
approvazioni, perché cambiano il PDF.

| # | Gesto | Dove | Quando |
|---|---|---|---|
| 0 | Approva le due dichiarazioni sull'uso dell'AI | [Paper II](p2_sidma/AI_USE_STATEMENT_DRAFT.md), [Paper I](p1_jogo/AI_USE_STATEMENT_DRAFT.md) | subito |
| 1 | Sostituisci Paper II su arXiv (v3 → v4) | <https://arxiv.org/user> · [campi](arxiv_p2_v4/SUBMIT_HERE.md) | subito |
| 2 | Invia Paper II a SIDMA | <https://sidma.siam.org/cgi-bin/main.plex> · [campi](p2_sidma/SUBMIT_HERE.md) | quando <https://arxiv.org/abs/2609.13630v4> è pubblico; prima solo togliendo una frase dalla lettera |
| 3 | Sostituisci Paper I su arXiv (v4 → v5) | <https://arxiv.org/user> · [campi](arxiv_p1_v5/SUBMIT_HERE.md) | solo quando <https://arxiv.org/abs/2609.13630v4> è pubblico |
| 4 | Invia Paper I a JOGO | <https://www.editorialmanager.com/jogo/> · [campi](p1_jogo/SUBMIT_HERE.md) | dopo il passo 3 |

## 0. Le due dichiarazioni sull'uso dell'AI

Sono bozze. Il testo stampato nei due PDF nomina OpenAI ChatGPT e Codex e
Anthropic Claude. Se lo approvi così, non c'è altro da fare. Se vuoi
cambiarlo, dimmelo prima di caricare qualsiasi cosa: il PDF va ricostruito
e i pacchetti rifatti.

- Per SIAM leggi la pagina <https://epubs.siam.org/artificial-intelligence>.
  Da qui non è stato possibile leggerla.
- Il teorema del tasso (Sezione 5 di Paper II) è stato scritto da Claude e
  rivisto da un altro agente Claude indipendente. Nessun essere umano oltre
  a te ne ha controllato la dimostrazione. Decidi tu se la dichiarazione
  deve dirlo in modo più esplicito.

## 1. arXiv, Paper II

Carica solo `arxiv_p2_v4/arxiv_p2_v4_source.tar.gz`. Titolo, abstract,
commenti e categorie sono in [`arxiv_p2_v4/SUBMIT_HERE.md`](arxiv_p2_v4/SUBMIT_HERE.md).
Il titolo cambia. Quando arXiv mostra il suo PDF, confrontalo con
`arxiv_p2_v4/main.pdf`: 14 pagine, senza numeri di riga.

## 2. SIDMA, Paper II

Prima scarica i due PDF che SIDMA chiede di vedere:
<https://arxiv.org/pdf/2609.13630v3> e <https://arxiv.org/pdf/2607.28654v4>.
Poi completa la [lettera](p2_sidma/COVER_LETTER.md) (data, firma, eventuali
editor suggeriti), togli l'intestazione “DRAFT” e il blocco di note in
fondo, e salvala in PDF. La lettera dice che la versione 4 del preprint
coincide con il manoscritto: è vero solo dopo l'annuncio di arXiv, che
arriva almeno un giorno lavorativo dopo il caricamento. Se invii prima,
togli quella frase. I file da caricare e i valori dei campi
sono in [`p2_sidma/SUBMIT_HERE.md`](p2_sidma/SUBMIT_HERE.md). Indirizzo
postale e telefono li metti tu.

## 3. arXiv, Paper I

Controlla che la sostituzione del passo 1 sia uscita come **v4**. Se arXiv
le ha dato un altro numero, fermati e dimmelo: la voce `paper-ii` della
bibliografia va corretta. Poi carica solo
`arxiv_p1_v5/arxiv_p1_v5_source.tar.gz` con i campi di
[`arxiv_p1_v5/SUBMIT_HERE.md`](arxiv_p1_v5/SUBMIT_HERE.md). Anche qui il
titolo cambia.

## 4. JOGO, Paper I

Completa la [lettera](p1_jogo/COVER_LETTER.md) (data, stato di Paper II) e
togli l'intestazione “DRAFT” e il blocco di note in fondo. Scompatta
`p1_jogo/latex_source.zip` e carica i file uno per uno, tranne `main.bbl`. Editorial Manager ricompila il
sorgente con TeX Live 2018, che qui non si è potuto provare: confronta il
suo PDF con `main.pdf` prima di approvarlo. Campi e valori in
[`p1_jogo/SUBMIT_HERE.md`](p1_jogo/SUBMIT_HERE.md).

## Facoltativo

- **Frasi che potresti voler riscrivere tu:** [`VOICE_NOTES.md`](VOICE_NOTES.md).
  Ogni modifica al testo richiede di ricostruire PDF e pacchetti.
- **Zenodo, consigliato prima del passo 4.** L'archivio citato da Paper I
  non contiene i 24 certificati a raggi generali, cioè quelli della tabella
  a raggi quadrati, e la sua versione porta nel nome un'altra rivista
  (`v1.1.0-dcg-presubmission`); anche l'ultima release su GitHub ha quel
  titolo. Una release GitHub e una nuova versione Zenodo fatte dal tag
  `paper-i-jogo-r2` risolvono entrambe le cose. Servono i tuoi account. Il
  DOI stampato nel manoscritto resta quello attuale, a meno di ricostruire.
- **Revisori suggeriti:** [SIDMA](p2_sidma/SUGGESTED_REVIEWERS.md),
  [JOGO](p1_jogo/SUGGESTED_REVIEWERS.md). Solo dati letti su pagine
  pubbliche, con la fonte.
- **Categoria arXiv di Paper I.** Oggi è solo `cs.CG`. Aggiungere `math.OC`
  la rende coerente con la rivista scelta.

## Cosa non è stato verificato

- La compilazione di arXiv e quella di Editorial Manager.
- I moduli dietro il login dei due sistemi di sottomissione.
- La dimostrazione del teorema del tasso da parte di un revisore umano.
- La pagina di SIAM sulla policy AI.

Il resto è in [`../ops/TASK-20261201__final_delivery/EVIDENCE.md`](../ops/TASK-20261201__final_delivery/EVIDENCE.md).
