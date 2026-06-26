<div align="center">

# peakstar-suite

### Three check-ups, one overview: your AI readiness score

**Combine the DataReady, TrustLens and MCPGuard reports into one board-ready overview ｜ Zero dependencies ｜ Reads only the reports, never your raw data**

[繁體中文](README.md) ｜ [English](README.en.md)

`Python 3.11+` ｜ `MIT License` ｜ `0 dependencies` ｜ by [Peakstar](https://www.peakstargroup.com)

</div>

---

## What this is

Peakstar's three open-source check-ups each look at one facet:

| Tool | What it checks |
|------|----------------|
| [DataReady](https://github.com/peakstargroup/dataready-checker) | Whether your data is ready to feed AI |
| [TrustLens](https://github.com/peakstargroup/peakstar-trustlens) | Whether your AI answers are accurate |
| [MCPGuard](https://github.com/peakstargroup/peakstar-mcpguard) | Whether your agent is safe to connect |

`peakstar-suite` combines those three `report.json` files into **one "AI Readiness Overview"**: one score, three pillar lights, cross-pillar highlights, and a single next step. It turns scattered check-ups into one overview you can put in a board deck and bring to a consultant.

```bash
# Run the three tools first to produce their report.json files, then:
peakstar combine ./dataready/report.json ./trustlens/report.json ./mcpguard/report.json
# Or point at a folder holding the reports:
peakstar combine ./reports --open
```

One or two reports also work; the overview marks which pillars are "not assessed" and prompts you to complete them.

---

## Raw data stays on the client

This tool **reads only the `report.json` produced by each tool, and never touches your raw documents, AI endpoints, or configs**. The three tools themselves also run locally and send nothing out. The overview aggregates scores and findings, not your data.

---

## Usage

```bash
peakstar combine <report.json ...> [options]
```

| Option | Description | Default |
|--------|-------------|---------|
| `--out <dir>` | Report output directory | `./peakstar-overview` |
| `--lang zh\|en` | Report language | `zh` |
| `--format html,json` | Output formats | `html,json` |
| `--open` | Open the report when done | off |

---

## Develop and test

```bash
py -m unittest discover -s tests -t .
```

The shared report look comes from [peakstar-oss-common](https://github.com/peakstargroup/peakstar-oss-common), vendored under `peakstar_suite/_vendor/` so this tool stays dependency-free. Run `py scripts/sync_common.py` after updating it.

---

## License

MIT. See [LICENSE](LICENSE).

## About Peakstar

Peakstar: AI consulting and engineering delivery, focused on SME digital transformation in Taiwan and Japan. Business value first, honesty over promises.
[www.peakstargroup.com](https://www.peakstargroup.com)
