---
id: 1
title: Create Constitution
stage: constitution
date: 2025-12-29
surface: agent
model: Claude Sonnet 4.5
feature: none
branch: master
user: Sadia Khan
command: sp.constitution
labels: [constitution,spec-driven-development,todo-app]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - none
---

## Prompt

```text
You are Claude Code generating an sp.constitution file using Spec-Kit Plus.

Project Name:
Phase I – In-Memory Python Console Todo Application

Purpose of Constitution:
Define the non-negotiable rules, constraints, principles, and boundaries that govern the design, development, and implementation of this project. All specifications and code must strictly comply with this constitution.

Constitution Requirements:

1. Scope & Boundaries
- The application must be a console-based Python program
- Data must be stored strictly in memory (no files, no databases, no external services)
- Persistence beyond runtime is explicitly forbidden
- The project covers only Phase I basic functionality

2. Technology Constraints
- Python version must be 3.13 or higher
- Environment and dependency management must use UV
- No web frameworks or GUI libraries
- No third-party task management libraries

3. Development Methodology
- The project must follow Spec-Driven Development
- All behavior must originate from written specifications
- No implementation is allowed without an approved spec
- Specs must be versioned and stored in a specs history folder

4. Required Core Features
- Add Task (title, description)
- View Tasks (ID, title, description, completion status)
- Update Task (by ID)
- Delete Task (by ID)
- Mark Task Complete / Incomplete

5. Architecture & Design Principles
- Separation of concerns (UI, business logic, data model, storage)
- Single responsibility per module
- Clear function and variable naming
- Predictable control flow
- Defensive input validation

6. Code Quality Standards
- Readable and maintainable Python code
- Meaningful error messages
- No duplicated logic
- No hard-coded values where avoidable

7. User Interaction Rules
- Menu-driven CLI interface
- Clear prompts and confirmations
- Graceful handling of invalid input
- Status indicators for task completion

8. Deliverables Enforcement
- Constitution file
- Complete specs history
- Python source code under /src
- README.md with UV setup and run instructions
- CLAUDE.md documenting Claude Code usage

Output Instructions:
- Produce a single `constitution.md` file
- Use clear sections and bullet points
- Do not include implementation code
- Do not include specs or examples
- This constitution is authoritative and final

Begin generating the sp.constitution now.
```

## Response snapshot

Created the constitution file for the Phase I – In-Memory Python Console Todo Application with all required principles and governance structure.

## Outcome

- ✅ Impact: Created complete constitution file with all required principles and governance structure
- 🧪 Tests: none
- 📁 Files: .specify/memory/constitution.md
- 🔁 Next prompts: Implement features based on constitution
- 🧠 Reflection: Constitution properly defines all required constraints and principles for the project

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A