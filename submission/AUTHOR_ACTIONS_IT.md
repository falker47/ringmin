# Cosa resta da fare a te

Cinque caricamenti, in quest'ordine. Paper I (revisione 3) cita Paper II
come v5, che il 9 dicembre 2026 risulta sulla pagina arXiv. Prima di tutto
ci sono due approvazioni, perché cambiano il PDF.

| # | Gesto | Dove | Quando |
|---|---|---|---|
| 0 | Approva le due dichiarazioni sull'uso dell'AI | [Paper II](p2_sidma/AI_USE_STATEMENT_DRAFT.md), [Paper I](p1_jogo/AI_USE_STATEMENT_DRAFT.md) | subito |
| 1 | Sostituisci Paper II su arXiv (v3 → v4) | <https://arxiv.org/user> · [campi](arxiv_p2_v4/SUBMIT_HERE.md) | **fatto**: v4 pubblica, vista il 2026-12-02 |
| 1b | Sostituisci Paper II su arXiv (v4 → v5) | <https://arxiv.org/user> · [campi](arxiv_p2_v5/SUBMIT_HERE.md) | **fatto**: v5 pubblica, confrontata con il pacchetto il 15 dicembre 2026 |
| 2 | Invia Paper II a SIDMA | <https://sidma.siam.org/cgi-bin/main.plex> · [campi](p2_sidma/SUBMIT_HERE.md) | ora: <https://arxiv.org/abs/2609.13630v5> è pubblico e coincide con il pacchetto (15 dicembre 2026) |
| 3 | Sostituisci Paper I su arXiv (v4 → v5) | <https://arxiv.org/user> · [campi](arxiv_p1_v5/SUBMIT_HERE.md) | **fatto**: v5 pubblica, vista l'11 dicembre 2026 |
| 4 | Invia Paper I a JOGO | <https://www.editorialmanager.com/jogo/> · [campi](p1_jogo/SUBMIT_HERE.md) | ora: <https://arxiv.org/abs/2607.28654v5> risulta pubblico (visto l'11 dicembre 2026) |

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
lo stesso articolo che va a SIDMA. È stata inviata il 5 dicembre dal tuo
account con il solo `arxiv_p2_v5/arxiv_p2_v5_source.tar.gz` e i campi di
[`arxiv_p2_v5/SUBMIT_HERE.md`](arxiv_p2_v5/SUBMIT_HERE.md); il PDF che arXiv
ha compilato ha il testo di `arxiv_p2_v5/main.pdf`.

Il 15 dicembre 2026 la v5, datata 5 dicembre, è la versione pubblica.
Titolo, autore, abstract, commenti, classi MSC, categorie e licenza sono
quelli del pacchetto, campo per campo. Il PDF pubblico ha le 14 pagine di
`arxiv_p2_v5/main.pdf` con lo stesso testo, più il timbro di arXiv. I tre
file ancillari sono identici byte per byte a quelli del tarball, e il
sorgente che arXiv distribuisce contiene gli stessi 15 file
([prove](../ops/TASK-20261215__paper_ii_arxiv_v5_public/EVIDENCE.md)).

## 2. SIDMA, Paper II

Prima scarica i due PDF che SIDMA chiede di vedere:
<https://arxiv.org/pdf/2609.13630v3> e <https://arxiv.org/pdf/2607.28654v4>.
Poi completa la [lettera](p2_sidma/COVER_LETTER.md) (data, firma, eventuali
editor suggeriti), togli l'intestazione “DRAFT” e il blocco di note in
fondo, e salvala in PDF. La lettera dice che la versione 5 del preprint
coincide con il manoscritto: dal 15 dicembre è verificato, la frase
resta. I file da caricare e i valori dei campi
sono in [`p2_sidma/SUBMIT_HERE.md`](p2_sidma/SUBMIT_HERE.md). Indirizzo
postale e telefono li metti tu.

## 3. arXiv, Paper I

