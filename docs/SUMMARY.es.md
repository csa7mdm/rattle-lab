[English](ARTICLE.en.md) | [العربية](ARTICLE.ar.md) | **Español** | [日本語](SUMMARY.ja.md) | [简体中文](SUMMARY.zh-CN.md)

# El zlib verificado de Anthropic: 1,5x en la CPU de Anthropic, 1,24x en la nuestra

> Proyecto independiente y no oficial, sin relación con Anthropic. Traducción hecha con IA y sin revisión de un hablante nativo; si algo no coincide, prevalece la [versión en inglés](ARTICLE.en.md). Las correcciones son bienvenidas en [issues](https://github.com/csa7mdm/rattle-lab/issues).

![Descompresión zlib: Rattle frente a libdeflate](../assets/card-2-en.png)

Rattle es el nuevo lenguaje de Anthropic, parecido a Rust, en el que el código se entrega con una demostración formal de que cumple su contrato. Su README dice que su zlib descomprime archivos completos alrededor de 1,5 veces más rápido que libdeflate. Ejecutamos el mismo benchmark en otra máquina y nos dio 1,24x. Las dos cifras pueden ser correctas.

Velocidad de descompresión de `rattle-faster` como múltiplo de libdeflate (por encima de 1, Rattle es más rápido):

| Entrada | AMD Zen 5 (Anthropic) | Intel Xeon 6975P-C (Anthropic) | Intel Cascade Lake (nosotros) |
|---|---|---|---|
| 42 archivos completos reservados para la prueba, proceso ya iniciado | 1,51x | 1,41x | **1,24x** |
| Bloques de 4 KiB, proceso ya iniciado | 1,01x | 0,92x | **0,88x** |
| Bloques de 4 KiB, un proceso nuevo por bloque | 0,35x | no publicado | **0,36x** |

- **Mismo binario en dos CPU.** Compilamos el compilador desde el código fuente en Intel (3 h 12 min) y en AMD (3 h 29 min), con el mismo SHA-256: `f33002fbf311d44a0c1d4df229dbcbed5bdb06e401a992fb12f615fdc35747e0` (commit `3237c14`).
- **Qué significa el hash.** Que los bytes son los mismos. No demuestra que el compilador sea correcto.
- **Límites.** Una máquina virtual, 3 repeticiones en lugar de 5, y no auditamos las demostraciones. No podemos separar el efecto de la CPU del efecto de la máquina virtual.
- **Estado.** Rattle es una versión preliminar de investigación sin auditoría de seguridad. Sirve para experimentar, no para producción.

¿Lo compilaste en otro hardware? [Abre un issue](https://github.com/csa7mdm/rattle-lab/issues) con tu CPU y el hash.
