"""Botones de acción para páginas generadas desde notebooks."""

from mkdocs.config.defaults import MkDocsConfig


def on_page_markdown(
    markdown: str,
    *,
    page,
    config: MkDocsConfig,
    files,
) -> str:
    src = getattr(page.file, "src_path", "")
    if not src.endswith(".ipynb"):
        return markdown

    extra = config.get("extra", {})
    buttons: list[str] = []

    colab = extra.get("colab")
    if colab and colab.get("user") and colab.get("repo"):
        branch = colab.get("branch", "main")
        url = (
            "https://colab.research.google.com/github/"
            f"{colab['user']}/{colab['repo']}/blob/{branch}/{src}"
        )
        buttons.append(
            f'<a class="md-button md-button--primary" href="{url}">'
            "Abrir en Colab</a>"
        )

    raw_base = extra.get("raw_base")
    download_url = f"{raw_base.rstrip('/')}/{src}" if raw_base else src
    buttons.append(
        f'<a class="md-button" href="{download_url}">Descargar .ipynb</a>'
    )

    banner = (
        '<div class="notebook-actions" style="margin:0 0 1rem 0">\n'
        + "\n".join(buttons)
        + "\n</div>\n\n"
    )
    return banner + markdown
