import shutil
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path

import frontmatter
import htmlmin
import markdown
from jinja2 import Environment, FileSystemLoader, select_autoescape

CONTENT = Path("content")
TEMPLATES = Path("templates")
STATIC = Path("static")
OUTPUT = Path("_site")
NOW = datetime.now()

md = markdown.Markdown(
    extensions=["fenced_code", "tables", "markdown_mermaidjs", "codehilite"],
    extension_configs={"codehilite": {"linenos": "inline"}},
)


def render_markdown(text: str) -> str:
    md.reset()
    return md.convert(text)


env = Environment(
    loader=FileSystemLoader(TEMPLATES),
    autoescape=select_autoescape(["html"]),
)
env.filters["markdown"] = render_markdown


@dataclass(frozen=True)
class Page:
    slug: str
    title: str
    body: str = ""
    source: Path = Path()
    category: str = "page"
    published_at: datetime | None = None
    template: str = "page.html"
    metadata: dict[str, object] = field(default_factory=dict, repr=False)

    @classmethod
    def from_file(cls, source: Path, category: str) -> "Page":
        post = frontmatter.load(source)
        meta: dict[str, object] = dict(post.metadata)

        raw_slug = meta.get("slug")
        slug = str(raw_slug) if raw_slug else source.stem

        raw_title = meta.get("title")
        title = str(raw_title) if raw_title is not None else slug.replace("-", " ")

        raw_date = meta.get("published_at")
        published_at: datetime | None = None
        if isinstance(raw_date, datetime):
            published_at = raw_date
        elif isinstance(raw_date, date):
            published_at = datetime.combine(raw_date, datetime.min.time())
        elif raw_date is not None:
            raise ValueError(f"Invalid date in {source}: {raw_date!r}")

        return cls(
            slug=slug,
            title=title,
            body=post.content,
            source=source,
            category=category,
            published_at=published_at,
            metadata=meta,
        )

    @property
    def destination(self) -> Path:
        if self.category == "page":
            return Path(self.slug, "index.html")
        if self.published_at is None:
            return Path(self.category, self.slug, "index.html")
        return Path(
            self.category, f"{self.published_at:%Y-%m-%d}-{self.slug}", "index.html"
        )

    @property
    def url(self) -> str:
        parent = self.destination.parent.as_posix()
        return "/" if parent == "." else f"/{parent}/"


@dataclass(frozen=True)
class ListPage(Page):
    pages: tuple[Page, ...] = ()
    category: str = "list"
    template: str = "listing.html"

    @property
    def destination(self) -> Path:
        return Path("index.html") if self.slug == "" else Path(self.slug, "index.html")


def load_pages(content_dir: Path = CONTENT) -> list[Page]:
    if not content_dir.exists():
        return []

    pages: list[Page] = []

    def add_if_published(source: Path, category: str) -> None:
        page = Page.from_file(source, category=category)
        if page.metadata.get("draft") is True:
            return
        pages.append(page)

    for source in sorted(content_dir.glob("*.md")):
        add_if_published(source, category="page")

    for folder in sorted(content_dir.iterdir()):
        if not folder.is_dir() or folder.name == "drafts":
            continue
        for source in sorted(folder.rglob("*.md")):
            add_if_published(source, category=folder.name)

    return pages


def by_category(pages: list[Page], *categories: str) -> tuple[Page, ...]:
    allowed = set(categories)
    matched = [p for p in pages if p.category in allowed]
    return tuple(
        sorted(matched, key=lambda p: p.published_at or datetime.min, reverse=True)
    )


def render_page(page: Page, output_dir: Path = OUTPUT) -> None:
    context: dict[str, object] = {"title": page.title, "page": page}
    if isinstance(page, ListPage):
        context["pages"] = page.pages

    html = env.get_template(page.template).render(**context, now=NOW)
    out = output_dir / page.destination
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(
        htmlmin.minify(html, remove_optional_attribute_quotes=False), encoding="utf-8"
    )


def copy_static(static_dir: Path = STATIC, output_dir: Path = OUTPUT) -> None:
    if not static_dir.exists():
        return
    shutil.copytree(static_dir, output_dir / static_dir.name, dirs_exist_ok=True)


def build(
    content_dir: Path = CONTENT,
    static_dir: Path = STATIC,
    output_dir: Path = OUTPUT,
) -> None:
    if output_dir.exists():
        shutil.rmtree(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    content_pages = load_pages(content_dir)
    posts = by_category(content_pages, "blog")
    tils = by_category(content_pages, "til")
    feed = by_category(content_pages, "blog", "til")

    lists: list[Page] = [
        ListPage(slug="", title="home", pages=feed[:5], template="home.html"),
        ListPage(slug="blog", title="blog", pages=posts),
        ListPage(slug="til", title="til", pages=tils),
        ListPage(slug="archive", title="archive", pages=feed),
    ]

    for page in [*lists, *content_pages]:
        render_page(page, output_dir)

    copy_static(static_dir, output_dir)

    print(
        f"Built {len(content_pages)} content pages and {len(lists)} list pages in {output_dir}/"
    )


if __name__ == "__main__":
    build()
