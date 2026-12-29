[English](ARTICLE.en.md) | [العربية](ARTICLE.ar.md) | [Español](SUMMARY.es.md) | [日本語](SUMMARY.ja.md) | **简体中文**

# 经 Anthropic 验证的 zlib：在他们的 CPU 上是 1.5 倍，在我们的 CPU 上是 1.24 倍

> 本项目为非官方独立项目，与 Anthropic 无关。如有出入，以[英文版](ARTICLE.en.md)为准。欢迎在 [Issues](https://github.com/csa7mdm/rattle-lab/issues) 中指正。

![zlib 解压速度：Rattle 与 libdeflate 对比](../assets/card-2-en.png)

Rattle 是 Anthropic 推出的类似 Rust 的新语言，代码附带其满足自身契约的证明。其 README 称，内置的 zlib 解压整个文件的速度约为 libdeflate 的 1.5 倍。我们在另一台机器上运行了同一个基准测试，结果是 1.24 倍。两个数字可能都是对的。

`rattle-faster` 的解压速度（以 libdeflate 为 1，大于 1 表示更快）：

| 输入 | AMD Zen 5（Anthropic） | Intel Xeon 6975P-C（Anthropic） | Intel Cascade Lake（我们） |
|---|---|---|---|
| 42 个完整文件，已启动进程 | 1.51 倍 | 1.41 倍 | **1.24 倍** |
| 4 KiB 数据块，已启动进程 | 1.01 倍 | 0.92 倍 | **0.88 倍** |
| 4 KiB 数据块，每块都新建进程 | 0.35 倍 | 未公布 | **0.36 倍** |

- **两种 CPU，同一个二进制文件。** 我们分别在 Intel（3 小时 12 分）和 AMD（3 小时 29 分）上从源码构建了编译器，SHA-256 完全一致：`f33002fbf311d44a0c1d4df229dbcbed5bdb06e401a992fb12f615fdc35747e0`（提交 `3237c14`）。
- **哈希说明什么。** 只能说明字节一致，并不能证明编译器本身正确。
- **局限性。** 只用了一种虚拟机环境，重复 3 次而不是默认的 5 次，也没有审计证明。我们无法区分 CPU 和虚拟机各自的影响。
- **当前状态。** Rattle 是研究预览版，未经安全审计，适合实验，不适合生产环境。

如果你在其他硬件上构建过，欢迎在 [Issues](https://github.com/csa7mdm/rattle-lab/issues) 中留下 CPU 型号和哈希。
