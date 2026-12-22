# E4: independent source rebuild on AMD (2026-12-21)
- VM: GCP n2d-standard-16, AMD EPYC 7B13, 16 vCPU, 64GB, Ubuntu 24.04.5, JOBS=16
- Commit: 3237c1496bb7566637d2bacf51c67d8c984d4e56, rustc 1.99.0-nightly (d453bdd8f 2026-08-14)
- Wall: 3:29:20 (09:19:10Z to 12:48:54Z), max RSS 7,652,672 KB, exit 0
- bootstrap.sh: "Stages 4 and 5 are equal."
- sha256(build/rattle) = f33002fbf311d44a0c1d4df229dbcbed5bdb06e401a992fb12f615fdc35747e0
- Matches first build (Intel Xeon, custom n2 30 vCPU) and both third-party prebuilts.
- Files: status, bootstrap.time (includes log). VM deleted after copy.
- Note (2026-12-22): max RSS is the largest single process, not total build memory. Upstream says to allow 32 GiB.
