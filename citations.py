# citations.py：把检索到的 chunk 拼成 context，并生成 sources（用于 UI 展示引用溯源）
# 设计点：
# - LLM 只看 context，不知道来源；sources 由我们自己构造
# - 答案里用 [1][2]，UI 可以展示“来自哪一页”

from typing import Any, Dict, List, Tuple

from langchain_core.documents import Document

from config import QaConfig


class CitationFormatter:
    def __init__(self, cfg: QaConfig):
        self._cfg = cfg

    def format(self, docs: List[Document]) -> Tuple[str, List[Dict[str, Any]]]:
        lines: List[str] = []
        sources: List[Dict[str, Any]] = []
        for idx, d in enumerate(docs, start=1):
            meta = d.metadata or {}
            source = meta.get("source", "")
            page = meta.get("page", None)
            # 统一引用编号（1-based），方便 LLM 在答案末尾标注
            cite = f"[{idx}] {source}#page={page}" if page is not None else f"[{idx}] {source}"
            content = (d.page_content or "").strip().replace("\n", " ")
            lines.append(f"{cite}\n{content}")
            sources.append({"idx": idx, "source": source, "page": page})
        context = "\n\n".join(lines)
        if len(context) > self._cfg.context_max_chars:
            # 兜底截断：防止上下文过长导致 token/耗时/费用暴涨
            context = context[: self._cfg.context_max_chars] + "..."
        return context, sources