import io
import re
from pathlib import Path

from attr import Factory, dataclass

from .cover import Cover


@dataclass(slots=True)
class Book:
    identifier: str = ""
    title: str = ""
    cover: str = ""
    language: str = "en"
    authors: list[str] = Factory(list)

    def apply(self, ebook):
        ebook.set_identifier(self.identifier)
        ebook.set_title(self.title)
        ebook.set_language(self.language)

        for a in self.authors:
            ebook.add_author(a)

        if self.cover or self.title:
            image_path = str(self.cover) if self.cover else ""
            rendered = Cover(title=self.title, image=image_path).render()
            buffer = io.BytesIO()
            rendered.save(buffer, format="PNG")
            raw_stem = Path(image_path).stem if image_path else "book"
            stem = re.sub(r"[^A-Za-z0-9._-]+", "_", raw_stem).strip(".") or "book"
            ebook.set_cover(f"cover_{stem}.png", buffer.getvalue())

    def fill(self, sources):
        if not self.cover:
            p = [str(i) for i in sources if Path(i).suffix.lower() in SUFFIXES]
            self.cover = p[0] if p else ""

        head = Path(sources[0])
        if not self.title:
            self.title = head.name
            if len(sources) > 1:
                self.title += ", ..."


SUFFIXES = ".jpeg", ".jpg", ".png"
