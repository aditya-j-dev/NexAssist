"""Load customer-visible sections from an approved NexBank source pack."""

import re
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import yaml

SECTION = re.compile(r"^## ([\w-]+): (.+)$", re.MULTILINE)


@dataclass(frozen=True)
class SourceSection:
    document_id: str
    section_id: str
    title: str
    text: str


def load_public_sections(
    root: Path, *, as_of: date | None = None
) -> tuple[SourceSection, ...]:
    """Exclude internal, draft, future-effective and overdue sources."""
    as_of = as_of or datetime.now(ZoneInfo("Asia/Kolkata")).date()
    manifest = yaml.safe_load((root / "manifest.yaml").read_text(encoding="utf-8"))
    public_root = (root / "public").resolve()
    sections = []
    seen = set()
    for source in manifest["sources"]:
        if (
            source.get("audience") != "public"
            or source.get("approval_status") != "approved"
            or source.get("retrieval_eligibility") is not True
        ):
            continue
        effective = date.fromisoformat(str(source["effective_date"]))
        review_by = date.fromisoformat(str(source["review_by"]))
        if not effective <= as_of <= review_by:
            continue
        path = (root / source["path"]).resolve()
        if not path.is_relative_to(public_root) or path.suffix != ".md":
            raise ValueError("Eligible sources must be Markdown under public/")
        document_id = source["document_id"]
        markdown = path.read_text(encoding="utf-8")
        headings = list(SECTION.finditer(markdown))
        if not headings:
            raise ValueError(f"No indexed sections in {document_id}")
        for index, heading in enumerate(headings):
            section_id, title = heading.groups()
            end = headings[index + 1].start() if index + 1 < len(headings) else len(markdown)
            body = markdown[heading.end():end].strip()
            if not body or not section_id.startswith(f"{document_id}-") or section_id in seen:
                raise ValueError(f"Invalid or duplicate section {section_id}")
            seen.add(section_id)
            sections.append(SourceSection(document_id, section_id, title, body))
    return tuple(sections)
