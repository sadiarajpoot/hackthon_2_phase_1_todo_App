---
description: "Task list for Phase I In-Memory Python Console Todo Application"
---

# Tasks: Phase I – In-Memory Python Console Todo Application

**Input**: Design documents from `/specs/master/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan in src/todo_app/
- [x] T002 Initialize Python 3.13 project with UV dependencies in pyproject.toml
- [x] T003 [P] Create directory structure: src/todo_app/models/, src/todo_app/services/, src/todo_app/storage/, src/todo_app/cli/
- [x] T004 Create __init__.py files in all directories

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T005 Create Task model in src/todo_app/models/task.py
- [x] T006 Create in-memory storage in src/todo_app/storage/in_memory_storage.py
- [x] T007 Create base application structure in src/todo_app/__init__.py
- [x] T008 Create main application entry point in src/main.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add Task (Priority: P1) 🎯 MVP

**Goal**: Allow users to add new tasks with title and description to the in-memory collection

**Independent Test**: User can add a task with a title and optional description, see confirmation with new task ID, and the task appears in the task list

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T009 [P] [US1] Unit test for Task model in tests/unit/test_task.py
- [ ] T010 [P] [US1] Unit test for task creation in tests/unit/test_task_service.py

### Implementation for User Story 1

- [x] T011 [US1] Create TaskService in src/todo_app/services/task_service.py
- [x] T012 [US1] Implement add_task method in src/todo_app/services/task_service.py
- [x] T013 [US1] Implement CLI menu option for adding tasks in src/todo_app/cli/menu.py
- [x] T014 [US1] Add validation for empty title in src/todo_app/services/task_service.py
- [x] T015 [US1] Add confirmation message after task creation in src/todo_app/cli/menu.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Tasks (Priority: P2)

**Goal**: Allow users to view all tasks with ID, title, description, and completion status

**Independent Test**: User can view all tasks in a formatted list with appropriate status indicators and empty state handling

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T016 [P] [US2] Unit test for viewing tasks in tests/unit/test_task_service.py

### Implementation for User Story 2

- [x] T017 [US2] Implement get_all_tasks method in src/todo_app/services/task_service.py
- [x] T018 [US2] Implement CLI menu option for viewing tasks in src/todo_app/cli/menu.py
- [x] T019 [US2] Add proper display formatting with status indicators in src/todo_app/cli/menu.py
- [x] T020 [US2] Add empty state handling when no tasks exist in src/todo_app/cli/menu.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Update Task (Priority: P3)

**Goal**: Allow users to update existing tasks by ID, changing title and/or description

**Independent Test**: User can update a task by providing its ID and new title/description, with proper validation and error handling

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T021 [P] [US3] Unit test for updating tasks in tests/unit/test_task_service.py

### Implementation for User Story 3

- [x] T022 [US3] Implement update_task method in src/todo_app/services/task_service.py
- [x] T023 [US3] Implement CLI menu option for updating tasks in src/todo_app/cli/menu.py
- [x] T024 [US3] Add validation for updating non-existent tasks in src/todo_app/services/task_service.py
- [x] T025 [US3] Add partial update support in src/todo_app/services/task_service.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: User Story 4 - Delete Task (Priority: P4)

**Goal**: Allow users to delete tasks by ID with confirmation and error handling

**Independent Test**: User can delete a task by providing its ID, with confirmation and appropriate error handling for non-existent tasks

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T026 [P] [US4] Unit test for deleting tasks in tests/unit/test_task_service.py

### Implementation for User Story 4

- [x] T027 [US4] Implement delete_task method in src/todo_app/services/task_service.py
- [x] T028 [US4] Implement CLI menu option for deleting tasks in src/todo_app/cli/menu.py
- [x] T029 [US4] Add confirmation prompt for deletion in src/todo_app/cli/menu.py
- [x] T030 [US4] Add error handling for non-existent task IDs in src/todo_app/services/task_service.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 7: User Story 5 - Mark Complete/Incomplete (Priority: P5)

**Goal**: Allow users to toggle task completion status by ID

**Independent Test**: User can toggle a task's completion status by providing its ID, with visual indicators updating in the display

### Tests for User Story 5 (OPTIONAL - only if tests requested) ⚠️

- [ ] T031 [P] [US5] Unit test for marking tasks complete in tests/unit/test_task_service.py

### Implementation for User Story 5

- [x] T032 [US5] Implement toggle_task_status method in src/todo_app/services/task_service.py
- [x] T033 [US5] Implement CLI menu option for marking tasks complete/incomplete in src/todo_app/cli/menu.py
- [x] T034 [US5] Add status transition logic in src/todo_app/services/task_service.py
- [x] T035 [US5] Update display to show status changes immediately in src/todo_app/cli/menu.py

**Checkpoint**: All core functionality should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T036 [P] Add comprehensive error handling across all modules
- [x] T037 [P] Add input validation for all user inputs in src/todo_app/cli/menu.py
- [x] T038 [P] Create README.md with setup and usage instructions
- [x] T039 [P] Add main menu loop with navigation in src/todo_app/cli/menu.py
- [x] T040 [P] Add graceful exit option in src/todo_app/cli/menu.py
- [x] T041 [P] Run quickstart.md validation

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3 → P4 → P5)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P4)**: Can start after Foundational (Phase 2) - May integrate with previous stories but should be independently testable
- **User Story 5 (P5)**: Can start after Foundational (Phase 2) - May integrate with previous stories but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before CLI implementation
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Unit test for Task model in tests/unit/test_task.py"
Task: "Unit test for task creation in tests/unit/test_task_service.py"

# Launch all implementation for User Story 1 together:
Task: "Create TaskService in src/todo_app/services/task_service.py"
Task: "Implement add_task method in src/todo_app/services/task_service.py"
Task: "Implement CLI menu option for adding tasks in src/todo_app/cli/menu.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
   - Developer E: User Story 5
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence