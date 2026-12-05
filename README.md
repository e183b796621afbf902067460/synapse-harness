## Quickstart

### Installing synapse-harness

```bash
uvx --from "git+https://github.com/e183b796621afbf902067460/synapse-harness.git#subdirectory=scripts/install" python -m install.__main__
```

That one command clones the repository into `~/.local/share/synapse-harness`, creates `.pax` there
for Pax's own databases, and writes a `synapse-harness` launcher into `~/.local/bin`. Run it again
to update: it fast-forwards the existing checkout instead of cloning again.

It needs `git` and [`uv`](https://docs.astral.sh/uv/getting-started/installation/); `uvx` is part of
`uv`. Read [`scripts/install`](scripts/install) if you prefer to know exactly what it does.

Set the API key in the checkout's `.env`, which git does not track, before the first run, then start it from any project directory:

```bash
synapse-harness
```

Pax asks whether you trust a folder the first time you open it interactively; it does not gate
running, only whether that folder's own instruction files reach the model as your words.

## License

See [LICENSE](LICENSE) file for details.
