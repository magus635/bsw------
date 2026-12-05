## ADDED Requirements

### Requirement: Foreign And Instance References Shown In The References Table
The configuration editor SHALL list foreign and instance reference definitions in the references table, with their target meta class, and SHALL show stored values as read-only text of the target path.

#### Scenario: Unset foreign reference is listed
- **WHEN** a container has a foreign reference definition and no value
- **THEN** the references table shows a row with the reference name, the target meta class, and an empty read-only value

#### Scenario: Stored foreign reference value is displayed
- **WHEN** a container has a stored value for a foreign or instance reference
- **THEN** the row shows the stored target path as read-only text and loading and saving the project leaves the value unchanged

#### Scenario: Multi-valued foreign references are expanded
- **WHEN** a foreign reference definition allows multiple values and several are stored
- **THEN** each value appears in its own indexed row