La revisione 3 di Paper I cita Paper II come arXiv:2609.13630v5. Il
manoscritto rimanda al tag `paper-i-jogo-r3` (Osservazione 5.3 e Sezione
10). Il tag esiste sul remoto dal 9 dicembre 2026, sul commit `55d16bf` di
`main`, e i due pacchetti ricostruiti da un clone del tag sono identici
byte per byte a quelli tracciati
([prove](../ops/TASK-20261209__paper_i_r3_tag_rebuild/EVIDENCE.md)).

La sostituzione è stata inviata il 10 dicembre dal tuo account
(`submit/8505486`) con il solo `arxiv_p1_v5/arxiv_p1_v5_source.tar.gz` e i
campi di [`arxiv_p1_v5/SUBMIT_HERE.md`](arxiv_p1_v5/SUBMIT_HERE.md). Il PDF
che arXiv ha compilato contiene ogni pagina di `arxiv_p1_v5/main.pdf` byte
per byte, più il timbro di arXiv. I commenti sono stati accorciati a 353
caratteri (arXiv ne accetta al massimo 400), togliendo la frase con il
titolo precedente
([prove](../ops/TASK-20261210__paper_i_arxiv_v5_submission/EVIDENCE.md)).

L'11 dicembre 2026 la v5 è pubblica, datata 10 dicembre. Titolo, autore,
abstract, commenti, classi MSC, categoria e licenza sono quelli del
pacchetto, campo per campo. Il PDF pubblico ha le 31 pagine di
`arxiv_p1_v5/main.pdf`, più il timbro di arXiv; il testo che se ne copia
ha in più i simboli grandi (sommatorie, integrali, radici, parentesi), che
arXiv rende leggibili e il PDF del pacchetto no. Il cross-list `math.OC`
è stato chiesto l'11 dicembre dal tuo account (`submit/8513069`, stato
“submitted”): comparirà tra le categorie quando arXiv lo annuncia
([prove](../ops/TASK-20261211__paper_i_arxiv_v5_public/EVIDENCE.md)).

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
  titolo. Dalla revisione 3 la Sezione 10 dice che quei file sono
  identificati dal tag e non dall'archivio. Una release GitHub e una nuova
  versione Zenodo fatte dal tag `paper-i-jogo-r3` li archivierebbero con un
  DOI. Servono i tuoi account. Il
  DOI stampato nel manoscritto resta quello attuale, a meno di ricostruire.
- **Revisori suggeriti:** [SIDMA](p2_sidma/SUGGESTED_REVIEWERS.md),
  [JOGO](p1_jogo/SUGGESTED_REVIEWERS.md). Solo dati letti su pagine
  pubbliche, con la fonte.
- **Categoria arXiv di Paper I.** Oggi è solo `cs.CG`. Hai scelto di
  aggiungere `math.OC` (10 dicembre): il cross-list è stato chiesto l'11
  dicembre (`submit/8513069`) e aspetta l'annuncio di arXiv.

## Cosa non è stato verificato

- La compilazione di Editorial Manager. Quella di arXiv è verificata per
  la v5 di entrambi i paper.
- I moduli dietro il login dei due sistemi di sottomissione.
- La dimostrazione del teorema del tasso da parte di un revisore umano.

Il resto è in [`../ops/TASK-20261201__final_delivery/EVIDENCE.md`](../ops/TASK-20261201__final_delivery/EVIDENCE.md),
per la revisione 3 di Paper I in [`../ops/TASK-20261209__paper_i_jogo_r3/EVIDENCE.md`](../ops/TASK-20261209__paper_i_jogo_r3/EVIDENCE.md)
e, per la revisione 4 e la v5 di Paper II, in [`../ops/TASK-20261205__paper_ii_r4_arxiv_v5/EVIDENCE.md`](../ops/TASK-20261205__paper_ii_r4_arxiv_v5/EVIDENCE.md).
