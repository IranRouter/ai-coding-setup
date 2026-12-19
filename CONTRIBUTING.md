# Contributing

Thanks for helping keep these coding-tool configs accurate!

1. Never commit real API keys; keep templates using environment variables or secret placeholders.
2. Add or update unit tests in `tests/test_check_setup.py` for any new tool template or checker rule.
3. Run offline checks locally before opening a PR:
   ```bash
   python3 -m unittest discover -s tests -v
   python3 scripts/check_setup.py \
     --anthropic-base-url https://iranrouter.com/anthropic \
     --config claude-code/settings.json.example \
     --config opencode/opencode.json.example \
     --config codex/config.toml.example
   ```
4. Link only to verified official IranRouter documentation pages.
