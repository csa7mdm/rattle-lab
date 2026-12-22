# rattle-lab

Independent reproducibility and benchmark notes for Anthropic's Rattle compiler (commit `3237c1496bb7566637d2bacf51c67d8c984d4e56`).

**Unofficial. Not affiliated with, endorsed by, or sponsored by Anthropic.** Rattle is a research preview; its authors state it is not security audited and that no theorem covers the compiler. Nothing here changes that. See DISCLAIMER.md and NOTICE.

## What we did (all numbers come from `evidence/`)
1. Built Rattle from source (`bootstrap.sh`) on two CPU families. Stages 4 and 5 were byte-identical both times.
   - Intel Xeon 2.80GHz, 30 vCPU: 3:12:24, max RSS about 7.3 GiB
   - AMD EPYC 7B13, 16 vCPU: 3:29:20, max RSS about 7.3 GiB
   - Both: `sha256(rattle) = f33002fbf311d44a0c1d4df229dbcbed5bdb06e401a992fb12f615fdc35747e0` (111,869,920 bytes)
2. Compared with third-party prebuilts by hash only (never executed): same hash. See `evidence/HASH-COMPARE.md`.
3. Upstream zlib benchmark (`examples/zlib/benchmark/run.sh`, CORES=2, REPEATS=3): warm decode on the held-out set is 1.24x libdeflate, not the "about 1.5x" upstream claims; 4 KiB pieces are slower (0.88x). `evidence/bench/`.
4. Our own data (fresh process, median): decode vs libdeflate-clang: Arabic Wikipedia text 1.31x, English text 1.48x, SQLite 1.28x, JSON 1.06x, small mixed Arabic/English 0.88x. `evidence/own-data/`.
5. Compile speed on 26 small programs: cold unproved build about 5x faster than `rustc -C opt-level=0`; incremental 21-43x (3 programs, 30 edits). Unproved builds carry no guarantee. `evidence/compile-speed/`.

## Limits
Single VM type per experiment, small programs, one commit. No binding for Node or other runtimes exists, so any application-level gain is a projection (Amdahl), not a measurement.

## The binary
The 111 MB `rattle` binary is not in git. Verify any copy yourself: `sha256sum rattle` must equal the hash above. Build it with the upstream `bootstrap.sh`.

## License
Our scripts and notes: Apache-2.0 (see LICENSE). Upstream components keep their own licenses: LICENSE-UPSTREAM, LICENSE-MUSL, LICENSE-LIBUNWIND, NOTICE.

---
# rattle-lab (عربي)
قياسات مستقلة لمترجم Rattle من Anthropic. **غير رسمي ومش تابع لـ Anthropic.** بنينا المترجم من المصدر على Intel وAMD وطلع نفس الـ hash، وقسنا السرعة بأرقامنا. الكسب على فك الضغط 1.24x مش 1.5x، وعلى القطع الصغيرة أبطأ. المترجم نفسه research preview ومش متراجع أمنيًا. كل رقم له ملف في `evidence/`.
