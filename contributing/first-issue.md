# Choose your first HorneroOS issue

Pick an area you can test locally. A `good first issue` has a self-contained
scope and clear checks. A `help wanted` issue can be larger. Before starting,
read the full discussion and check linked pull requests so you don't duplicate
another contribution.

Run the commands below from the root of the repository you choose. Read that
repository's setup instructions first. In the website repository, `npm ci`
installs the packages from its lockfile.

## docs

Handbook fixes and English or Spanish documentation. See the [starter issues](https://github.com/HorneroOS/docs/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22)
and [help wanted issues](https://github.com/HorneroOS/docs/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22help%20wanted%22).

```sh
python3 scripts/check-horneroctl-refs.py && python3 scripts/check-i18n-links.py
```

## website

Web copy, translations and release data. See the [starter issues](https://github.com/HorneroOS/website/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22)
and [help wanted issues](https://github.com/HorneroOS/website/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22help%20wanted%22).

```sh
npm ci && npm run data:check && npm run check:truth && npm run check:i18n
```

## plugins

PluginKit manifests, docs and QML extensions. See the [starter issues](https://github.com/HorneroOS/plugins/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22)
and [help wanted issues](https://github.com/HorneroOS/plugins/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22help%20wanted%22).

```sh
python3 scripts/validate_plugins.py && python3 scripts/gen_catalog.py --check
```

## config

Desktop defaults, themes and configuration tests. See the [starter issues](https://github.com/HorneroOS/config/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22good%20first%20issue%22)
and [help wanted issues](https://github.com/HorneroOS/config/issues?q=is%3Aissue%20is%3Aopen%20label%3A%22help%20wanted%22).

```sh
python3 tests/test_signal_render.py
```

For the CLI, shell, installer and other repositories, see the shared
[first-PR guide](https://github.com/HorneroOS/.github/blob/main/governance/docs/first-pr.md).
It also explains verification, PR titles and review ownership across the
organization.
