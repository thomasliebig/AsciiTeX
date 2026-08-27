# Contributing to AsciiTeX

Thanks for helping improve structured, monospaced technical documents.

Useful contributions include:

- small source-and-output examples for real documentation use cases
- bug reports with the input, actual output, expected output, Python version, and terminal width
- fixes for layout, wrapping, numbering, references, or Unicode rendering
- focused extensions that preserve readable source and deterministic text output
- documentation improvements and tests for edge cases

## Development workflow

1. Fork and clone the repository.
2. Create a focused branch.
3. Reproduce the behavior with the smallest possible input.
4. Make the change without unrelated formatting rewrites.
5. Run the relevant example or `asciitex_readme_demo.ipynb` and inspect the generated output.
6. Open a pull request explaining the use case and before/after behavior.

Please open an issue before a large syntax or architecture change so the design can be discussed first.
