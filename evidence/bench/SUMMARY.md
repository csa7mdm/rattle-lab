# E1 zlib benchmark, upstream run.sh, CORES=2 REPEATS=3 (upstream default 5), run 2026-12-20 .. 2026-12-21T02:24Z, exit 0
Machine: GCP n2-standard-16, Xeon 2.80GHz (Cascade Lake, avx512), KVM VM, not bare metal, cores not isolated. results.tgz sha256 464de0e1...e183e6.
Decode, warm process, zlib format, MiB/s (geomean of medians), rattle-faster vs libdeflate-clang:
- 42 held-out files: 981 vs 792 = 1.24x  (raw format 1095 vs 886 = 1.24x)
- 84 x 32KiB pieces: 812 vs 677 = 1.20x
- 168 x 4KiB pieces: 348 vs 395 = 0.88x  (rattle slower on small inputs)
Beaten counts (inputs where another codec is faster, <=1% bigger output): files 74/420, 32KiB 214/840, 4KiB 1215/1680.
Upstream README claims "about 1.5x libdeflate" for whole files: NOT reproduced here (1.24x on this CPU/VM). Do not publish 1.5x as ours; publish the measured numbers with this caveat.
Compress, held-out zlib warm, level 1: rattle-faster 414 MiB/s 29.09% size; libdeflate-gcc 185 MiB/s 28.34%.
