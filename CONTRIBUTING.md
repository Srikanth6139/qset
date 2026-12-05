# Contributing to QSET

Thank you for your interest in contributing.

## Before contributing

1. Read the README and project documentation.
2. Check existing issues before creating a new one.
3. Discuss major architectural changes before implementing them.
4. Do not submit credentials, API keys, passwords or private data.

## Development workflow

1. Fork the repository.
2. Create a descriptive feature branch.
3. Make a focused change.
4. Add or update automated tests.
5. Run the test suite locally.
6. Update documentation where necessary.
7. Submit a pull request.

## Branch naming

Examples:
- feature/parser-error-recovery
- fix/simulator-measurement
- docs/compiler-overview
- test/semantic-analysis

## Code quality

- Use clear Python names.
- Keep functions focused.
- Document public APIs.
- Handle invalid input explicitly.
- Avoid silently changing public APIs.
- Add regression tests for bug fixes.

## Quantum correctness

For quantum algorithms and simulators:
- State qubit ordering conventions.
- Document gate matrix conventions.
- Test measurement probabilities.
- Include deterministic seeds when applicable.
- Distinguish simulated results from physical QPU results.
- Do not claim hardware validation without hardware evidence.

## Pull requests

A pull request should explain:
- What changed?
- Why was it needed?
- How was it tested?
- Are there compatibility changes?
- Does documentation need updating?

All contributions are subject to project review and the repository's selected license and contribution terms.
