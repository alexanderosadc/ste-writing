# Troubleshooting

| Error | Cause | Fix |
|---|---|---|
| `cannot load dictionary` | The checker cannot read the `--domain` dictionary or the `--glossary` file. The message gives the path and the reason | Use `software` or `parking`, or check the path of the glossary |
| `no files matched` | The wildcard matches no file | Check the wildcard, and use the full path |
| `No such file or directory` | The path is wrong | Check the path, and use the full path |
| `Is a directory` | The path is a folder | Use a wildcard, for example `"docs/**/*.md"` |
| `not valid UTF-8` | The file has a different text encoding | Save the file as UTF-8 |
| `ste_lint: --show needs a value` | An option has no value, or the value has the wrong type | Give the value, for example `--show 10` |
| Score above 2.5 | The text has many rule breaks | Run with `--show 10`. Fix each hit that has no reason to stay |
| A hit on a correct sentence | The checker is a heuristic | If the hit has a reason in "Hits that can stay" in `SKILL.md`, keep the sentence and report the reason |
