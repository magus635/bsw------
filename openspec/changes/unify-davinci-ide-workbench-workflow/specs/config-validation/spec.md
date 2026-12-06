## ADDED Requirements

### Requirement: Global Problems Panel Inline and Batch Solving Actions

`ProblemsView` SHALL expose an `Action` column displaying inline one-click solving buttons for `ValidationMessage` entries carrying `solving_action_id` metadata, along with a toolbar batch-fix trigger that applies all automated fixes undoably and re-validates the project.

#### Scenario: Executing single-row and batch Solving Actions from ProblemsView

- **WHEN** `ValidationEngine` produces `ValidationMessage` items from `RteSchmValidationRule`, `CommunicationValidationRule`, or `SystemServicesValidationRule` with `solving_action_id` and `solving_action_label`
- **THEN** `ProblemsView` renders a clickable fix button in the `Action` column for each actionable item and enables the `"⚡ 执行全部可用修复"` toolbar button
- **WHEN** the user clicks an inline fix button or triggers batch fix-all
- **THEN** `ImpactProblemsController` executes the corresponding service solving action(s), records the change on `undo_stack`, refreshes references and open workbench tabs, and re-runs validation so resolved diagnostics disappear automatically
