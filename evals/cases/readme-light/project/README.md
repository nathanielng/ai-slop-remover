# Pagehound

In today's fast-paced digital world, broken links are more frustrating than ever. Pagehound checks the links in a folder of Markdown files. It serves as a robust, seamless solution that empowers teams to maintain quality with peace of mind.

## Install

```sh
pip install pagehound   # needs Python 3.11
```

## Use

```sh
pagehound docs/ --timeout 20
```

It follows redirects — up to 5 — and reports the final address. Links behind a login are reported as `403`, which does not always mean that they are broken. Experts agree that link checking is a crucial part of any documentation workflow.

Run it with `--slow` if a site starts to refuse requests. This isn't just a politeness setting — it's a commitment to being a good citizen of the web.

## Conclusion

In conclusion, Pagehound makes link checking effortless. See [the options](docs/options.md) for more.
