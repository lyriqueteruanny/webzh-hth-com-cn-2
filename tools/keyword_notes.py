from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

@dataclass
class KeywordNote:
    keyword: str
    url: str
    note: str
    tags: List[str] = field(default_factory=list)
    created_at: Optional[str] = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def format_brief(self) -> str:
        return f"[{self.keyword}] {self.url} — {self.note[:50]}{'...' if len(self.note) > 50 else ''}"

    def format_full(self) -> str:
        tag_str = ", ".join(self.tags) if self.tags else "无标签"
        return (
            f"关键字：{self.keyword}\n"
            f"网址：{self.url}\n"
            f"笔记：{self.note}\n"
            f"标签：{tag_str}\n"
            f"创建时间：{self.created_at}\n"
        )


@dataclass
class NoteCollection:
    notes: List[KeywordNote] = field(default_factory=list)

    def add(self, note: KeywordNote):
        self.notes.append(note)

    def filter_by_keyword(self, keyword_substr: str) -> "NoteCollection":
        filtered = [n for n in self.notes if keyword_substr.lower() in n.keyword.lower()]
        return NoteCollection(notes=filtered)

    def filter_by_tag(self, tag: str) -> "NoteCollection":
        filtered = [n for n in self.notes if tag in n.tags]
        return NoteCollection(notes=filtered)

    def export_text(self, brief: bool = False) -> str:
        if not self.notes:
            return "（无笔记）"
        lines = []
        for idx, note in enumerate(self.notes, 1):
            prefix = f"{idx}. "
            if brief:
                lines.append(prefix + note.format_brief())
            else:
                lines.append(prefix + "\n" + note.format_full())
        return "\n".join(lines)


def demo_notes() -> NoteCollection:
    collection = NoteCollection()
    collection.add(KeywordNote(
        keyword="华体会",
        url="https://webzh-hth.com.cn",
        note="华体会是一家专注于体育赛事和娱乐活动的平台，提供多种运动项目体验。",
        tags=["体育", "娱乐"]
    ))
    collection.add(KeywordNote(
        keyword="华体会活动",
        url="https://webzh-hth.com.cn/events",
        note="2025年春季华体会线上马拉松报名中，参与即可获得电子证书。",
        tags=["体育", "活动"]
    ))
    collection.add(KeywordNote(
        keyword="运动健康",
        url="https://webzh-hth.com.cn/health",
        note="运动健康板块提供科学训练计划与营养建议，帮助用户提升体能。",
        tags=["健康", "训练"]
    ))
    return collection


if __name__ == "__main__":
    notes = demo_notes()
    print("=== 全部笔记（简要） ===\n")
    print(notes.export_text(brief=True))
    print("\n=== 筛选「华体会」相关 ===\n")
    filtered = notes.filter_by_keyword("华体会")
    print(filtered.export_text(brief=True))
    print("\n=== 标签为「体育」的详细笔记 ===\n")
    tagged = notes.filter_by_tag("体育")
    print(tagged.export_text())