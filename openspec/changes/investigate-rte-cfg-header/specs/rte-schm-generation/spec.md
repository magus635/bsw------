## MODIFIED Requirements

### Requirement: Core RTE Header Synthesis
The generator SHALL synthesize core RTE headers (`Rte.h`, `Rte_Main.h`, `Rte_Cfg.h`, `Rte_Cbk.h`) and non-destructive compile stubs (`Rte_UserTypes.h`, `Rte_Type.h`). `Rte_Cfg.h` SHALL define every `RTE_*` configuration macro that source code in the project is shown to reference and that can be derived from the Rte configuration model, and SHALL otherwise remain limited to its include guard and `# include "Std_Types.h"`.

#### Scenario: Version macros and multi-core lifecycle declarations
- **WHEN** `Rte` implementation metadata provides `sw_version`, `vendor_id`, and `ar_release_version`, `RteEnableMultiCore` is enabled across multiple `OsCore` containers, and `RteDisableRteInitMemory` is false
- **THEN** `Rte.h` reflects the extracted hex version/vendor macros alongside standard `RTE_E_*`, `SCHM_E_*`, Service ID, and Det definitions
- **AND** `Rte_Main.h` declares `SchM_StartTimingCore<N>` for each core and `Rte_InitMemory_<OsApplication>` for each configured `OsApplication`

#### Scenario: Minimal Rte_Cfg.h when no configuration macro is referenced
- **WHEN** core headers are generated and no project source references an `RTE_*` configuration macro derivable from the model
- **THEN** `Rte_Cfg.h` contains only the include guard and `# include "Std_Types.h"` without bare undefined enum macros

#### Scenario: Referenced configuration macros are generated
- **WHEN** project source references an `RTE_*` configuration macro that is derivable from the Rte configuration model
- **THEN** `Rte_Cfg.h` defines that macro with the model-derived value

#### Scenario: Non-destructive stubs
- **WHEN** core headers are generated and `Rte_UserTypes.h` or `Rte_Type.h` already exists on disk
- **THEN** existing `Rte_UserTypes.h` and `Rte_Type.h` files on disk are preserved unchanged
