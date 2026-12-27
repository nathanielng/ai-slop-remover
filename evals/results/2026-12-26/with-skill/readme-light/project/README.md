# Pagehound

Pagehound checks the links in a folder of Markdown files.

## Install

```sh
pip install pagehound   # needs Python 3.11
```

## Use

```sh
pagehound docs/ --timeout 20
```

It follows redirects — up to 5 — and reports the final address. Links behind a login are reported as `403`, which does not always mean that they are broken.

Run it with `--slow` if a site starts to refuse requests.

See [the options](docs/options.md) for more.
