# rattle-lab: we built Anthropic's Rattle compiler from source, twice, and measured it

**Same compiler binary on Intel and AMD, byte for byte. zlib decompression measured at 1.24x libdeflate, against an upstream claim of about 1.5x.**

![Same hash on two CPUs](assets/card-1-en.png)

> Unofficial and independent. Not affiliated with Anthropic. Rattle is a research preview: not security audited, and no theorem covers the compiler.

Read the full write-up: **[English](docs/ARTICLE.en.md)** | **[العربية](docs/ARTICLE.ar.md)**

## Check your own `rattle` binary

```bash
sha256sum build/rattle
# f33002fbf311d44a0c1d4df229dbcbed5bdb06e401a992fb12f615fdc35747e0  (commit 3237c14, 111,869,920 bytes)
```

A match means you have the same bytes we built twice. It says nothing about whether the compiler or its proofs are correct.

## Results

![Decompression versus libdeflate](assets/card-2-en.png)

| Question | Measured | Evidence |
|---|---|---|
| Reproducible across CPUs? | yes: Intel Xeon and AMD EPYC, stage 4 == stage 5 | [status](evidence/e4-amd/status), [hash compare](evidence/HASH-COMPARE.md) |
| Build cost | 3h12m (30 vCPU) / 3h29m (16 vCPU), about 7.3 GiB peak | [log](evidence/bootstrap.time) |
| zlib decode, 42 held-out files | 981 vs 792 MiB/s = 1.24x libdeflate | [benchmark](evidence/bench/SUMMARY.md) |
| zlib decode, 4 KiB pieces | 0.88x (slower) | same |
| Our data: Arabic wiki / SQLite / JSON | 1.31x / 1.28x / 1.06x | [own data](evidence/own-data/SUMMARY.md) |
| Cold unproved build, 26 small programs | about 5x faster than `rustc -C opt-level=0` | [compile speed](evidence/compile-speed/SUMMARY.md) |
| Incremental, 3 programs, 30 edits | 21-43x faster than `rustc -C incremental` | same |

## Reproduce

x86-64 Linux, internet access, several hours. Our builds peaked near 7.3 GiB of memory.

```bash
./scripts/build-from-source.sh
```

Raw timings, scripts and logs are under [`evidence/`](evidence/) and [`scripts/`](scripts/). Ran it on other hardware? [Open an issue](https://github.com/csa7mdm/rattle-lab/issues) with your CPU, hash and logs.

## Limits

One commit, one VM type per benchmark, small programs for compile speed. Unproved builds carry no guarantee. Application-level gains are projections: no Node binding exists.

## License

Our scripts and notes: Apache-2.0 ([LICENSE](LICENSE)). Upstream components keep their own licenses: [LICENSE-UPSTREAM](LICENSE-UPSTREAM), [LICENSE-MUSL](LICENSE-MUSL), [LICENSE-LIBUNWIND](LICENSE-LIBUNWIND), [NOTICE](NOTICE). See [DISCLAIMER](DISCLAIMER.md).
