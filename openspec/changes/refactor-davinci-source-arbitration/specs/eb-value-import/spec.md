## ADDED Requirements

### Requirement: Diagnostic Plugin Discovery Separated From Folder Inspection

Explicit import SHALL use bounded diagnostic plugin discovery that preserves valid-root candidates, ambiguity and access errors. The existing find_plugins_dir compatibility wrapper SHALL retain its bounded legacy behavior and SHALL NOT recursively or ancestrally expand the folder-inspection scope. inspect_folder SHALL remain read-only, SHALL NOT propagate access failures, and SHALL NOT classify ordinary parents as EB trees merely because they contain nested projects, workspace markers or DaVinci XML DPA files.

#### Scenario: Multiple explicit plugin roots
- **WHEN** explicit import finds more than one valid plugin root
- **THEN** it reports the candidates for selection instead of silently choosing the first

#### Scenario: Ordinary parent contains projects
- **WHEN** a parent contains nested tool projects or plugin trees outside its legacy inspection candidates
- **THEN** folder inspection does not recursively reinterpret the parent as an EB tree

#### Scenario: Marker or XML is not EB content
- **WHEN** a directory contains only a workspace marker or a DaVinci XML DPA
- **THEN** neither alone makes is_eb_tree true
- **AND** existing marker metadata remains distinct from content classification

#### Scenario: Unreadable folder
- **WHEN** folder inspection encounters inaccessible files or plugin candidates
- **THEN** it returns a safe classification without writing or raising the access error
