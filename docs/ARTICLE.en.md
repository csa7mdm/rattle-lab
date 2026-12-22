# We built Anthropic's Rattle compiler from source on two CPUs. Here is what held up.

Anthropic released Rattle, a Rust-like language where you can write `requires` and `ensures` contracts that the toolchain proves all the way down to x86 bytes. The pitch: code written by an AI that you check by proof, not by trust.

The README says it is a research preview and not security audited. The build log says plainly that no theorem covers the compiler. So we did not take any claim on trust. We built it, ran the benchmarks, and wrote down what we measured.

This is an unofficial, independent project. We are not affiliated with Anthropic, and everything below describes our runs on specific machines.

## 1. Is the binary what the source says it is?

We built commit `3237c14` from source with the upstream `bootstrap.sh`, twice, on different CPU families:

- Intel Xeon 2.80GHz, 30 vCPU: 3h12m, about 7.3 GiB peak memory.
- AMD EPYC 7B13, 16 vCPU: 3h29m, about 7.3 GiB peak memory.

Both runs ended with stage 4 and stage 5 byte-identical, and both produced a `rattle` binary with SHA-256 `f33002fbf311d44a0c1d4df229dbcbed5bdb06e401a992fb12f615fdc35747e0` (111,869,920 bytes).

We also hashed two third-party prebuilt archives (checked against their own checksums, never executed) and read a third project's Dockerfile (we never pulled its image). The two archives contain a binary with the same hash, and the Dockerfile pins it. The whole series used four VMs for about 43.6 VM-hours in total (3.6 h for the first build, 36 h for the benchmark run, 0.2 h for the compile-speed run, 3.8 h for the AMD build). Priced from the VM audit-log times at GCP list prices as we remember them (not re-checked), that is about $37 of compute. The billing report shows $38.36 for Compute Engine on the account for Dec 1 to 21, 2026. It has no per-VM breakdown, so we cannot attribute the roughly $1.8 difference (a small always-on VM, disks). Cloud credits covered it, so we paid $0 out of pocket.

The bootstrap is reproducible across hardware, and the prebuilts floating around match it. Whether the proofs or the compiler are correct is a separate question we did not test.

## 2. Does it decompress faster than libdeflate?

Upstream claims roughly 1.5x. We ran their own benchmark script (2 cores, 3 repeats instead of the default 5) on a 16-vCPU Xeon:

- zlib decode, held-out set: 981 MiB/s vs 792 for libdeflate, **1.24x**.
- 32 KiB pieces: 1.20x.
- 4 KiB pieces: **0.88x**, slower than libdeflate.
- Compression, level 1: 414 vs 185 MiB/s, with output 0.75 percentage points larger (29.09% vs 28.34%).

The direction holds, but the headline number did not reproduce on our setup, and small pieces are the weak spot.

## 3. Our own data

We ran the same drivers on files that look like our work (fresh process, median of 7 to 15 runs), decode speed against libdeflate-clang:

| data | ratio |
|---|---|
| English text | 1.48x |
| Arabic Wikipedia (wikitext) | 1.31x |
| SQLite database | 1.28x |
| JSON | 1.06x |
| Small mixed Arabic/English (170 KB) | 0.88x |

The gain grows with large, homogeneous inputs and disappears on small or mixed ones.

## 4. Compile speed

The README aims for 10x faster debug builds than Rust. That is a stated goal, so we measured it on 26 small programs (66 to 103 lines) that compile unchanged with rustc once the dialect line is removed:

- Cold `rattle build --unproved`: median 17 ms vs 91 ms for `rustc -C opt-level=0`, about 5x.
- Incremental edit to output (3 of those programs, 30 edits): 1.7 to 3.4 ms vs about 72 ms for `rustc -C incremental`, 21 to 43x. Rattle was a resident process here, which flatters it.

Caveats: tiny programs, one VM type, and `--unproved` builds carry no proof guarantee.

## 5. What would it mean for a real workload?

We profiled gzip's share of runtime (p) on real SQLite files from our own tooling, Node 24, level 6: p is 0.94 to 0.98 for backup and 0.55 to 0.63 for restore on two 4 to 6 MB files.

Applying Amdahl's law with the per-file speeds we measured for these two files (restore: 1.09x and 1.39x decode; backup: 1.01x and 1.81x at level 6, same output size within 0.5 points) gives restore speedups of about 1.05x and 1.21x, and backup speedups of about 1.01x and 1.78x. The spread is the point: the gain depends on the file, not on the codec alone. We did not run this profile on small files; in our decode tests a small mixed 170 KB file was slower with Rattle (0.88x), so expect no gain there and possibly a loss. Two caveats: our baseline in Node is zlib, while the Rattle speeds are measured against libdeflate on Linux, and no Rattle binding exists for Node, so treat these as ceiling estimates, not measurements. The p values come from `scripts/amdahl-p.mjs` (run output saved in `evidence/amdahl-p-output.jsonl`).

## 6. Should you rely on it?

For: reproducible bootstrap, hash agreement across hardware and sources, the Bazel build of the cat test program and the zlib targets completing in our runs, Apache-2.0.

Against or unknown: research preview, not security audited, no theorem for the compiler, 11 functions stubbed in the bootstrap that we could not explain, x86-64 only, with builds peaking near 7.3 GiB of memory, a Bazel-centric workflow, and we did not audit the proofs ourselves.

Our read: worth learning from and experimenting with, and too early to bet production on.

## Reproduce it

Scripts, CSVs, logs, hashes and licenses are in the `rattle-lab` repository https://github.com/csa7mdm/rattle-lab. Verify any binary with `sha256sum rattle` against the hash above.
