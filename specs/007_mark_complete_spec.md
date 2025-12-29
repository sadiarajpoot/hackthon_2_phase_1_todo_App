# 007 Mark Complete Specification - Todo Application

## Purpose
Define the behavior and requirements for toggling the completion status of tasks in the todo application.

## Inputs
- Task ID (required integer, identifies the task to update)
- Desired completion status (optional, if not specified, toggle current status)

## Outputs
- Updated task with toggled completion status
- Confirmation message indicating the new status
- Updated task list reflecting the new completion status

## Preconditions
- Application is running and has a collection of tasks
- User has access to the task completion interface
- The specified task ID exists in the in-memory collection
- The task to be updated is identified by a valid ID

## Postconditions
- The specified task has an updated completion status
- The task's completion status has been toggled (true↔false) or set to the specified value
- The updated task is reflected in the task list
- A confirmation of the status change is provided to the user

## Completion Toggle Rules
- If no specific status is provided, the task's completion status should toggle (if complete → incomplete, if incomplete → complete)
- If a specific status is provided (complete/incomplete), the task's status should be set to that value
- The operation affects only the completion status field, leaving other fields unchanged
- The task ID and other properties remain unchanged during this operation

## Status Transitions
- Incomplete task (false) → Complete task (true) when marked as complete
- Complete task (true) → Incomplete task (false) when marked as incomplete
- The transition should be immediate and reflected in the task list
- The status change should be clearly indicated to the user

## Display Update Behavior
- After changing the completion status, the task list display should reflect the new status
- Visual indicators for completion status should update appropriately
- If viewing the task list immediately after the change, the updated status should be visible

## Edge Cases
- Attempting to mark complete a task with an invalid or non-existent ID
- Marking complete on a task that is already in the target state
- Very large number of tasks being marked complete/incomplete
- Memory issues during the status update operation

## Acceptance Criteria
- [ ] User can toggle a task's completion status by providing the task ID
- [ ] The task's completion status is toggled from its current state
- [ ] If a specific status is requested, the task is set to that status
- [ ] Updated completion status is reflected when viewing the task list
- [ ] Attempting to mark complete a non-existent task results in an appropriate error message
- [ ] The task's other properties (ID, title, description) remain unchanged
- [ ] The system provides confirmation of the status change
- [ ] Visual indicators for task status update appropriately in the display