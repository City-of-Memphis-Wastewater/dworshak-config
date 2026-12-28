# Changelog

All notable changes to this project will be documented in this file.

The format is (read: strives to be) based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

---

## [0.2.9] – 2026-12-28
### Changed:
- Add linting deps, flake8, black, isort, and pyright.

---

## [0.2.8] – 2026-06-04
### Changed:
- Implement new logging approach for the CLI application, using logging_setup.configure_logging_for_application()
- Remove redundant debug and verbose flags from each CLI command.
- Ensure uv extra deps for github runners.

---

## [0.2.7] – 2026-05-07
### Fixed:
- Removed check that path arg exists yet in order to use arg instead of fallback during DworshakConfig.__init__()

---

## [0.2.6] – 2026-04-06
### Added:
- `uv add json-repair`, for auto-healing.
- Add `DWORSHAK_CONFIG_AUTO_HEAL_JSON` env var to trigger auto-healing of JSON structures.
- Wire up "auto_heal" arg for DworshakConfig instantiation, but don't bother calling it from the CLI. The env var is fine for now.  

---

## [0.2.5] – 2026-03-06
### Changed:
- Stabilized clarity between stderr and stdout.
- Update helptree and change reference in README.md.

---

## [0.2.4] – 2026-02-27
### Changed:
- list cli command now shows a third column with the value, ans ahow the path.
- __main__.py now references cli_argparse.py rather than cli_stdlib.py. Continue to referwnce cli.py, not cli_typer.py.

### Added:
- spec.py as a means to feed cli_argparse.py and cli_typer.py. The purpose of this is to reduce the maintenance burden for argparse based cli_stdlib.py. But cli_typer.py does not yet meet the quality of cli.py.

---

## [0.2.3] – 2026-02-26
### Fixed:
- Add overwrite argment to DworshakConfig.set().

---

## [0.2.2] – 2026-02-16
### Changed:
- Adjust CLI to follow standard of required positionals, optional flag tweaks, and no prompting.

---

## [0.2.1] – 2026-02-13
### Changed:
- Renmaing: onfigManager -> DworshakConfig. manager -> config_mngr

---

## [0.1.7] – 2026-02-12
### Changed:
- Make typer an optional dependency group.

---

## [0.1.6] – 2026-02-12
### Changed:
- Update README
- typer / rich are now optional deps
- cli.py stabilized.
- Dead code removed from dworshak_config.py

### Added:
- cli_stdlib.py

---

## [0.1.5] – 2026-02-12
### Added:
- README

---

## [0.1.4] – 2026-02-12
### Added:
- Add build artifact upload from publish.yml to release.

---

## [0.1.3] – 2026-02-12
### Changed:
- Dynamic versioning from VERSION file.
- Initial release to PyPI.


