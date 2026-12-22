# E3: compile speed, 2026-12-21, GCP n2-standard-16 Xeon 2.8GHz, rustc 1.100.1 (rustup minimal), our Rattle binary f33002fb...
Programs: the 26 tests/first_programs/*/src/main.rt (66-103 lines each). They carry #![dialect(Rust)]; with that line removed all 26 compile unchanged as Rust, and both builds print identical stdout (26/26). Std is precompiled on both sides.
Cold build, median of 10 runs per program (median of the 26 medians):
- rattle build --unproved: 17.2 ms (15.4-22.7)
- rustc -C opt-level=0: 91.0 ms (61-109); rustc/rattle = 5.2x median (3.6-5.8x). rustc without debuginfo: same.
Incremental edit -> binary (edit a string literal in main, 30 edits, the edited binary was checked to contain the edit):
- rattle --incremental, Enter -> "ok": todo 1.7 ms, search_tree 3.4 ms, bank 3.1 ms (README goal: <100 ms edit-to-binary)
- rustc -C incremental, whole process per edit: 71.7 / 70.8 / 73.6 ms  => 21-43x
Library .rti build (bazel --output_groups=code, 7 crates): 20 s wall on 16 cores (20.3 s, fresh VM; not a Rust comparison).
Caveats: tiny programs where process startup dominates; unproved builds carry no guarantee; Rattle incremental is a resident process (no startup) while rustc is relaunched per edit; one VM type; README says "aims for 10x faster debug builds" = a goal, we measured 5.2x on small programs.
