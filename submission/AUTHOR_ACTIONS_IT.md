# Caricamenti e invii: tutti fatti

I cinque caricamenti sono fatti, gli ultimi due il 15 dicembre 2026.
Resta, se vuoi, la sezione «Facoltativo».

| # | Gesto | Dove | Stato |
|---|---|---|---|
| 0 | Approva le due dichiarazioni sull'uso dell'AI | [Paper II](p2_sidma/AI_USE_STATEMENT_DRAFT.md), [Paper I](p1_jogo/AI_USE_STATEMENT_DRAFT.md) | **fatto** con i due invii: il testo stampato è nel PDF che Editorial Manager ha compilato per JOGO e nel `main.pdf` della bozza SIDMA letta alle 11:23 |
| 1 | Sostituisci Paper II su arXiv (v3 → v4) | <https://arxiv.org/user> · [campi](arxiv_p2_v4/SUBMIT_HERE.md) | **fatto**: v4 pubblica, vista il 2026-12-02 |
| 1b | Sostituisci Paper II su arXiv (v4 → v5) | <https://arxiv.org/user> · [campi](arxiv_p2_v5/SUBMIT_HERE.md) | **fatto**: v5 pubblica, confrontata con il pacchetto il 15 dicembre 2026 |
| 2 | Invia Paper II a SIDMA | <https://sidma.siam.org/cgi-bin/main.plex> · [campi](p2_sidma/SUBMIT_HERE.md) | **fatto**: inviato il 15 dicembre 2026 alle 15:53, come hai riferito |
| 3 | Sostituisci Paper I su arXiv (v4 → v5) | <https://arxiv.org/user> · [campi](arxiv_p1_v5/SUBMIT_HERE.md) | **fatto**: v5 pubblica, vista l'11 dicembre 2026 |
| 4 | Invia Paper I a JOGO | <https://www.editorialmanager.com/jogo/> · [campi](p1_jogo/SUBMIT_HERE.md) | **fatto**: inviato il 15 dicembre 2026 verso le 15:47 |

## 0. Le due dichiarazioni sull'uso dell'AI

Il testo stampato nei due PDF nomina OpenAI ChatGPT e Codex e Anthropic
Claude. Per Paper I è nel PDF che Editorial Manager ha compilato dal
sorgente caricato, con le stesse righe di testo del pacchetto. Per
Paper II era nel `main.pdf` della bozza letta alle 11:23 del 15 dicembre
2026, identico a quello tracciato; l'invio è come hai riferito. I due
file collegati nella tabella sono le bozze da cui viene.

- La pagina di SIAM <https://epubs.siam.org/artificial-intelligence> è
  stata letta il 2 dicembre 2026; la frase che chiede è nel PDF dalla
  revisione 3.
- Il teorema del tasso (Sezione 5 di Paper II) è stato scritto da Claude e
  rivisto da un altro agente Claude indipendente; le modifiche della
  revisione 4 le ha riviste un secondo agente indipendente. Nessun essere
  umano oltre a te ne ha controllato la dimostrazione. La dichiarazione
  inviata è quella stampata: cambiarla richiede una revisione del
  manoscritto.

## 1. arXiv, Paper II

La v4 è pubblica dal 2 dicembre. La v5 porta su arXiv la revisione 4, cioè
lo stesso articolo inviato a SIDMA. È stata inviata il 5 dicembre dal tuo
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

Inviato il 15 dicembre 2026 alle 15:53 dal tuo account, come hai
riferito. Alle 11:23 dello stesso giorno, prima dell'invio, la bozza
conteneva sette file: i quattro del pacchetto `p2_sidma/` (`main.pdf`,
`supplement.pdf`, `s1_support.zip`, `SMindex.html`), identici per SHA-256
a quelli tracciati; i PDF di arXiv:2609.13630v3 e arXiv:2607.28654v4,
identici a quelli che arXiv distribuiva quella mattina; e la lettera di
accompagnamento in PDF, ricavata da
[`COVER_LETTER.md`](p2_sidma/COVER_LETTER.md) e non conservata qui
([prove](../ops/TASK-20261215__paper_ii_sidma_submission/EVIDENCE.md)).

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
arXiv rende leggibili e il PDF del pacchetto no
([prove](../ops/TASK-20261211__paper_i_arxiv_v5_public/EVIDENCE.md)).

Il cross-list `math.OC`, chiesto l'11 dicembre dal tuo account
(`submit/8513069`), è pubblico: il 15 dicembre 2026 la pagina arXiv dà
`cs.CG` come categoria primaria e `math.OC` come cross-list, e l'elenco
math.OC di lunedì 14 dicembre riporta il paper. La versione resta la v5
([prove](../ops/TASK-20261215__paper_i_crosslist_jogo_submission/EVIDENCE.md)).

## 4. JOGO, Paper I

Inviato il 15 dicembre 2026 verso le 15:47 dal tuo account: stato “New
Submission”. Il numero di manoscritto non è registrato in questo
repository. Sono stati caricati `main.tex`, le sei figure, `sn-jnl.cls`,
`sn-mathphys-num.bst`, `references.bib` e il link al tag
`paper-i-jogo-r3`. `main.pdf` non è tra i file: Editorial Manager non
riusciva ad aprirlo e nel suo PDF metteva una pagina con l'avviso, quindi
è stato tolto prima dell'invio. Il PDF che Editorial Manager ha compilato
dal sorgente ha le 31 pagine di `p1_jogo/main.pdf`, con le stesse righe di
testo e lo stesso numero di figure per pagina, più la sua copertina e una
pagina con il link
([prove](../ops/TASK-20261215__paper_i_crosslist_jogo_submission/EVIDENCE.md)).

## Facoltativo

- **Frasi che potresti voler riscrivere tu:** [`VOICE_NOTES.md`](VOICE_NOTES.md).
  Ogni modifica al testo richiede di ricostruire PDF e pacchetti.
- **Zenodo.** L'archivio citato da Paper I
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

## Cosa non è stato verificato

- La resa grafica delle pagine nel PDF di Editorial Manager: di Paper I è
  confrontato il testo, riga per riga. La compilazione di arXiv è
  verificata per la v5 di entrambi i paper.
- I campi del modulo di JOGO che la copertina del PDF non stampa.
- Di SIDMA, tutto ciò che viene dopo le 11:23 del 15 dicembre: i file al
  momento dell'invio, lo stato sul sito, i campi del modulo. L'invio
  risulta da quanto hai riferito.
- I messaggi delle due riviste: nessuno è stato letto.
- La dimostrazione del teorema del tasso da parte di un revisore umano.

Il resto è in [`../ops/TASK-20261201__final_delivery/EVIDENCE.md`](../ops/TASK-20261201__final_delivery/EVIDENCE.md),
per la revisione 3 di Paper I in [`../ops/TASK-20261209__paper_i_jogo_r3/EVIDENCE.md`](../ops/TASK-20261209__paper_i_jogo_r3/EVIDENCE.md)
e, per la revisione 4 e la v5 di Paper II, in [`../ops/TASK-20261205__paper_ii_r4_arxiv_v5/EVIDENCE.md`](../ops/TASK-20261205__paper_ii_r4_arxiv_v5/EVIDENCE.md).
