# rattle-lab: Anthropic's verified zlib, 1.5x libdeflate on their CPU, 1.24x on ours

[![GitHub stars](https://img.shields.io/github/stars/csa7mdm/rattle-lab?style=flat-square&color=eab308&logo=github)](https://github.com/csa7mdm/rattle-lab/stargazers)

**We built the [Rattle](https://github.com/anthropics/rattle) compiler from source on Intel and on AMD, got the same SHA-256 both times, and ran Anthropic's own zlib benchmark on a CPU it had not published results for. Every log and raw timing is in this repo.**

![Rattle zlib decompression versus libdeflate on three CPUs](assets/card-2-en.png)

> Unofficial and independent. Not affiliated with Anthropic. Rattle is a research preview and is not security audited.

Full write-up: **[English](docs/ARTICLE.en.md)** | **[العربية](docs/ARTICLE.ar.md)**. Short summary: [Español](docs/SUMMARY.es.md) | [日本語](docs/SUMMARY.ja.md) | [简体中文](docs/SUMMARY.zh-CN.md)

## Same benchmark, three CPUs

Decompression speed of `rattle-faster` as a multiple of libdeflate, zlib format. Above 1 is faster.

| Input | AMD EPYC 9R45, Zen 5 (Anthropic) | Intel Xeon 6975P-C (Anthropic) | Intel Xeon 2.8 GHz, Cascade Lake (us) |
|---|---|---|---|
| 42 held-out files, warm process | 1.51x | 1.41x | **1.24x** |
| 42 held-out files, new process each | 1.28x | 1.25x | **1.09x** |
| 32 KiB pieces, warm process | 1.42x | 1.29x | **1.20x** |
| 32 KiB pieces, new process each | 0.76x | not published | **0.64x** |
| 4 KiB pieces, warm process | 1.01x | 0.92x | **0.88x** |
| 4 KiB pieces, new process each | 0.35x | not published | **0.36x** |

Anthropic's columns come from [its benchmark README](https://github.com/anthropics/rattle/blob/main/rattle/examples/zlib/benchmark/README.md). Ours come from [report.md](evidence/bench/results/report.md): 981 vs 792 MiB/s on the first row. Each ratio divides the two geometric means over files. The same report also has a "Lead" table that counts files from one download as one, and there the first row is 1.23x, with a two-standard-error range of 1.16x to 1.30x. So the headline 1.5x is the best case in this table: whole files, a warm process, and the CPU family the code was tuned on.

## Check your own `rattle` binary

```bash
sha256sum build/rattle
# f33002fbf311d44a0c1d4df229dbcbed5bdb06e401a992fb12f615fdc35747e0  (commit 3237c14, 111,869,920 bytes)
```

A match means you have the same bytes we built twice. It says nothing about whether the compiler or its proofs are correct.

Built it on another CPU? Your name goes on the **[hash board](HASH-BOARD.md)**. We also need native speakers to [review three translations](HASH-BOARD.md#translation-reviewers).

## Everything we measured

| Question | Measured | Evidence |
|---|---|---|
| Same binary across CPUs? | yes, Intel Xeon and AMD EPYC | [Intel](evidence/status), [AMD](evidence/e4-amd/status) |
| Same as other people's builds? | yes, two prebuilts and two published hashes | [hash compare](evidence/HASH-COMPARE.md) |
| Build cost | 3h12m on 30 vCPU, 3h29m on 16 vCPU, largest single process 7.3 GiB | [Intel](evidence/bootstrap.time), [AMD](evidence/e4-amd/SUMMARY.md) |
| Our own files, decompression vs libdeflate | English text 1.41x, SQLite 1.26x, Arabic Wikipedia 1.25x, JSON 1.05x, one mixed 170 KB file 0.85x | [own data](evidence/own-data/SUMMARY.md) |
| Cold unproved build, 26 small programs | about 5x faster than `rustc -C opt-level=0` | [compile speed](evidence/compile-speed/SUMMARY.md) |
| Incremental rebuild, 3 programs, 30 edits | 21-43x faster than `rustc -C incremental` | same |

## Reproduce

Recompute the ratios on this page from the files in `evidence/`, with any Python 3 and no Rattle build:

```bash
python3 scripts/check-numbers.py
```

> **Tracking Rattle build reproducibility or benchmarks?** A [GitHub star](https://github.com/csa7mdm/rattle-lab/stargazers) helps other systems devs find these independent runs (and [open an issue](https://github.com/csa7mdm/rattle-lab/issues/new) or PR to add your CPU hash to the [hash board](HASH-BOARD.md)).

Build the compiler and check the hash. Needs x86-64 Linux with AVX2, rustup and network access. Upstream says to allow 32 GiB of memory and four to six hours on 12 cores. We had 64 GiB or more and did not measure total memory use.

```bash
./scripts/build-from-source.sh   # builds commit 3237c14 and checks the hash
```

Then run the zlib benchmark the way we did. It took about 31 hours on our VM:

```bash
cd rattle/rattle/examples/zlib/benchmark
CORES=2 REPEATS=3 ./run.sh ~/zlib-bench   # writes ~/zlib-bench/results/report.md
```

The scripts for our own files and for compile speed sit next to their results in `evidence/`. They have our VM's paths in them, so read them as a record of what we ran.

Built it on other hardware? [Report it](https://github.com/csa7mdm/rattle-lab/issues/new?template=build-report.yml) with your CPU, the hash and the logs. A mismatch is as useful as a match.

## Limits

- One commit, and one VM type per benchmark. The VM was KVM, not bare metal, with 3 repeats where upstream defaults to 5. Anthropic's published runs used 4 on AMD and 3 on Intel, on machines that were also busy with other work.
- We can't say how much of the gap is the CPU and how much is the VM.
- The third variant, `rattle-assembly`, is not in our results: our CPU lacks AVX-512 extensions it needs.
- Compile-speed programs are 66 to 103 lines, built with `--unproved`, which carries no guarantee.
- We did not audit the proofs. The upstream bootstrap script itself ends with "no theorem covers it" about the compiler binary.

## License

Our scripts and notes: Apache-2.0 ([LICENSE](LICENSE)). Upstream components keep their own licenses: [LICENSE-UPSTREAM](LICENSE-UPSTREAM), [LICENSE-MUSL](LICENSE-MUSL), [LICENSE-LIBUNWIND](LICENSE-LIBUNWIND), [NOTICE](NOTICE). See [DISCLAIMER](DISCLAIMER.md).
