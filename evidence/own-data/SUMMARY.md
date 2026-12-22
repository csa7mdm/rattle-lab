# E2: own-data decode/compress, 2026-12-21, same GCP n2-standard-16 Xeon 2.8GHz VM, core 2, fresh process per call, median of 15 (decode) / 7 (compress)
**The bold ratios are the ones we publish. They are against the faster (gcc) libdeflate build.**
Inputs: arabic_wikipedia = 4 chunks of 1.5M characters (about 2.1 MB each) of raw wikitext from the first 30MB of arwiki-latest-pages-articles-multistream (dump dated 2026-12-01; head sha256 ee551ba4...a5a4); english_text/json/mixed_arabic_english/sqlite = our own private notes, JSON and 2 SQLite files (content not published, only speeds).
Decode streams: python zlib level 6. Decode MiB/s, rattle-faster vs libdeflate-clang / libdeflate-gcc:
- arabic_wikipedia 857 vs 655 / 684 = 1.31x / **1.25x**
- english_text 805 vs 545 / 572 = 1.48x / **1.41x**
- sqlite 702 vs 550 / 559 = 1.28x / **1.26x**
- json 1275 vs 1207 / 1211 = 1.06x / **1.05x**
- mixed_arabic_english (only 170KB file) 468 vs 531 / 554 = 0.88x / **0.85x**  (small input, rattle slower)
Compress L1 (rattle-faster vs libdeflate-clang): 1.66-2.18x faster but output 1-4 points larger (not iso-ratio). L6: 0.96-1.64x, same size within 0.5 point.
Caveats: one VM type, wikitext not clean text, small corpus, our notes are not a standard corpus.

## Correction (2026-12-22, recomputed from e2.csv)
- Quote decode ratios against the faster libdeflate build, as upstream's benchmark does. Here that is the gcc build in every category: English 1.41x, SQLite 1.26x, Arabic Wikipedia 1.25x, JSON 1.05x, mixed 0.85x. The first ratio in each line above is against the slower clang build and flatters Rattle.
- Ratios are total bytes over total median time per category.
- Compression ranges per category, against libdeflate-clang only (the gcc build was not timed): L1 1.66-2.18x faster; L6 0.96-1.64x, so JSON is slightly slower at L6.
