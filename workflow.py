"""A small reviewable question-to-draft workflow."""

from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class Source:
    label: str
    excerpt: str


@dataclass(frozen=True)
class Result:
    status: str
    source: str = ""
    draft: str = ""


def run(
    question: str,
    lookup: Callable[[str], Source | None],
    compose: Callable[[str, Source], str],
    review: Callable[[str, Source], bool],
) -> Result:
    question = question.strip()
    if not question:
        raise ValueError("问题为空")
    source = lookup(question)
    if source is None or not source.excerpt.strip() or not source.label.strip():
        return Result("转人工")
    text = compose(question, source).strip()
    if not text or not review(text, source):
        return Result("待复核", source.label)
    return Result("草稿就绪", source.label, text)
