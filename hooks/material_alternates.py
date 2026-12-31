"""Keep Material's alternate-site navigation separate from alternate file formats."""

from fnmatch import fnmatchcase

from mkdocs.exceptions import ConfigurationError

REVIEW_HINT = "Review the sitemap workaround in hooks/material_alternates.py and docs/overrides/main.html together."


def on_files(files, *, config):
    # Material 9.8.2 setupAlternate() resolves sitemap.xml against every matching
    # href. A nested Markdown URL is a file, not an alternate site's base URL.
    bundles = [f for f in files if fnmatchcase(f.src_uri, "assets/javascripts/bundle.*.min.js")]
    if len(bundles) != 1:
        raise ConfigurationError(f"Expected one Material JS bundle, found {len(bundles)}. {REVIEW_HINT}")
    bundle = bundles[0]
    source = bundle.content_bytes
    selector = b'"link[rel=alternate]"'
    matches = source.count(selector)
    if matches != 1:
        raise ConfigurationError(f"Expected one Material alternate selector, found {matches}. {REVIEW_HINT}")

    # Change only MkDocs' in-memory copy, never the installed theme or the HTML metadata.
    bundle.content_bytes = source.replace(selector, b'"link[rel=alternate][hreflang]"')
    config.extra["material_bundle_path"] = bundle.src_uri
