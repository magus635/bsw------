# Gotchas

## 2026-12-13

- Plugin-root ambiguity must be rejected at the public import boundary, before changing existing project metadata or directories. Tests must create two distinct library roots; two providers inside one root exercise variant arbitration, not root discovery.
- Generic processor-condition names such as Generic_CortexR52_ASIMD must retain their full identity; CortexR52/CotexR52 tokens are not device models. Reuse the same parser for discovery, selection and resource export rather than maintaining a separate prefix stripper.

- Copy-mode import provenance in the saved DPA must remain source-relative, not contain absolute source-tree paths. A runtime-independent project still fails relocation/privacy contracts if metadata embeds those paths; keep full evidence in the local import report.
- Restoring module/configuration snapshots cannot undo an overwritten plugin directory. Stage incoming plugin/resource contents under a deterministic independent library path before replacement, and test failure against the original package file bytes.
- When updating resource eligibility fixtures, give all compared generator instances the same explicit chip context; otherwise legacy/root-search comparisons measure chip filtering instead of their original path behavior.

- Properties fixtures must respect the parser's existing conversions (for example YES becomes True). Correct the expected value instead of changing conversion semantics to satisfy a new identity test.
- Resource.SupportProcessor declares a support range, not multiple competing chip identities. Interpret compatible list entries as alternatives, without letting the list override a conflicting explicit chip/package identity. A plugin version directory such as THA6_AS440 is not a device identifier.

- WorkspaceManager.load_project() returns (project, failures), not a project alone. Verify public return signatures before writing persistence regression tests; do not mistake a test harness unpacking error for a product regression.

- Importer audits must follow resource/plugin discovery and chip-name parsing callees, not stop at the orchestrator. State the exact conditions where a classification changes source selection, and check upstream first-match fallbacks before claiming ambiguity is always rejected.
- Separate vendor-format constants from platform assumptions and unsafe recovery policies. Check existing definition-overlap logic before proposing a new platform abstraction; report verification with exact test files and expanded test counts.

## 2026-12-11

- A JAR containing only compiled classes can still contain compiled template implementations. Distinguish missing editable template resources from unrecoverable generation rules; inspect authorized bytecode before recommending reconstruction solely from sample output.
- Keep recovered vendor behavior separate from tool policy. For ComStack, an optional collection can suppress typedefs without suppressing the file; stricter rejection and standalone includes are explicit design choices, not vendor-parity facts.

## 2026-12-10

- For generated headers, distinguish a project's desired standalone-include contract from vendor output conventions. A missing include alone is not proof of a vendor-parity defect; verify the actual consumer include chain and reference output before reporting it.

- For review verification, run pytest directly or enable pipefail before piping output. A filter's exit code is not pytest's exit code; a timeout without a final summary is incomplete verification, not a passing run.
- Never launch overlapping full-suite reruns to diagnose failures. Use a focused failing test first and wait for tracked background completion rather than polling repeatedly.
- Report only reproduced or code-supported defects. Do not label speculative input types, unsupported nesting, or intentional validation changes as confirmed regressions.

## 2026-12-08

- Fixture helpers that attach objects to a parent must not have their return values appended again. Assert instance counts before extraction so output deduplication cannot conceal an invalid test input.
- Do not add unrelated mappings or configuration just to make a regression pass: preserve the original triggering scenario and fix the production condition instead.
- Required generated constants must remain available when user-maintained or legacy headers are preserved. Test both fresh output and regeneration with existing headers, including force mode.
- A C99 header syntax check does not validate generated initializer code or linkage. Compile the generated translation units and link the complete generated source set when the defect is missing function implementations.
- Do not run whole-file formatting on historically unformatted files for a targeted fix. Avoid git stash/checkout for comparisons or cleanup; use git show for baselines and exact edits to preserve concurrent work.

## 2026-11-03

