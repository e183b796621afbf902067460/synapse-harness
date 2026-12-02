.PHONY: .uv
.uv:
	@uv --version || { echo "Please install uv: https://docs.astral.sh/uv/getting-started/installation/ (>=0.11.1)"; exit 1; }

.PHONY: sync
sync: .uv
	uv sync --all-extras --all-packages --refresh
