# Troubleshooting

| Error | Cause | Fix |
|---|---|---|
| `cannot load dictionary` | The `--domain` name has no file `references/dictionary-<name>.md` | Use `software` or `parking`, or check the spelling |
| `no files matched` | The path or glob matches no file | Check the path, and use the full path |
| `ste_lint: --show needs a value` | An option has no value, or the value has the wrong type | Give the value, for example `--show 10` |
| Score above 2.5 | The text has many rule breaks | Run with `--show 10`. Fix each hit that has no reason to stay |
| A hit on a correct sentence | The checker is a heuristic | If the hit has a reason in "Hits that can stay" in `SKILL.md`, keep the sentence and report the reason |
