# CLAUDE.md - AI Assistant Guide

**Last Updated:** 2025-12-02
**Repository:** hkjld
**Status:** Documentation-only (awaiting project initialization)

## Purpose

This document serves as a comprehensive guide for AI assistants (like Claude) working with this codebase. It provides context about the project structure, development workflows, coding conventions, and best practices to ensure consistent and effective collaboration.

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Repository Structure](#repository-structure)
3. [Technology Stack](#technology-stack)
4. [Development Workflow](#development-workflow)
5. [Coding Conventions](#coding-conventions)
6. [Testing Strategy](#testing-strategy)
7. [Deployment](#deployment)
8. [AI Assistant Guidelines](#ai-assistant-guidelines)
9. [Common Tasks](#common-tasks)
10. [Troubleshooting](#troubleshooting)

---

## Project Overview

### Current State
This repository is currently in its initial setup phase. As the project develops, this section should be updated with:

- **Project Name:** hkjld
- **Description:** [To be added as project develops]
- **Purpose:** [To be added]
- **Key Features:** [To be added]
- **Target Users:** [To be added]

### Project Goals
[To be defined as the project scope becomes clear]

---

## Repository Structure

### Current Structure
```
hkjld/
├── .git/              # Git version control
└── CLAUDE.md          # This file
```

### Planned/Expected Structure
As the project develops, document the structure here. Common patterns include:

```
[project-root]/
├── src/               # Source code
│   ├── components/    # Reusable components
│   ├── services/      # Business logic services
│   ├── utils/         # Utility functions
│   ├── types/         # Type definitions
│   └── config/        # Configuration files
├── tests/             # Test files
├── docs/              # Documentation
├── public/            # Static assets (for web projects)
├── scripts/           # Build/deployment scripts
├── .github/           # GitHub workflows and templates
├── package.json       # Dependencies (Node.js)
├── tsconfig.json      # TypeScript configuration
├── .gitignore         # Git ignore rules
└── README.md          # Project documentation
```

### Key Directories
[Update as directories are created]

- **[directory]:** [purpose]

---

## Technology Stack

### Current Stack
[To be documented as technologies are added]

### Common Stacks to Consider

**Frontend:**
- React, Vue, Angular, Svelte
- TypeScript/JavaScript
- CSS frameworks (Tailwind, Material-UI, etc.)

**Backend:**
- Node.js (Express, Fastify, NestJS)
- Python (Django, Flask, FastAPI)
- Go, Rust, Java, etc.

**Database:**
- PostgreSQL, MySQL, MongoDB
- Redis for caching
- ORM/Query builders

**DevOps:**
- Docker
- CI/CD (GitHub Actions, GitLab CI)
- Cloud platforms (AWS, GCP, Azure)

---

## Development Workflow

### Branch Strategy

**Main Branches:**
- `main` (or `master`): Production-ready code
- `develop`: Integration branch for features
- `claude/*`: AI assistant working branches (prefixed with session ID)

**Branch Naming Conventions:**
- Feature branches: `feature/description`
- Bug fixes: `fix/description`
- Hotfixes: `hotfix/description`
- AI assistant branches: `claude/claude-md-[session-id]`

### Commit Guidelines

**Format:**
```
<type>: <subject>

<body (optional)>

<footer (optional)>
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

**Examples:**
```
feat: add user authentication system

Implemented JWT-based authentication with refresh tokens.
Includes middleware for protected routes.

fix: resolve memory leak in WebSocket connection

The connection wasn't properly cleaned up on disconnect.
```

### Pull Request Process

1. Create feature branch from `main` or `develop`
2. Make changes and commit with clear messages
3. Push branch to remote
4. Create PR with:
   - Clear title and description
   - Link to related issues
   - Summary of changes
   - Test plan
5. Request review
6. Address feedback
7. Merge after approval

---

## Coding Conventions

### General Principles

1. **Readability:** Code should be self-documenting
2. **Simplicity:** Avoid over-engineering
3. **Consistency:** Follow established patterns
4. **DRY:** Don't Repeat Yourself
5. **SOLID:** Follow SOLID principles where applicable

### Language-Specific Conventions

#### JavaScript/TypeScript

**Naming:**
- `camelCase` for variables and functions
- `PascalCase` for classes and types
- `UPPER_SNAKE_CASE` for constants
- Prefix private methods with `_` (if not using TypeScript private)

**Style:**
- Use `const` by default, `let` when reassignment is needed
- Prefer arrow functions for callbacks
- Use template literals for string interpolation
- Always use semicolons (or consistently omit based on project config)

**Example:**
```typescript
const MAX_RETRY_COUNT = 3;

class UserService {
  private readonly apiClient: ApiClient;

  async fetchUser(userId: string): Promise<User> {
    const response = await this.apiClient.get(`/users/${userId}`);
    return this._transformUser(response.data);
  }

  private _transformUser(data: unknown): User {
    // transformation logic
  }
}
```

#### Python

**Naming:**
- `snake_case` for functions and variables
- `PascalCase` for classes
- `UPPER_SNAKE_CASE` for constants

**Style:**
- Follow PEP 8
- Use type hints
- Docstrings for all public functions/classes

#### Other Languages
[Add as needed based on project languages]

### File Organization

- One component/class per file (generally)
- Group related files in directories
- Index files for clean imports
- Keep files focused and under 300-400 lines when possible

### Comments and Documentation

**When to Comment:**
- Complex algorithms or business logic
- Non-obvious workarounds
- TODOs with context
- Public APIs

**When NOT to Comment:**
- Obvious code
- Instead of refactoring unclear code
- Outdated information (remove instead)

**Documentation:**
- JSDoc/TSDoc for TypeScript
- Docstrings for Python
- README for each major module/package

---

## Testing Strategy

### Test Types

**Unit Tests:**
- Test individual functions/methods
- Mock external dependencies
- Fast and isolated

**Integration Tests:**
- Test component interactions
- May use test databases
- Test API endpoints

**E2E Tests:**
- Test user workflows
- Use real browsers/environments
- Run before deployment

### Testing Conventions

**File Naming:**
- `[filename].test.ts` or `[filename].spec.ts`
- Place near source file or in `tests/` directory

**Structure:**
```typescript
describe('UserService', () => {
  describe('fetchUser', () => {
    it('should return user when found', async () => {
      // Arrange
      const userId = '123';
      const mockUser = { id: userId, name: 'Test' };

      // Act
      const result = await userService.fetchUser(userId);

      // Assert
      expect(result).toEqual(mockUser);
    });

    it('should throw error when user not found', async () => {
      // Test error cases
    });
  });
});
```

### Coverage Goals
- Aim for 80%+ coverage on critical paths
- 100% coverage not always necessary
- Focus on meaningful tests over coverage numbers

---

## Deployment

### Environments

- **Development:** Local development
- **Staging:** Pre-production testing
- **Production:** Live environment

### Deployment Process

[To be documented based on deployment strategy]

**Common approaches:**
- CI/CD pipeline (GitHub Actions, GitLab CI)
- Container-based (Docker, Kubernetes)
- Serverless (AWS Lambda, Vercel, Netlify)
- Traditional hosting (VPS, dedicated servers)

### Environment Variables

- Never commit secrets to repository
- Use `.env` files locally (add to `.gitignore`)
- Use secret management in production (e.g., AWS Secrets Manager, GitHub Secrets)

**Example `.env` structure:**
```
# Database
DATABASE_URL=postgresql://localhost:5432/mydb

# API Keys
API_KEY=your-key-here
API_SECRET=your-secret-here

# Environment
NODE_ENV=development
PORT=3000
```

---

## AI Assistant Guidelines

### Understanding Context

**Before Making Changes:**
1. Read relevant files completely
2. Understand the existing patterns
3. Check for similar implementations
4. Review recent commits for context

**Search Strategy:**
- Use `Explore` agent for broad codebase understanding
- Use `Grep` for finding specific patterns
- Use `Read` for understanding implementation details

### Making Changes

**Best Practices:**
1. **Minimal changes:** Only modify what's necessary
2. **Follow patterns:** Match existing code style
3. **Avoid over-engineering:** Don't add unnecessary abstractions
4. **No extra features:** Stick to the requested changes
5. **Security:** Watch for vulnerabilities (XSS, injection, etc.)

**Anti-Patterns to Avoid:**
- Adding comments to unchanged code
- Refactoring unrelated code
- Adding type annotations where they don't exist
- Creating abstractions for single-use cases
- Adding error handling for impossible scenarios
- Backwards-compatibility hacks (if unused, delete it)

### Code Review Checklist

Before committing, verify:
- [ ] All requested functionality is implemented
- [ ] Code follows project conventions
- [ ] No security vulnerabilities introduced
- [ ] Tests pass (if applicable)
- [ ] No unnecessary changes or over-engineering
- [ ] Commit message is clear and descriptive

### Communication

- Be concise and technical
- Explain the "why" not just the "what"
- Provide file:line references when discussing code
- Ask for clarification when requirements are ambiguous

---

## Common Tasks

### Setting Up Development Environment

```bash
# Clone repository
git clone <repository-url>
cd hkjld

# [Add setup steps as project develops]
# Examples:
# npm install
# pip install -r requirements.txt
# docker-compose up
```

### Running the Project

```bash
# [Add run commands as project develops]
# Examples:
# npm run dev
# python manage.py runserver
# make run
```

### Running Tests

```bash
# [Add test commands as project develops]
# Examples:
# npm test
# pytest
# go test ./...
```

### Building for Production

```bash
# [Add build commands as project develops]
# Examples:
# npm run build
# docker build -t app .
# make build
```

### Common Development Commands

```bash
# Create new feature branch
git checkout -b feature/my-feature

# Run linter
# [Add linting commands]

# Format code
# [Add formatting commands]

# Update dependencies
# [Add dependency update commands]
```

---

## Troubleshooting

### Common Issues

[Document common issues and solutions as they arise]

**Example structure:**

#### Issue: [Problem description]
**Symptoms:**
- [Symptom 1]
- [Symptom 2]

**Solution:**
```bash
# Commands or steps to resolve
```

**Root Cause:**
[Explanation]

---

### Debug Strategies

1. **Read error messages carefully**
2. **Check recent changes** (`git diff`, `git log`)
3. **Verify environment** (dependencies, env vars)
4. **Use debugger** (breakpoints, console.log, etc.)
5. **Check documentation** (README, API docs)
6. **Search codebase** (for similar patterns/solutions)

---

## Updating This Document

This document should be **living documentation** that evolves with the project.

**When to Update:**
- New technologies are added
- Coding conventions are established
- Build/deploy process changes
- Common issues are identified
- Project structure changes significantly

**How to Update:**
1. Make changes to this file
2. Update the "Last Updated" date at the top
3. Add a brief note in commits when making significant updates
4. Keep it concise and practical

---

## Additional Resources

### Internal Documentation
[Add links to other docs as they're created]
- Architecture diagrams
- API documentation
- Design system
- Runbooks

### External Resources
[Add relevant external links]
- Framework documentation
- Tool documentation
- Best practices guides
- Team standards

---

## Notes for AI Assistants

### Task Management
- Use `TodoWrite` tool to track multi-step tasks
- Mark tasks as completed immediately after finishing
- Keep only one task in_progress at a time

### Git Operations
- All development should be on designated `claude/*` branches
- Always include clear commit messages
- Push changes only after completing the requested work
- Use `git push -u origin <branch-name>` format

### When Stuck
- Ask for clarification rather than making assumptions
- Explain what you've tried and what isn't working
- Provide options when multiple approaches are valid

---

**Remember:** This is a guide, not rigid rules. Use judgment and adapt to the specific needs of each task while maintaining consistency with established patterns.
