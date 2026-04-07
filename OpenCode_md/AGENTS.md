# AGENTS.md - Agentic Coding Guidelines

## Overview
This file contains guidelines and commands for agents working in this repository. Agents should read this file before making any changes.

---

## Build, Lint, and Test Commands

### Prerequisites
- Ensure dependencies are installed before running any commands
- Check `package.json`, `Makefile`, or `pyproject.toml` for available scripts

### Common Commands

#### Node.js/TypeScript Projects
```bash
# Install dependencies
npm install

# Run development server
npm run dev

# Build for production
npm run build

# Lint code
npm run lint

# Type check
npm run typecheck
# or: npx tsc --noEmit

# Run all tests
npm test

# Run a single test file
npm test -- path/to/test.spec.ts

# Run tests in watch mode
npm test -- --watch

# Run tests with coverage
npm test -- --coverage
```

#### Python Projects
```bash
# Install dependencies
pip install -r requirements.txt
# or: pip install -e .

# Run the application
python main.py
# or: python -m module_name

# Lint code
flake8 .
# or: pylint src/

# Format code
black .
# or: isort .

# Type check
mypy .

# Run all tests
pytest
pytest tests/

# Run a single test file
pytest tests/test_file.py

# Run a specific test function
pytest tests/test_file.py::test_function_name

# Run tests with coverage
pytest --cov=src --cov-report=html
```

#### Go Projects
```bash
# Install dependencies
go mod download

# Build
go build -o bin/app

# Run
go run .

# Lint
go vet ./...
golangci-lint run

# Run tests
go test ./...

# Run a single test
go test -run TestFunctionName ./package/...

# Run tests with coverage
go test -coverprofile=coverage.out ./...
```

#### Rust Projects
```bash
# Install Rust (if not already installed)
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh

# Install dependencies
cargo build

# Run the application
cargo run

# Lint code
cargo clippy

# Format code
cargo fmt

# Type check
cargo check

# Run all tests
cargo test

# Run a single test
cargo test test_function_name

# Run tests with output
cargo test -- --nocapture

# Run tests with coverage
cargo tarpaulin --out Html

# Build release
cargo build --release
```

---

## Code Style Guidelines

### General Principles
- Write clean, readable, and maintainable code
- Keep functions small and focused (single responsibility)
- Use meaningful variable and function names
- Avoid magic numbers - use constants
- Comment complex logic, not obvious code

### Imports

#### TypeScript/JavaScript
```typescript
// Group imports in this order:
// 1. External libraries (React, lodash, etc.)
// 2. Internal modules (paths starting with @ or relative to src/)
// 3. Type imports
// 4. CSS/Styles

import React from 'react';
import { useState, useEffect } from 'react';
import { MyComponent } from '@/components/MyComponent';
import { MyType } from '@/types';
import { utilityFunction } from '../utils/utility';
import './styles.css';
```

#### Python
```python
# Standard library
import os
import sys
from typing import List, Dict, Optional

# Third-party packages
import pandas as pd
import numpy as np
from fastapi import APIRouter

# Local application
from app.models import User
from app.utils import helpers
```

### Formatting

#### TypeScript/JavaScript
- Use 2 spaces for indentation
- Use single quotes for strings
- Add trailing commas
- Use semicolons
- Maximum line length: 100 characters

#### Python
- Use 4 spaces for indentation (PEP 8)
- Maximum line length: 88 characters (Black default)
- Use snake_case for functions and variables
- Use PascalCase for classes

### Types

#### TypeScript
- Always define return types for functions
- Use interfaces for object shapes
- Use type aliases for unions and intersections
- Avoid `any` - use `unknown` if type is truly unknown
```typescript
interface User {
  id: string;
  name: string;
  email: string;
  role: 'admin' | 'user' | 'guest';
}

function getUser(id: string): Promise<User> {
  // implementation
}
```

#### Python
- Use type hints for all function parameters and return values
- Use `Optional[X]` instead of `Union[X, None]`
- Use `List`, `Dict`, `Set` from typing module (or built-in generics in Python 3.9+)
```python
def process_users(user_ids: list[str]) -> dict[str, User]:
    ...
```

### Naming Conventions

| Element | TypeScript | Python | Rust |
|---------|-----------|--------|------|
| Variables | camelCase | snake_case | snake_case |
| Functions | camelCase | snake_case | snake_case |
| Classes | PascalCase | PascalCase | PascalCase |
| Constants | UPPER_SNAKE_CASE | UPPER_SNAKE_CASE | UPPER_SNAKE_CASE |
| Files (components) | PascalCase.tsx | snake_case.py | snake_case.rs |
| Files (utils) | camelCase.ts | snake_case.py | snake_case.rs |

### Error Handling

#### TypeScript
```typescript
// Use custom error classes
class AppError extends Error {
  constructor(
    message: string,
    public code: string,
    public statusCode: number = 500
  ) {
    super(message);
    this.name = 'AppError';
  }
}

// Handle errors appropriately
try {
  await riskyOperation();
} catch (error) {
  if (error instanceof AppError) {
    // Handle known error
    res.status(error.statusCode).json({ error: error.message });
  } else {
    // Handle unknown error
    console.error('Unexpected error:', error);
    res.status(500).json({ error: 'Internal server error' });
  }
}
```

#### Python
```python
# Use custom exception classes
class AppError(Exception):
    def __init__(self, message: str, code: str, status_code: int = 500):
        super().__init__(message)
        self.code = code
        self.status_code = status_code

# Handle errors appropriately
try:
    risky_operation()
except AppError as e:
    # Handle known error
    return JSONResponse(
        status_code=e.status_code,
        content={"error": str(e)}
    )
except Exception as e:
    # Log unknown error, don't expose details
    logger.exception("Unexpected error")
    return JSONResponse(
        status_code=500,
        content={"error": "Internal server error"}
    )
```

### Async/Await

- Always handle errors with try/catch
- Don't forget to await promises
- Use Promise.all for parallel operations when appropriate
```typescript
// Good
const [users, posts] = await Promise.all([
  fetchUsers(),
  fetchPosts(),
]);

// Avoid
const users = await fetchUsers();
const posts = await fetchPosts();
```

### Testing Guidelines

#### Test Structure (AAA Pattern)
```typescript
describe('calculateTotal', () => {
  it('should calculate total with tax', () => {
    // Arrange
    const items = [{ price: 100 }, { price: 50 }];
    const taxRate = 0.1;

    // Act
    const result = calculateTotal(items, taxRate);

    // Assert
    expect(result).toBe(165);
  });
});
```

#### Test File Naming
- Test files should be named: `*.test.ts`, `*.spec.ts`, `*_test.py`
- Place tests in `__tests__/` directory or alongside source files

#### What to Test
- Happy path
- Edge cases
- Error cases
- Boundary conditions

### Git Conventions

- Use meaningful commit messages
- Follow conventional commits: `feat:`, `fix:`, `docs:`, `refactor:`, `test:`
- Create feature branches for new features
- Keep commits atomic and focused

---

## Additional Resources

- Project README: [README.md](./README.md)
- Documentation: [docs/](./docs/)
- API Documentation: [API.md](./API.md)
