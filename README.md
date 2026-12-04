## Quickstart

### Installing synapse-harness

```bash
curl -fsSL https://raw.githubusercontent.com/e183b796621afbf902067460/synapse-harness/master/install.sh | bash
```

The script clones this repository into `~/.local/share/synapse-harness` and puts a
`synapse-harness` command on your `PATH`. Run the same command again to update: it pulls the
latest changes into the existing clone. Set `SYNAPSE_HARNESS_DIR` or `SYNAPSE_HARNESS_BIN_DIR` to
install somewhere else.

It needs `git` and [`uv`](https://docs.astral.sh/uv/getting-started/installation/). Read
[install.sh](install.sh) first if you prefer to know exactly what it does: it only clones and
writes one launcher script.

Set the API key in the checkout's `.env`, which git does not track, before the first run:

```bash
printf 'api_key=sk-...\n' > ~/.local/share/synapse-harness/src/abc-orchestrator/.env
```

Then start it from any project directory:

```bash
synapse-harness                                                   # interactive
synapse-harness -p "What is 6 multiplied by 7? Use the tool."     # one turn, answer only
```

Pax asks whether you trust a folder the first time you open it interactively; it does not gate
running, only whether that folder's own instruction files reach the model as your words.

### Configuring the Pi Agent
Configure all the providers and models you're going to use with Pi Agent: set your API key in `auth.json` for OpenRouter (if needed) or any other different providers, then move `auth.json` to `~/.pi/agent/auth.json`. Set preffered model as default, then use Pi.

### Using the Pi Agent
You can simply run your Pi Agent in [trust mode](https://docs.pi.dev/latest/security#how-pi-chooses-a-trust-decision) in cloned repo:
```bash
pi -a
```

## License

See [LICENSE](LICENSE) file for details.
