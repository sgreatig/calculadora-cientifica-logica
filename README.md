# Engineering, Boolean Algebra & Multi-Base Calculator

A multi-module desktop calculator for electrical engineering, digital logic, and low-level computer science built in Python using `tkinter` and the Python standard library.

## Features
- **Engineering & Scientific Mode:** `DEG / RAD` angular mode toggle, SI engineering unit prefixes (`p`, `n`, `µ`, `m`, `k`, `M`, `G`, `T`), direct/inverse trigonometry, square/cube/nth roots (`√`, `∛`, `ˣ√`), factorials (`n!`), and rectangular-to-polar phasor conversions (`R→P`).
- **Boolean Algebra & Logic Gates:** Parses compound Boolean expressions (`AND`, `OR`, `XOR`, `NAND`, `NOR`, `XNOR`, `NOT`, `'`), evaluates specific input states (`A, B, C, D`), generates complete truth tables, applies De Morgan's laws, and simplifies expressions via the **Quine-McCluskey** algorithm.
- **Multi-Base & Bitwise Arithmetic:** Performs cross-base arithmetic (`+`, `-`, `×`, `÷`), bit shifts (`<<`, `>>`), and bitwise logic across Decimal, Binary, Hexadecimal, and Octal systems simultaneously.
- **Interactive Student Guide:** Built-in quick-start documentation tab with one-click live examples.

## How to Run

Requires Python 3.8+ with `tkinter` enabled (no external dependencies required).

```bash
git clone https://github.com
cd calculadora-cientifica-logica
python3 interfaz_pc.py