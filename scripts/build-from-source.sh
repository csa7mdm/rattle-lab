#!/usr/bin/env bash
# Build Rattle 3237c14 from source and check the hash we got on Intel and AMD.
# Needs: git, curl, build-essential, python3, pkg-config, rustup (https://rustup.rs).
set -euo pipefail
COMMIT=3237c1496bb7566637d2bacf51c67d8c984d4e56
WANT=f33002fbf311d44a0c1d4df229dbcbed5bdb06e401a992fb12f615fdc35747e0
git clone https://github.com/anthropics/rattle
git -C rattle checkout "$COMMIT"
(cd rattle/antt && rustup target add x86_64-unknown-linux-musl)
cd rattle/rattle
JOBS="${JOBS:-$(nproc)}" ./bootstrap.sh
echo "$WANT  build/rattle" | sha256sum -c -
