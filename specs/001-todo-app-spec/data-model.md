# Data Model: Todo Web Application

## Task Entity

The primary entity for the todo application representing individual tasks.

### Fields
- **id** (string/UUID): Unique identifier for the task
- **title** (string): Required title of the task (max 255 characters)
- **description** (string): Optional detailed description of the task (max 1000 characters)
- **status** (enum): Current status of the task (values: 'pending', 'complete')
- **createdAt** (timestamp): Date/time when the task was created
- **updatedAt** (timestamp): Date/time when the task was last updated

### Validation Rules
- Title is required and must be between 1-255 characters
- Description, if provided, must be between 1-1000 characters
- Status must be one of the allowed values ('pending', 'complete')
- createdAt and updatedAt are automatically managed by the system

### State Transitions
- A task can transition from 'pending' to 'complete' when marked as done
- A task can transition from 'complete' to 'pending' when unmarked as done
- No other state transitions are allowed

## Relationships
- No relationships with other entities in this simple todo application