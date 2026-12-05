# Cosa resta da fare a te

Cinque caricamenti, in quest'ordine. Paper I cita Paper II come v4, che
è già pubblica. Prima di tutto ci sono due approvazioni, perché cambiano
il PDF.

| # | Gesto | Dove | Quando |
|---|---|---|---|
| 0 | Approva le due dichiarazioni sull'uso dell'AI | [Paper II](p2_sidma/AI_USE_STATEMENT_DRAFT.md), [Paper I](p1_jogo/AI_USE_STATEMENT_DRAFT.md) | subito |
| 1 | Sostituisci Paper II su arXiv (v3 → v4) | <https://arxiv.org/user> · [campi](arxiv_p2_v4/SUBMIT_HERE.md) | **fatto**: v4 pubblica, vista il 2026-12-02 |
| 1b | Sostituisci Paper II su arXiv (v4 → v5) | <https://arxiv.org/user> · [campi](arxiv_p2_v5/SUBMIT_HERE.md) | pronta: Claude la carica dal tuo browser e invia solo dopo il tuo sì |
| 2 | Invia Paper II a SIDMA | <https://sidma.siam.org/cgi-bin/main.plex> · [campi](p2_sidma/SUBMIT_HERE.md) | quando <https://arxiv.org/abs/2609.13630v5> è pubblico |
| 3 | Sostituisci Paper I su arXiv (v4 → v5) | <https://arxiv.org/user> · [campi](arxiv_p1_v5/SUBMIT_HERE.md) | ora |
| 4 | Invia Paper I a JOGO | <https://www.editorialmanager.com/jogo/> · [campi](p1_jogo/SUBMIT_HERE.md) | dopo il passo 3 |

## 0. Le due dichiarazioni sull'uso dell'AI

Sono bozze. Il testo stampato nei due PDF nomina OpenAI ChatGPT e Codex e
Anthropic Claude. Se lo approvi così, non c'è altro da fare. Se vuoi
cambiarlo, dimmelo prima di caricare qualsiasi cosa: il PDF va ricostruito
e i pacchetti rifatti.

- La pagina di SIAM <https://epubs.siam.org/artificial-intelligence> è
  stata letta il 2 dicembre 2026; la frase che chiede è nel PDF dalla
  revisione 3.
- Il teorema del tasso (Sezione 5 di Paper II) è stato scritto da Claude e
  rivisto da un altro agente Claude indipendente; le modifiche della
  revisione 4 le ha riviste un secondo agente indipendente. Nessun essere
  umano oltre a te ne ha controllato la dimostrazione. Decidi tu se la
  dichiarazione deve dirlo in modo più esplicito.

## 1. arXiv, Paper II

La v4 è pubblica dal 2 dicembre. La v5 porta su arXiv la revisione 4, cioè
lo stesso articolo che va a SIDMA: carica solo
`arxiv_p2_v5/arxiv_p2_v5_source.tar.gz`. Abstract, commenti e categorie
sono in [`arxiv_p2_v5/SUBMIT_HERE.md`](arxiv_p2_v5/SUBMIT_HERE.md); titolo
e abstract non cambiano. Quando arXiv mostra il suo PDF, confrontalo con
`arxiv_p2_v5/main.pdf`: 14 pagine, senza numeri di riga.

## 2. SIDMA, Paper II

Prima scarica i due PDF che SIDMA chiede di vedere:
<https://arxiv.org/pdf/2609.13630v3> e <https://arxiv.org/pdf/2607.28654v4>.
Poi completa la [lettera](p2_sidma/COVER_LETTER.md) (data, firma, eventuali
editor suggeriti), togli l'intestazione “DRAFT” e il blocco di note in
fondo, e salvala in PDF. La lettera dice che la versione 5 del preprint
coincide con il manoscritto: è vero solo dopo l'annuncio di arXiv, che
arriva almeno un giorno lavorativo dopo il caricamento. Se invii prima,
togli quella frase. I file da caricare e i valori dei campi
sono in [`p2_sidma/SUBMIT_HERE.md`](p2_sidma/SUBMIT_HERE.md). Indirizzo
postale e telefono li metti tu.

## 3. arXiv, Paper I

Paper I cita Paper II come arXiv:2609.13630v4, che resta corretta: la v5
ha gli stessi enunciati. Se preferisci che citi la v5, serve una revisione
del tag di Paper I: dimmelo prima di caricare. Poi carica solo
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

Il resto è in [`../ops/TASK-20261201__final_delivery/EVIDENCE.md`](../ops/TASK-20261201__final_delivery/EVIDENCE.md)
e, per la revisione 4 e la v5, in [`../ops/TASK-20261205__paper_ii_r4_arxiv_v5/EVIDENCE.md`](../ops/TASK-20261205__paper_ii_r4_arxiv_v5/EVIDENCE.md).