- AUTOSAR memory mapping explanations must distinguish module START/STOP macros, compiler input sections, linker output sections, and physical regions. Show MemMap-level many-to-one mapping before linker grouping; do not imply module-specific input section names are required.
- Linker grouping examples must preserve core, protection-domain, hardware-access, and initialization constraints. Avoid module-wide wildcard examples without explicit assumptions. Alignment suffixes do not by themselves select small-data addressing.

## 2026-06-06

- Running focused pytest node ids from memory is error-prone. Confirm class names with `rg -n "^class|def test_name"` before using fully-qualified pytest ids, otherwise pytest can report "not found" and no verification actually runs.
- When constructing `ConfigurationNode` in quick probes, use keyword arguments for `value` and `param_type`. Positional arguments can silently miss the intended boolean type and invalidate template-engine conclusions.
- Pytest `--basetemp` may leave a `...current` symlink, not only directories. Check with `ls -la` before cleanup; use `unlink` for the symlink and `rmdir` only for empty directories.
- Do not put Markdown backticks unescaped inside shell command strings. The shell treats backticks as command substitution, so quote patterns with single quotes that contain no backticks or escape them first.

## 2026-10-28

- In zsh, an unmatched shell glob aborts the command before it runs. Discover optional files with rg --files -g instead of passing an unchecked wildcard path.

## 2026-10-29

- `PLACEHOLDER` (an ECU resource entry still to fill in) is `None`, so `flat.get(key) is PLACEHOLDER` is also true for an absent key. Test presence with `key in flat` first whenever "empty" and "absent" must be told apart.
- In zsh a variable holding several paths is not split into words (`ruff check $FILES` passes one long path). Use an array, `${=FILES}`, or run the snippet with `bash -c`.
- macOS has no `timeout` command. Use the tool's own timeout instead of wrapping commands in `timeout N`.
- A `null` in chip YAML is not always a placeholder: vendor `.properties` lines like `Gtm.TriggerXModule4:` are legitimately empty (49 such values in the library). Count the real data before turning "is `None`" into a warning rule.

## 2026-12-18

- For AUTOSAR integration questions, distinguish target ECU startup (vBRS, vLinkGen, EcuM) from the desktop launcher before tracing code. Check template and fallback generation separately.
- Resolve the active project's template directory before selecting parity fixtures. The StartApplication1 two-file vBRS overlay and the four-file BrsHw reference pack have distinct output contracts.
- For multi-core projects, OsApplicationCoreRef may target an EcuC core definition. Resolve OsCoreEcucCoreRef and OsCorePhysicalCoreRef before classifying the core.
- In vLinkGen tests, make the CPUXATCM fixture satisfy its ECC block-init requirements before testing unrelated startup options. EB count() returns a floating-point number, so emit integer C literals from validated integer inputs.
- A project chip loader may return None for an empty YAML or a missing name. Strict generation must reject these copies and re-read local inputs after a permissive lookup. Keep the selected chip's memory windows in sync with synthetic scan fixtures.
- Run repository tests with python -m pytest from the project root so test collection can import autosar_configurator.

## 2026-12-19

- Use triple-quoted raw Python regex strings when C token patterns contain both quote characters; validate the helper before processing the full comparison. Summarize file inventories instead of printing hundreds of absolute paths.
- Bind each ARM object to the exact source path in the reference response file. A Make vpath search selected Source/RdcOperate.c instead of SourceCore1/CDD/Rdc/src/RdcOperate.c. Verify the first prerequisite of every .d file against the manifest before accepting a link.
- On GNU Make 3.81, adding a separate prerequisite rule does not make its path the recipe's $<. Put the exact source in the compile recipe and check the expanded command with make -nB.
- In a generator-only build, preserve module directories so quoted includes do not pick up an unrelated Os_MemMap.h. Select one implementation of BswM_Callout_Stubs.c when both the input application and generator provide it.
- Use String.raw or character constants when constructing patches that contain Python escaped newlines. JavaScript interpolation can turn a source string into an invalid patch hunk.

