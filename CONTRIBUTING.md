# 🛠️ Bring a small, repeatable problem

Useful contributions include processing fixes, clearer contracts, better examples and production lessons that apply across games.

For a bug, include the command, Python version, platform, a small fixture you can share, the observed output and the expected behaviour. Synthetic fixtures are welcome. Keep private project assets, credentials and local machine paths out of contributions.

For a code change, run:

```sh
python -m unittest discover -s tests -v
python scripts/check_package.py
python examples/run_demo.py --output work/contribution-demo
```

Add a regression test for changed processing behaviour. Preserve source files and existing outputs, keep generated art separate from deterministic processing, and document any manifest changes. Keep native engine adapters optional and give them an actual runnable example before describing them as supported.

For a skill change, describe the request it improves. Prefer a specific lesson over a universal rule drawn from one project's style. Technical tests don't establish visual or behavioural acceptance; record any real review separately.

Contributions are made under the repository's MIT licence. Third-party dependencies and sample art must keep their own attribution and compatible terms.
