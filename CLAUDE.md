# Commit standards

- Single line commit messages only, prefixed with a type (`feat:`, `fix:`, `chore:`, `docs:`, `refactor:`, `test:`). Use `!` for breaking changes, e.g. `feat!:`.
- Each commit must touch fewer than 10 files.

# Code style and simplicity

- No emojis, no unnecessary comments or clutter.
- Docstrings must be clear and concise, and not at the top of files.
- Comments only for muting unhandlable type errors.
- Strive for simple, clear code; eliminate unnecessary complexity.
- Avoid premature optimization.
- Make small incremental changes, never one-shot a task unless trivial.

# Coding standards

- Think in terms of types: favour pydantic at data boundaries, dataclasses for domain models.
- Prefer immutability, pure functions, and composition over inheritance.
- Minimize side effects and avoid global state.
- Prefer small, focused functions over large, monolithic ones.
- Follow SOLID principles, especially the open/closed principle: design solutions to be open to extension without modifying existing code.
- Write tests for all new features and bug fixes.

# Testing standards
- New features must be accompanied by tests.
- Testcontainers are the default for integration tests.
- Try to make fixtures as simple and reusable as possible.
- Use meaningful names for tests and test files. e.g. will_fail_if_user_not_authenticated
- Write tests that cover both happy and unhappy paths.
- Function-style testing is preferred over class-based testing.
- Use parameterised tests to cover multiple scenarios with different inputs.
