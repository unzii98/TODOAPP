# Phase II Database Schema — Todo Web Application

## 1. Main Entity: Task

The Task table represents the core entity for the Todo application, storing all task-related information.

### Table Name: `tasks`

| Field Name | Data Type | Required | Default Value | Description |
|------------|-----------|----------|---------------|-------------|
| id | UUID or BIGINT | Yes | Auto-generated | Unique identifier for each task |
| title | VARCHAR(255) | Yes | None | Task title or name |
| description | TEXT | No | NULL | Optional detailed description of the task |
| status | VARCHAR(20) | Yes | 'pending' | Task status ('pending' or 'completed') |
| created_at | TIMESTAMP | Yes | CURRENT_TIMESTAMP | Timestamp when the task was created |
| updated_at | TIMESTAMP | Yes | CURRENT_TIMESTAMP | Timestamp when the task was last updated |

## 2. Field Definitions

### 2.1 id
- **Field Name:** id
- **Data Type:** UUID (Universally Unique Identifier) or BIGINT (Big Integer)
- **Required:** Yes
- **Default Value:** Auto-generated unique identifier
- **Description:** Primary key for the Task entity, ensuring each task has a unique identifier

### 2.2 title
- **Field Name:** title
- **Data Type:** VARCHAR(255)
- **Required:** Yes
- **Default Value:** None
- **Description:** The main title or name of the task, limited to 255 characters

### 2.3 description
- **Field Name:** description
- **Data Type:** TEXT
- **Required:** No
- **Default Value:** NULL
- **Description:** An optional detailed description of the task, allowing for longer text content

### 2.4 status
- **Field Name:** status
- **Data Type:** VARCHAR(20)
- **Required:** Yes
- **Default Value:** 'pending'
- **Description:** The current status of the task, indicating whether it's pending or completed

### 2.5 created_at
- **Field Name:** created_at
- **Data Type:** TIMESTAMP
- **Required:** Yes
- **Default Value:** CURRENT_TIMESTAMP
- **Description:** Records the exact time when the task was initially created

### 2.6 updated_at
- **Field Name:** updated_at
- **Data Type:** TIMESTAMP
- **Required:** Yes
- **Default Value:** CURRENT_TIMESTAMP
- **Description:** Records the exact time when the task was last modified, automatically updated on changes

## 3. Constraints

### 3.1 Primary Key
- **Constraint:** PRIMARY KEY (id)
- **Description:** Ensures each task has a unique identifier and enables fast lookups

### 3.2 Not-Null Constraints
- **Constraint:** NOT NULL for id, title, status, created_at, updated_at
- **Description:** Ensures critical fields are always populated

### 3.3 Length Limits
- **Constraint:** title VARCHAR(255)
- **Description:** Limits task titles to 255 characters to prevent excessively long entries

### 3.4 Allowed Values for Status
- **Constraint:** CHECK (status IN ('pending', 'completed'))
- **Description:** Restricts the status field to only allow 'pending' or 'completed' values

### 3.5 Title Length Constraint
- **Constraint:** CHECK (LENGTH(title) > 0)
- **Description:** Ensures the title field is not empty

## 4. Indexing (Basic)

### 4.1 Primary Index
- **Index:** PRIMARY KEY (id)
- **Purpose:** Enables fast retrieval of specific tasks by their unique identifier

### 4.2 Status Index
- **Index:** INDEX idx_tasks_status (status)
- **Purpose:** Optimizes queries filtering tasks by their completion status

### 4.3 Creation Date Index
- **Index:** INDEX idx_tasks_created_at (created_at)
- **Purpose:** Improves performance for queries ordering tasks by creation date

## 5. Relationships

### 5.1 Relationship Summary
- **Phase II Scope:** The Task entity exists independently with no relationships to other tables
- **Future Considerations:** No foreign key relationships are defined in Phase II
- **Entity Independence:** The Task table functions as a standalone entity for the basic Todo functionality

### 5.2 Foreign Keys
- **Foreign Keys:** None defined in Phase II
- **Referenced Tables:** None in Phase II scope
- **Cascading Rules:** Not applicable in Phase II