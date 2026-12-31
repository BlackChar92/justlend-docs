"""Keep Material's alternate-site navigation separate from alternate file formats."""

from fnmatch import fnmatchcase

from mkdocs.exceptions import ConfigurationError


def on_files(files, *, config):
    # Material 9.8.2 setupAlternate() resolves sitemap.xml against every matching
    # href. A nested Markdown URL is a file, not an alternate site's base URL.
    bundles = [f for f in files if fnmatchcase(f.src_uri, "assets/javascripts/bundle.*.min.js")]
    if len(bundles) != 1:
        raise ConfigurationError("Expected one Material JS bundle; review the alternate sitemap workaround.")
    bundle = bundles[0]
    source = bundle.content_bytes
    selector = b'"link[rel=alternate]"'
    if source.count(selector) != 1:
        raise ConfigurationError("Material's alternate selector changed; review or remove the sitemap workaround.")

    # Change only MkDocs' in-memory copy, never the installed theme or the HTML metadata.
    bundle.content_bytes = source.replace(selector, b'"link[rel=alternate][hreflang]"')
    config.extra["material_bundle_path"] = bundle.src_uri
