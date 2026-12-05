# QSET — Quantum Software and Programming Language

**Version:** 0.1.0  
**Status:** Experimental development  
**License:** MIT

QSET is an independent quantum programming language and software
development project. Its goal is to provide a language, compiler,
intermediate representation, simulator, runtime and extensible
backend architecture for quantum computing research and development.

## Project goals

- Design a readable quantum programming language.
- Develop a lexer, parser and semantic analysis pipeline.
- Compile QSET programs into a quantum intermediate representation.
- Provide local quantum circuit simulation.
- Develop circuit optimization and execution tools.
- Support optional adapters for external quantum hardware providers.
- Build developer tools, documentation and a package ecosystem.

## Current development status

QSET is under active experimental development. Some subsystems are
prototypes, interfaces or simulated implementations.

Do not assume that a feature is production-ready merely because
its API or prototype exists.

Physical quantum hardware execution requires a separately implemented,
configured and tested provider adapter and access to an actual QPU.

## Architecture

The intended processing pipeline is:

```text
QSET source
    |
    v
Lexer and Parser
    |
    v
Abstract Syntax Tree
    |
    v
Semantic Analyzer
    |
    v
Compiler
    |
    v
Quantum Intermediate Representation
    |
    v
Optimizer
    |
    v
Runtime
    |
    v
Simulator or optional hardware backend
    |
    v
Execution results
```

## Repository layout

```text
qset/
tests/
docs/
examples/
community/
SECURITY/
.github/
```

## Development setup

Python 3.11 or a compatible supported version is recommended for the
initial development environment.

Clone the repository:

```bash
git clone [https://github.com/](https://github.com/)YOUR_GITHUB_USERNAME/qset.git
cd qset
```

Install development tools:

```bash
python -m pip install --upgrade pip
python -m pip install pytest numpy pandas
```

The install command above installs development dependencies only.
An installable QSET package must be created and validated separately.

## Run tests

```bash
python -m pytest -q
```

## Documentation

See the `docs/` directory for the language overview, architecture
notes, development roadmap and testing policy.

## Contributing

Read `CONTRIBUTING.md` and `CODE_OF_CONDUCT.md` before opening a pull request.

## Security

Do not report security vulnerabilities in public issues.
Follow the instructions in `SECURITY.md`.

## Disclaimer

QSET is an experimental software project. Quantum simulation results
are not equivalent to execution on physical quantum hardware.
No performance advantage over other quantum software frameworks
is claimed without reproducible benchmarks.

## License

This project is licensed under the **MIT** License.
Review the `LICENSE` file and confirm the copyright holder before public distribution.
