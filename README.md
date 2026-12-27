# doc-extraction-lite

A tiny, dependency-free Python field extractor: point it at a plain-text bid notice and get structured JSON back.

Product page: **https://1ouxilisi.github.io/doc-extraction-lite/**

This is the free **lite edition** of the Python Document Extraction Toolkit — one script, one template, five fields, standard library only.
The full toolkit (three templates, CSV output, batch mode, `.docx` / `.pdf` loaders, amount normalization) is **not on sale yet**. [Comment on the launch-notifications issue](https://github.com/1ouxilisi/doc-extraction-lite/issues/1) or star/watch this repository to be notified when it goes live.

## Quick start

```bash
python3 mini_extract.py sample_notice.txt
```

Python 3.9+. No `pip install`.

Output for the bundled sample (`sample_output.json`):

```json
{
  "data": {
    "project_name": "2026年办公电脑及外设批量采购项目",
    "purchaser": "某机关事务服务中心",
    "budget": "48.6万元",
    "deadline": "2026年12月18日 15:00",
    "contact_person": "王老师"
  },
  "meta": {
    "field_count": 5,
    "matched_count": 5,
    "missing_required": []
  }
}
```

(All names, numbers and values in the sample are fictional demo data.)

## How it works

`fields.sample.json` defines the fields. Each entry has a `key`, a human-readable `label`, a `required` flag, and a list of regex `patterns` that are tried in order — first match wins:

```json
{
  "key": "budget",
  "label": "预算金额",
  "required": false,
  "patterns": [
    "预算金额[：:]\\s*([0-9.,]+\\s*(?:万元|元|万)?)",
    "采购预算[：:]\\s*([0-9.,]+\\s*(?:万元|元|万)?)",
    "预算[：:]\\s*([0-9.,]+\\s*(?:万元|元|万)?)"
  ]
}
```

- `data` holds the extracted values.
- `meta.missing_required` lists required fields that did not match — so a gap shows up instead of quietly passing as an empty value.

To add a field, add one object to the `fields` array. No code changes:

```json
{
  "key": "project_no",
  "label": "项目编号",
  "required": false,
  "patterns": ["项目编号[：:]\\s*(.+)", "采购编号[：:]\\s*(.+)"]
}
```

## Lite vs full

| | Lite (this repo) | Full toolkit — USD 12.90 |
| --- | --- | --- |
| Field templates | 1 (bid notice, 5 fields) | 3 (bid 9 fields, contract 8, report 6) |
| Output | JSON to stdout | JSON and CSV (Excel-friendly, BOM) |
| Batch a folder | — | yes (`run_batch.py`) |
| Amount normalization | — | 万元 / 亿元 → number, raw text kept |
| `.docx` / `.pdf` | — | optional loaders included |
| README language | English | Chinese |

**Full toolkit is not on sale yet** — [comment on issue #1](https://github.com/1ouxilisi/doc-extraction-lite/issues/1) for launch notifications, or watch this repository for the launch link.

## Honest limits

- Rule-based extraction is tied to wording. If your documents say 采购人 in one place and 甲方 in another, both have to be in `patterns`. Sample-check the output before relying on it.
- The bundled patterns target Chinese-language documents (Chinese field labels, 万元 / 元 amounts).
- Free-form prose is a bad fit. This is for documents with predictable labels.
- Not a replacement for human review. All sample documents and outputs are fictional demo data.

## License

MIT — see [LICENSE](LICENSE).