- For Python code passed through JavaScript to a shell heredoc, use String.raw with literal Python backslashes from the start. Avoid adding a second escaping layer to regex strings; use a small lexer assertion before processing a generated code inventory.
- AUTOSAR FUNC/P2CONST macros can collapse graph symbol names to FUNC/void. Use the graph to locate the module, then extract the actual named functions from that file when graph names are insufficient; check exact line numbers before citing manually counted snippet offsets.
- Path.read_text() normalizes CRLF to LF. Label its equality as normalized text equality; use read_bytes() before claiming byte-for-byte equality of generated files.
- When comparing actively regenerated output, record source hashes and recheck the final snapshot; retire findings for superseded files and rerun only checks affected by the new bytes.
- Keep progress updates in commentary and send final only after the report and verification are complete. apply_patch cannot delete and add the same path in one patch; use an update or separate calls.
- When searching generated MemMap headers, set graph search_code context to 0 or serialize only file/line metadata. Multiple hits in MemMap_Compatibility.h can expand into tens of thousands of context lines even with a small result limit.
- For MCAL comparison builds, use a known ARM integration include list. A recursive include list can mix VTT Platform_Types with hardware SDK types. Isolate new module configuration from new MemMap/BSW headers first, then report each integration failure separately; resolve required SDK helper headers before judging source syntax.
- For a generated scalar-width contract, include the actual Platform_Types header directly. Std_Types can pull Compiler_Cfg and unrelated RTE/OS generated dependencies; require the final diagnostic to concern the width assertion before accepting the probe as evidence.
- 2026-12-20 memory-map review: do not carry forward findings from doc/memory_map_review_report.md without checking current code. In particular, headers.py now tracks conditional branch exclusivity, so the old global-seen duplicate finding is stale. Revalidate parser claims with a constructed scatter and current source before reporting.
- 2026-12-20 memory-map wording correction: placements() retains selector.files from _selectors(), but the explicit-name branch ignores selector.all_files/files during matching. Describe this as file qualifiers being ignored at match time, not lost during parsing. _resolve_memory_map_config(strict=True) already fails at one generator path, while _prepare_context() uses the default strict=False path and can degrade to None. Scope claims to that call path.
- 2026-12-20 quickfix review: run pytest with `PYTHONPATH=.` (or `python -m pytest`) from the repository root so the local package is importable; the bare `pytest` entry point omitted the root from sys.path.

## 2026-12-21

- Codebase-memory `trace_path` requires the exact qualified symbol returned by `search_graph`; when a module lookup does not expose a nested function name, use the module-level caller/callee metadata instead of guessing the qualified name.

## 2027-01-01

- On this Mac, x86_64 Python can fail to launch the /usr/bin/make shim through xcrun even when native zsh succeeds. Use /Library/Developer/CommandLineTools/usr/bin/make directly for subprocess dry runs. Check optional paths with pathlib instead of unguarded zsh globs.
- When separating Make source roots, preserve the order of the user's module list. Splitting a filtered foreach into fixed additions can reorder EcuM and Dcm even when the default list is unchanged. Compare a reversed selection too.

## 2027-01-02

- Replay each source's Make compile command when checking StartApplication7 with Clang. The shared response file alone omits the private parts directories for Com_Unity.c and PduR_Unity.c and the per-file optimization for BrsMainStartup.c.
- When preparing a compile copy, check that gen/ is absent before moving a saved output tree into place. Compare the staged tree to the original and check the Make unit count before interpreting compiler errors.
- Wait for the full project copy to finish before starting validation. Require the expected module count and an empty load-failure list before interpreting a zero-error result.
- For SchM discovery, check both system IB files and the integration-wide Settings_Mcal.xml. A synchronization entry there can keep a peripheral active even when its own configuration is absent.
- AUTOSAR reference lists may omit INDEX for a single entry. When adding another reference, number both entries and check index uniqueness within the reference definition. Parameter maps must be iterated via values() when reading model objects.
- Wait for each generation group to finish before comparing the file inventory. Failed C compilations can still leave dependency files. Count header coverage from successful objects only and check any remaining headers separately.
