# Anthropic's verified zlib: 1.5x libdeflate on their CPU, 1.24x on ours

![Rattle zlib decompression versus libdeflate](../assets/card-2-en.png)

Anthropic's new language, Rattle, ships with a zlib that is proved correct down to the x86 bytes. The README says it decompresses whole files about 1.5x as fast as libdeflate.

We ran the same benchmark script on a different machine and got 1.24x. Both numbers can be right, and the reason is worth more than either of them.

Rattle looks like Rust, with `requires` and `ensures` contracts that the toolchain proves. The pitch is code, possibly written by an AI, that you check by proof instead of by trust. It is a research preview, and its README says it is not security audited. So we built the compiler from source, ran the benchmarks and kept the logs.

This is an unofficial, independent project. We are not affiliated with Anthropic.

## 1. The 1.5x is a best case, and Anthropic's own table says so

Here is decompression speed as a multiple of libdeflate for the `rattle-faster` variant, zlib format. The first two columns are Anthropic's published figures. The third is ours.

| Input | AMD Zen 5 | Intel Xeon 6975P-C | Intel Cascade Lake (us) |
|---|---|---|---|
| 42 held-out files, warm process | 1.51x | 1.41x | **1.24x** |
| 42 held-out files, new process each | 1.28x | 1.25x | **1.09x** |
| 32 KiB pieces, warm process | 1.42x | 1.29x | **1.20x** |
| 32 KiB pieces, new process each | 0.76x | not published | **0.64x** |
| 4 KiB pieces, warm process | 1.01x | 0.92x | **0.88x** |
| 4 KiB pieces, new process each | 0.35x | not published | **0.36x** |

In raw speed, our first row is 981 MiB/s against 792. The last row is 114 against 320, so libdeflate is about 2.8x faster when every 4 KiB input gets its own process. Our figure there is almost the same as Anthropic's.

These ratios divide geometric means over files. The same report has a stricter "Lead" table that counts files from one download as one. It puts our first row at 1.23x, with a two-standard-error range of 1.16x to 1.30x.

Anthropic says the code was tuned on a single Zen 5 processor. Ours is an older Xeon in a KVM virtual machine, with 3 repeats instead of the default 5. We can't separate the CPU's share of the gap from the VM's.

Compression held up well. At level 6, Rattle ran at 95 MiB/s against 71 for libdeflate, with slightly smaller output (24.93% of the original against 25.21%). At level 1 it ran at 414 against 185, with slightly larger output (29.09% against 28.34%). Intel's ISA-L is the closer rival at that end, with 372 MiB/s at 29.84%.

A third variant, `rattle-assembly`, is missing from our results because our CPU lacks AVX-512 extensions it needs.

## 2. Our own files

A public corpus is not your data, so we ran the same drivers on ours, one file per process. The ratio is against the faster of the two libdeflate builds, which is how the upstream benchmark does it.

| Data | Decompression vs libdeflate |
|---|---|
| English text | 1.41x |
| SQLite databases | 1.26x |
| Arabic Wikipedia (wikitext) | 1.25x |
| JSON | 1.05x |
| One small mixed Arabic/English file (170 KB) | 0.85x |

JSON barely gains anything, and our one small file lost.

## 3. Is the binary what the source says it is?

![Same hash on two CPUs](../assets/card-1-en.png)

There is no official binary, so people download prebuilts from strangers. We built commit `3237c14` with the upstream `bootstrap.sh`, twice:

- Intel Xeon 2.80GHz, 30 vCPU: 3h12m.
- AMD EPYC 7B13, 16 vCPU: 3h29m.

The largest single process took about 7.3 GiB. We did not measure total memory, and upstream says to allow 32 GiB.

Both builds produced the same 111,869,920-byte file, with SHA-256:

`f33002fbf311d44a0c1d4df229dbcbed5bdb06e401a992fb12f615fdc35747e0`

Two third-party prebuilts contain a binary with that hash. We hashed them and never ran them. The Dockerfile of a third project pins the same value, and [RattleProof](https://www.rattleproof.ai/) publishes it for its own build.

A matching hash means the same bytes. It does not mean the compiler is correct. The upstream script says so when it finishes: "The compiler is build/rattle, and no theorem covers it."

## 4. Compile speed

The README aims for debug builds 10x faster than Rust. That is a goal, so we measured where it stands on 26 small programs from the repository (66 to 103 lines) that also compile as Rust:

- Cold `rattle build --unproved`: median 17 ms, against 91 ms for `rustc -C opt-level=0`. About 5x.
- Edit to new binary, 3 of those programs, 30 edits: 1.7 to 3.4 ms, against about 72 ms for `rustc -C incremental`. That is 21 to 43x, but Rattle stays resident between edits here while rustc starts again each time.

[Sulat](https://news.sulat.com/2026/12/19/rattle-vs-rust/) timed the same 26 programs and got 4.6x on 16 cores and 7.2x on 4.

These are tiny programs, and `--unproved` builds carry no proof guarantee.

## 5. What would it mean for a real job?

Faster decompression only speeds up the part of a job spent decompressing. We measured that share on two SQLite files of 4.5 and 5.7 MB in Node 24: 94 to 98% of a backup, and 55 to 63% of a restore.

Using the speed we measured for each file, Amdahl's law gives 1.03x and 1.20x for restore, and 1.01x and 1.78x for backup. The same codec gives almost nothing on one database and a lot on the other.

Treat these as ceilings, not results. Node uses zlib while our ratios are against libdeflate on Linux, and we know of no Rattle binding for Node.

## 6. Should you use it?

It is good for learning and experiments. The bootstrap reproduces across CPUs, the license is Apache-2.0, and the zlib is fast on large files.

It is too early for production. Upstream calls it a research preview that is not maintained and not security audited. It targets x86-64 Linux only. We did not audit any proofs.

## Reproduce it, or prove us wrong

Scripts, raw timings, logs and hashes are in [rattle-lab](https://github.com/csa7mdm/rattle-lab). The whole series took about 43.6 VM-hours, 36 of them for the zlib benchmark.

If you build Rattle on other hardware, send us your CPU and hash. A mismatch would be the most interesting result of all.
