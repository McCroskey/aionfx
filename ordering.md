Across the 24 build PDFs in `Pedals/` there are **461 capacitors in 38 distinct values**, assuming one build of each pedal.

| Value | Total | By type |
|---|---|---|
| 47pF | 17 | MLCC |
| 100pF | 13 | MLCC |
| 150pF | 1 | MLCC |
| 220pF | 8 | MLCC |
| 270pF | 1 | MLCC |
| 330pF | 1 | MLCC |
| 470pF | 13 | MLCC |
| 680pF | 1 | MLCC |
| 1n | 14 | film |
| 1n2 | 3 | film |
| 1n5 | 2 | film |
| 1n8 | 3 | film |
| 2n2 | 10 | film |
| 3n3 | 8 | film |
| 4n7 | 16 | film |
| 6n8 | 8 | film |
| 8n2 | 4 | film |
| 10n | 32 | film |
| 18n | 4 | film |
| 22n | 17 | film |
| 27n | 1 | film |
| 33n | 6 | film |
| 47n | 22 | film |
| 68n | 2 | film |
| 100n | 65 | 34 film, 31 MLCC |
| 220n | 12 | film |
| 470n | 20 | 15 film, 2 MLCC, 3 tantalum |
| 680n | 1 | film |
| 1uF | 33 | 26 film, 6 electrolytic, 1 tantalum |
| 2.2uF | 8 | film |
| 3.3uF | 1 | electrolytic |
| 4.7uF | 9 | 8 electrolytic, 1 bipolar electrolytic |
| 10uF | 24 | electrolytic |
| 22uF | 21 | electrolytic |
| 33uF | 2 | electrolytic |
| 47uF | 21 | electrolytic |
| 100uF | 27 | electrolytic |
| 220uF | 10 | electrolytic |
| **Total** | **461** | 248 film, 120 electrolytic, 88 MLCC, 4 tantalum, 1 bipolar |

How I counted:

- **Omitted positions:** five positions marked `OMIT` are not counted. Four are in `quadratron.pdf` (C10, C12, C14, C16: fit 10uF electrolytics only if you can't get 2.2uF film). One is in `ube_screamer.pdf` (C4: optional 100pF).
- **Alternate values:** only the main VALUE column is counted, not variants mentioned in the notes (such as "10n in some units", the GC-1 values in Cepheus, or the silicon version of Calliope).
- **Blueshift:** `blueshift.pdf` uses an older parts layout. Its 21 capacitors with no type listed are counted as film, and I normalised `0.47uF` to 470n and `4u7` to 4.7uF.
- **Checking:** for the 23 standard tables, I matched the row count per pedal and the count per value (or small group of values) against the extracted text. Blueshift's 65 entries were read and re-read by eye only.

The extracted text files are still in the session folder (`files/pdftext`), outside your repo. I can break this down per pedal if that would help with ordering.