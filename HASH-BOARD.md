# Hash board

Everyone who builds Rattle commit `3237c14` on a CPU that is not listed yet gets a row, with their name on it. A different hash gets a row too, at the top, because that would be the most useful result here.

Expected SHA-256 of `build/rattle`:

`f33002fbf311d44a0c1d4df229dbcbed5bdb06e401a992fb12f615fdc35747e0`

| # | CPU | vCPU | Build time | Hash | Built by | Log |
|---|---|---|---|---|---|---|
| 1 | Intel Xeon 2.80GHz (GCP n2, VM) | 30 | 3h12m | match | [@csa7mdm](https://github.com/csa7mdm) | [status](evidence/status) |
| 2 | AMD EPYC 7B13 (GCP n2d, VM) | 16 | 3h29m | match | [@csa7mdm](https://github.com/csa7mdm) | [status](evidence/e4-amd/status) |
| 3 | yours | | | | | |

## Add your row

1. Run [`scripts/build-from-source.sh`](scripts/build-from-source.sh). It builds the commit and checks the hash. Allow several hours and 32 GiB of memory.
2. Open a [build report](https://github.com/csa7mdm/rattle-lab/issues/new?template=build-report.yml) with the CPU, the hash and the end of the log. We add the row, or you can send a pull request.

A row needs a log. Apart from a mismatch, rows are in the order they arrive, and there are no points or ranks. A match means the same bytes, not a correct compiler.

## Translation reviewers

The summaries below were translated with AI and no native speaker has checked them. Review one and your name goes on the page.

| Language | Page | Reviewed by |
|---|---|---|
| Español | [SUMMARY.es.md](docs/SUMMARY.es.md) | open |
| 日本語 | [SUMMARY.ja.md](docs/SUMMARY.ja.md) | open |
| 简体中文 | [SUMMARY.zh-CN.md](docs/SUMMARY.zh-CN.md) | open |
