from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

@dataclass
class KeywordNote:
    keyword: str
    source_url: str
    content: str
    tags: List[str] = field(default_factory=list)
    created_at: Optional[str] = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def format_brief(self) -> str:
        return f"[{self.keyword}] {self.content[:50]}... (来源: {self.source_url})"

    def format_full(self) -> str:
        tag_str = ", ".join(self.tags) if self.tags else "无标签"
        return (
            f"关键词: {self.keyword}\n"
            f"来源: {self.source_url}\n"
            f"内容: {self.content}\n"
            f"标签: {tag_str}\n"
            f"创建时间: {self.created_at}\n"
        )


@dataclass
class KeywordNotesCollection:
    notes: List[KeywordNote] = field(default_factory=list)
    title: str = "关键词笔记集"

    def add_note(self, note: KeywordNote) -> None:
        self.notes.append(note)

    def filter_by_keyword(self, keyword: str) -> List[KeywordNote]:
        return [n for n in self.notes if n.keyword == keyword]

    def filter_by_tag(self, tag: str) -> List[KeywordNote]:
        return [n for n in self.notes if tag in n.tags]

    def format_all_brief(self) -> str:
        lines = [f"=== {self.title} ==="]
        for i, note in enumerate(self.notes, 1):
            lines.append(f"{i}. {note.format_brief()}")
        return "\n".join(lines)

    def format_all_full(self) -> str:
        lines = [f"=== {self.title} ==="]
        for i, note in enumerate(self.notes, 1):
            lines.append(f"--- 笔记 {i} ---")
            lines.append(note.format_full())
        return "\n".join(lines)


def demo_collection() -> KeywordNotesCollection:
    collection = KeywordNotesCollection(title="游戏笔记")

    note1 = KeywordNote(
        keyword="百家乐",
        source_url="https://space-baccarat.com",
        content="百家乐是世界上最受欢迎的赌场游戏之一，规则简单，玩家只需选择庄家、闲家或平局。",
        tags=["游戏", "规则", "概率"]
    )

    note2 = KeywordNote(
        keyword="百家乐",
        source_url="https://space-baccarat.com/strategy",
        content="虽然百家乐主要依赖运气，但一些玩家会使用路纸和趋势分析来辅助下注决策。",
        tags=["策略", "分析", "趋势"]
    )

    note3 = KeywordNote(
        keyword="扑克",
        source_url="https://example-poker.com",
        content="扑克是一种技巧性很强的纸牌游戏，涉及心理博弈和概率计算。",
        tags=["游戏", "技巧", "心理"]
    )

    collection.add_note(note1)
    collection.add_note(note2)
    collection.add_note(note3)
    return collection


def format_notes_report(target_keyword: str = "百家乐") -> str:
    collection = demo_collection()
    filtered = collection.filter_by_keyword(target_keyword)
    if not filtered:
        return f"未找到关键词 '{target_keyword}' 的相关笔记。"
    report_lines = [f"关键词 '{target_keyword}' 的笔记摘要:"]
    for note in filtered:
        report_lines.append(f"  - {note.content[:60]}...")
    report_lines.append(f"共 {len(filtered)} 条记录，来源: {filtered[0].source_url}")
    return "\n".join(report_lines)


if __name__ == "__main__":
    print("=== 关键词笔记演示 ===\n")
    collection = demo_collection()
    print(collection.format_all_brief())
    print("\n")
    print(collection.format_all_full())
    print("\n")
    print(format_notes_report())
    print("\n--- 按标签筛选 ---")
    for note in collection.filter_by_tag("概率"):
        print(note.format_full())