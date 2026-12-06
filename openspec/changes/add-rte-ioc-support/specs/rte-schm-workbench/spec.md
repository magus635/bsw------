## ADDED Requirements

### Requirement: OS IOC Channel Validation and Synchronization
`RteWorkbenchService` and `RteSchmValidationRule` SHALL expose `RteGeneration` IOC parameters (`RteEnforceIoc`, `RteEnforceQueuedIoc`, `RteIocInteractionReturnValue`), inspect alignment between RTE-required IOC channels and `Os/OsIoc/OsIocCommunication` ECUC definitions, surface actionable diagnostics, and provide undo-safe synchronization into `Os` configuration.

#### Scenario: Detecting missing or mismatched OsIocCommunication channels and syncing them to Os ECUC
- **WHEN** `RteModelExtractor.extract()` / `RteWorkbenchService.collect_diagnostics()` runs on a project whose RTE S/R links require an IOC channel that is missing from `Os/OsIoc`, or has mismatched sender/receiver `OsApplication`s or `OsIocBufferLength`
- **THEN** the report and diagnostics SHALL emit `RTE_IOC_CHANNEL_MISSING_IN_OS`, `RTE_IOC_APP_MISMATCH`, or `RTE_IOC_QUEUE_LENGTH_MISMATCH` with `solving_action_id = "sync_ioc_to_os"`
- **AND** invoking `RteWorkbenchService.sync_ioc_channels_to_os()` or `apply_solving_action("sync_ioc_to_os")` SHALL create or update the corresponding `OsIocCommunication`, `OsIocDataProperties`, `OsIocSenderProperties` (with `OsIocSenderId` for N:1), and `OsIocReceiverProperties` containers in `Os` ECUC so subsequent extraction resolves clean matches with zero IOC warnings
