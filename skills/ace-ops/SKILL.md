---
name: ace
description: Operates IBM App Connect Enterprise (ACE) 13.0.9.0 on deskmini — install, integration node/server lifecycle, BAR deploy, credentials, diagnostics. Use when installing ACE, creating/starting/stopping integration nodes or servers, deploying BAR files, or debugging ACE message flows.
---

# IBM App Connect Enterprise on deskmini

## Environment

- **Install:** shared install at `/opt/IBM/ace-13.0.9.0`, work path `/var/mqsi` (created by `ace accept license --make-registry-global`)
- **User:** `philip` must be in the `mqbrkrs` group; re-login after `usermod -aG mqbrkrs`
- **Profile before any `mqsi*`/`ibmint`/`mqs*` command:**
  ```bash
  . /opt/IBM/ace-13.0.9.0/server/bin/mqsiprofile
  ```
  Every new shell needs this; commands fail with "command not found" or environment errors without it.
- **Docs:** command reference <https://www.ibm.com/docs/en/app-connect/13.0.x?topic=reference-app-connect-enterprise-commands>; per-command help via `<cmd> -?` or `ibmint help <verb> <noun>`
- **Spec:** `docs/ace-spec.md` in this repo

## Command families

Two CLI generations coexist. Prefer `ibmint` (verb-first, pipeline-friendly) for new work; `mqsi*` commands still work and appear in older docs.

| Family | Commands |
|--------|----------|
| Install/license | `ace accept license`, `ace` (misc install tasks) |
| Node lifecycle | `ibmint create/delete/start/stop node` (old: `mqsicreatebroker`, `mqsideletebroker`, `mqsistart`, `mqsistop`) |
| Server lifecycle | `ibmint create/delete/start/stop server` (old: `mqsicreateexecutiongroup`, `mqsideleteexecutiongroup`) |
| Build & deploy | `ibmint package`, `ibmint deploy`, `ibmint apply overrides`, `ibmint generate overrides` (old: `mqsipackagebar`, `mqsideploy`, `mqsibar`, `mqsicreatebar`) |
| Credentials/vault | `ibmint set/display/export/import credentials`, `ibmint create/delete vault` (old: `mqsicredentials`, `mqsisetdbparms`, `mqsivault`) |
| SSL | `ibmint set/display admin-ssl`, `ibmint set/display httpsconnector-ssl` |
| Properties | `mqsireportproperties`, `mqsichangeproperties` |
| Diagnostics | `mqsilist`, `mqsichangetrace`, `mqsireporttrace`, `mqsicvp` (connectivity/benchmark test), `mqsiexplain` (decode BIP messages) |
| Monitoring/stats | `mqsichangeflowmonitoring`, `mqsichangeflowstats`, `ibmint start/stop flow-statistics` |
| Migration | `ibmint extract node`, `ibmint extract server` (from IIB 10 / ACE 11–12) |
| System check | `mqsisystemreport` (verifies OS meets requirements) |

## Common workflows

### Create and run a node + server (headless smoke test)

```bash
. /opt/IBM/ace-13.0.9.0/server/bin/mqsiprofile
ibmint create node MYNODE
ibmint start node MYNODE          # required before creating a server on it
ibmint create server MYSERVER --integration-node MYNODE
ibmint start server MYNODE --server MYSERVER
mqsilist                          # confirm Running
ibmint stop server MYNODE --server MYSERVER
ibmint delete server MYNODE --server MYSERVER
ibmint stop node MYNODE
ibmint delete node MYNODE
```

### Deploy a BAR file

```bash
ibmint deploy --bar flow.bar --server MYNODE/MYSERVER
# or with property overrides:
ibmint generate overrides --bar flow.bar --output overrides.yml   # edit, then:
ibmint deploy --bar flow.bar --server MYNODE/MYSERVER --overrides overrides.yml
```

### Resource credentials (DB passwords, etc.)

Store in the ACE vault, never in flow files or the repo:

```bash
ibmint create vault
ibmint set credential --service mydb --type basicAuth --user appuser --password-prompt
```

### Trace a failing flow

```bash
mqsichangetrace MYNODE -k default -l info -f all   # enable
# reproduce, then read logs under /var/mqsi/nodes/MYNODE/log/
mqsichangetrace MYNODE -k default -l none           # disable when done
```

## Gotchas

- `ace accept license` syntax changed in **13.0.8** — use the `ace` command form, not the old imbscl flow; older blog posts and docs snippets may show stale syntax.
- The installing user is **not** auto-added to `mqbrkrs`; add manually and re-login.
- Usage statistics can only be disabled at first license acceptance (`--disable-usage-statistics`); afterwards use `ibmint modify installation`.
- `mqsicreateconfigurableservice` is deprecated — configurable services are replaced by policies.
- Toolkit is a GUI (Eclipse) app — needs a desktop session; all CLI workflows above work headlessly. Launcher: `/opt/IBM/ace-13.0.9.0/tools/eclipse` (no `.desktop` file is installed). On deskmini, `ace-toolkit` (in `~/.local/bin/`) launches it with the profile sourced and returns the shell.
- `mqsi*`/`ibmint` commands need an **active** `mqbrkrs` group membership — after `usermod`, existing shells fail with `BIP2164E ... Permission denied` on `/var/mqsi/registry`. Re-login, or test with `sg mqbrkrs -c '...'`.
- `ibmint create server` takes the node via `--integration-node <nodeName>`, not `--server`; and the node must already be **running** (`ibmint start node`) or it fails with `BIP8835E: Unable to communicate with Integration node`.
- Toolkit's embedded browser (Welcome/Tutorials pages) needs `libwebkit2gtk-4.1-0` — Ubuntu 24.04 dropped the 4.0 bindings the error message names.
- There is no `mqsver` command; confirm the version via `mqsilist` or sourcing `mqsiprofile` (prints `MQSI 13.0.9.0`).