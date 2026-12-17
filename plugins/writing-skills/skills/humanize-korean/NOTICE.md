# Upstream provenance

- Source: https://github.com/epoko77-ai/im-not-ai
- Commit: 2b38e63cbb48ac23d2909bce6d8206e214f90b20 (2026-12-15)
- Upstream package version: 2.5.4. Rulebook annotations have their own versions.
- Checked: 2026-12-17
- License: MIT; see LICENSE.txt.

The entry point adapts the upstream Codex skill for the existing shared Codex/Claude
Code package. It adapts runtime wording and the status banner, and adds local execution
guards: preserve a raw original and previous chunk outputs before reruns, and
accept only self-generated manifests whose resolved paths stay inside RUN_DIR. The references
are copied from skills/humanize-korean/references with trailing whitespace removed
from one rulebook line. The ten runtime scripts are
materialized from the upstream install.sh RUNTIME_SCRIPTS list, rather than copying
repository-relative Codex launchers. The skill therefore runs after standalone
copy installation and does not depend on the upstream checkout.

The root skills/humanize-korean directory mirrors the plugin skill. Both copies
must be updated together. No global installer or shell hooks are run.
