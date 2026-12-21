# ACE Version References

## Purpose
This document centralizes version-specific IBM App Connect Enterprise (ACE) references used by the ACE Flowpilot skills.

## When to use
Use this document whenever a task depends on schema validation, project structure differences, or other version-specific ACE behavior.

### Detecting the ACE Toolkit version
If the user has requested a task that depends on locating a file or a command which is part of an ACE installation, first try to detect to see if this skill is being used within a shell or terminal session launched from within an instance of the ACE Toolkit:
1. Starting from the current shell process, walk up the chain of parent processes until you find the ACE Toolkit process. It is the process whose command line contains com.ibm.etools.msgbroker.tooling.ide. On Windows, its executable is also named toolkit_<version>.exe, for example toolkit_13_0_9_0.exe.
2. Take the Toolkit's executable path and read the ACE install location and version from it. On Windows, for example, C:\Program Files\IBM\ACE\13.0.9.0\tools\toolkit_13_0_9_0.exe gives the install root C:\Program Files\IBM\ACE\13.0.9.0 and the version 13.0.9.0.
3. Use the install root to build any paths you need, such as the schema folders under common/schemas. Don't use a hard-coded version.    
4. If no Toolkit process is found, for example because the shell was started outside the Toolkit, do not guess. Ask the user which ACE version they are using.
5. Tell the user which version you detected and how, so they can correct it.

## Supported version references
The current skill content was originally authored with ACE 13 schema paths in mind. Version-specific references should be maintained here rather than embedded throughout other files.

## Schema locations

### Message Flow schema
- MessageFlow.xsd and MessageFlowUI.xsd are schemas provided as part of the ACE product install that can help you use correct syntax when creating `.msgflow` files
- The XSD files can be found in the ACE installation at `<ACE Install Location>/common/schemas/MessageFlow'
- For example the location within the default install location on Windows is `C:\Program Files\IBM\ACE\13.0.M.F\common\schemas\MessageFlow` where M represents the ACE Modification release number and F represents the ACE Fixpack release number such as `13.0.9.0` In general pick the latest available release, and therefore the directory with the highest available number M.
- For example the location within the default install location on Linux is `/opt/IBM/ace-13.0.M.F/common/schemas/MessageFlow` where M represents the ACE Modification release number and F represents the ACE Fixpack release number such as `13.0.9.0` In general pick the latest available release, and therefore the directory with the highest available number M.
- For example the location within the default install location on MacOS is `/Applications/IBM App Connect Enterprise 13.0.M.F/common/schemas/MessageFlow` where M represents the ACE Modification release number and F represents the ACE Fixpack release number such as `13.0.9.0` In general pick the latest available release, and therefore the directory with the highest available number M.
- If you do not have access to the XSD files you should ask the user to provide them from the above location.

### Policy schema
- Policy.xsd schema is provided as part of the ACE product install and can help you use correct syntax when creating `.policyxml` files
- This XSD file can be found in the ACE installation at `<ACE Install Location>/common/schemas/Policy'
- For example the location within the default install location on Windows is `C:\Program Files\IBM\ACE\13.0.M.F\common\schemas\Policy` where M represents the ACE Modification release number and F represents the ACE Fixpack release number such as `13.0.9.0` In general pick the latest available release, and therefore the directory with the highest available number M.
- For example the location within the default install location on Linux is `/opt/IBM/ace-13.0.M.F/common/schemas/Policy` where M represents the ACE Modification release number and F represents the ACE Fixpack release number such as `13.0.9.0` In general pick the latest available release, and therefore the directory with the highest available number M.
- For example the location within the default install location on MacOS is `/Applications/IBM App Connect Enterprise 13.0.M.F/common/schemas/Policy` where M represents the ACE Modification release number and F represents the ACE Fixpack release number such as `13.0.9.0` In general pick the latest available release, and therefore the directory with the highest available number M.
- If you do not have access to the XSD file you should ask the user to provide it from the above location.

## ACE command-line environment (mqsiprofile)
Before running any ACE command-line (`mqsi*`) command from a shell — for example `mqsicreatebroker`, `mqsicreateexecutiongroup`, `mqsideploy`, `mqsistart`, `mqsistartmsgflow`, `mqsipackagebar`, `mqsichangeproperties` — the shell must be set up first by sourcing the profile script from the ACE installation:

- Linux: `source <ACE Install Location>/server/bin/mqsiprofile` (for example `/opt/IBM/ace-13.0.9.0/server/bin/mqsiprofile`)
- Windows: `<ACE Install Location>\server\bin\mqsiprofile.cmd`
- macOS: `source <ACE Install Location>/server/bin/mqsiprofile`

Without it, the commands fail with shared-library errors such as `libImbCmdLib.so: cannot open shared object file` or `libicuuc.so.78 => not found`, or terminate with `ImbRecoverableException`. Do not try to work around this by setting `LD_LIBRARY_PATH` manually — always use `mqsiprofile`.

Note that each shell invocation is a fresh process: if you run several `mqsi*` commands in separate non-interactive shell calls, source `mqsiprofile` at the start of each one (for example `source /opt/IBM/ace-13.0.M.F/server/bin/mqsiprofile && mqsicreatebroker ...`).

## Command-line tools — prefer `ibmint` over `mqsi*`
When a task requires running an ACE command-line action (building, packaging, deploying, creating or managing servers/nodes, vaults, SSL settings, etc.), you MUST prefer the `ibmint` commands over the legacy `mqsi*` commands.

- The `ibmint` commands provide a simplified, verb-first command-line interface for automating administrative actions and are the recommended interface in ACE 13. Reference: https://www.ibm.com/docs/en/app-connect/13.0.x?topic=commands-ibmint
- The legacy `mqsi*` commands (for example `mqsicreatebar`, `mqsipublishproject`, `mqsicreateworkdir`, `mqsicreateexecutiongroup`, `mqsisever`, `mqsicreatebroker`, `mqsistartmsgflow`, `mqsichangeproperties`, `mqsistart`/`mqsistop`) are deprecated in favour of the `ibmint` equivalents. Do not suggest or generate `mqsi*` commands when an `ibmint` command exists for the same purpose.
- Common replacements:
  - `mqsicreatebar` / `mqsipublishproject` → `ibmint package` / `ibmint deploy`
  - `mqsicreateworkdir` → `ibmint deploy` (with `--output-work-directory`)
  - `mqsicreateexecutiongroup` → `ibmint create server`
  - `mqsicreatebroker` → `ibmint create node`
  - `mqsistart` / `mqsistop` (execution group) → `ibmint start server` / `ibmint stop server`
- `ibmint` is available in the ACE installation `server/bin` directory, in the same command environment initialised by `mqsiprofile` (see [`skills/shared/test-cases.md`](test-cases.md) for how to set up the command environment).
- A return code of 0 indicates success and 1 indicates failure. Use `ibmint help` or `ibmint <command> --help` to discover available commands and their parameters rather than guessing.
- If you must use an `mqsi*` command because no `ibmint` equivalent exists, say so explicitly and explain why.

## Rules
- Do not hard-code ACE schema locations in multiple documents when a reference to this file is sufficient.
- When validating node `xmi:type` values, use the Message Flow schema applicable to the user's ACE version.
- When validating policy XML content, use the Policy schema applicable to the user's ACE version.

## Related files
- [`skills/shared/message-flow-rules.md`](message-flow-rules.md)
- [`skills/shared/node-types.md`](node-types.md)
- [`skills/shared/policy-projects.md`](policy-projects.md)

## Maintenance notes
- Add new ACE versions here as they are validated.
- If a later ACE version changes schema locations or node type names, document those differences here.
