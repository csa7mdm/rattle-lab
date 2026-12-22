# E1 zlib benchmark, upstream run.sh, CORES=2 REPEATS=3 (upstream default 5), run 2026-12-20 .. 2026-12-21T02:24Z, exit 0
Machine: GCP n2-standard-16, Xeon 2.80GHz (Cascade Lake, avx512), KVM VM, not bare metal, cores not isolated. results.tgz sha256 464de0e1...e183e6.
Decode, warm process, zlib format, MiB/s (geomean of medians), rattle-faster vs libdeflate-clang:
- 42 held-out files: 981 vs 792 = 1.24x  (raw format 1095 vs 886 = 1.24x)
- 84 x 32KiB pieces: 812 vs 677 = 1.20x
- 168 x 4KiB pieces: 348 vs 395 = 0.88x  (rattle slower on small inputs)
Beaten counts (inputs where another codec is faster, <=1% bigger output): files 74/420, 32KiB 214/840, 4KiB 1215/1680.
Upstream's README says "about 1.5x" for whole files. This CPU and VM gave 1.24x; see the context below before comparing.
Compress, held-out zlib warm, level 1: rattle-faster 414 MiB/s 29.09% size; libdeflate-gcc 185 MiB/s 28.34%.

## Correction and context (2026-12-22, from results/report.md)
- Anthropic's own benchmark README publishes, for rattle-faster decoding over libdeflate (zlib format, warm, held-out files): 1.51x on AMD EPYC 9R45 (Zen 5) and 1.41x on Intel Xeon 6975P-C. Our 1.24x is a third CPU, not a refutation.
- Fresh processes, ours: held-out files 599 vs 551 = 1.09x; 32KiB 310 vs 482 = 0.64x; 4KiB 114 vs 320 = 0.36x (upstream, AMD: 1.28x, 0.76x, 0.35x).
- Compress level 6, held-out zlib warm: rattle-faster 95 MiB/s at 24.93%; libdeflate-gcc 71 at 25.21%. Level 1: ISA-L (gcc build) 372 at 29.84%.
- rattle-assembly is absent: upstream's script leaves it out on a CPU that can't run it, and this one has no avx512_vbmi2 or avx512_vpopcntdq.
- The ratios above divide geometric means over inputs. The "Lead, decoding" table in report.md counts files from one download as one: 1.23 (1.16-1.30) for held-out files, warm.
