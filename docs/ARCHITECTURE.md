# QSET Architecture and Development Guide

## Intended software layers

1. Language syntax and lexer
2. Parser and abstract syntax tree
3. Semantic analysis
4. Compiler
5. Intermediate representation
6. Circuit optimization
7. Runtime and execution management
8. Local simulator
9. Optional external hardware adapters
10. Developer tools and documentation

## Development rules

Each layer should have independent tests and documented interfaces.

## Compiler validation

Test valid and invalid programs, syntax errors, semantic errors,
gate argument validation, measurement behavior and conditional logic.

## Simulator validation

Test state normalization, gate matrices, qubit ordering, measurement
probabilities, seeded reproducibility and known reference circuits.

## Hardware validation

Do not label a backend as physically validated until it has been
tested against an actual provider and device. Record provider,
device, date, calibration context and execution evidence.

## Performance claims

Benchmark against comparable frameworks using documented circuits,
versions, hardware, shot counts and measurement methodology.

## Compatibility

Document QSET language versions, IR versions, backend capabilities
and public API compatibility.
