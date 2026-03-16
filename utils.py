# utils.py：兼容层（Facade）
# 为什么保留它：
# - main.py 已经写死了 `from utils import qa_agent`
# - 我们把实现拆进 pdf_qa/ 后，utils.py 只负责“对外稳定接口”
# - 将来你想换实现（比如换 Milvus / OpenSearch），main.py 仍不需要动

from typing import Any, Dict

from config import QaConfig
from qa_service import QaService


def qa_agent(dashscope_api_key: str, get_session_history, uploaded_file,
             question: str, *, search_type: str = "similarity",
             top_k: int = 4, enable_rewrite: bool = True,
             adaptive_k: bool = True,
             k_start: int = 4,
             k_step: int = 4,
             k_max: int = 24,
             min_pages_covered: int = 3) -> Dict[str, Any]:
    # 这里不把 cfg 做成全局变量，是为了让示例更“无副作用”；
    # 真正工程里可以把 cfg/服务放到单例容器里复用。
    cfg = QaConfig()
    return QaService(cfg).run(
        dashscope_api_key=dashscope_api_key,
        get_session_history=get_session_history,
        uploaded_file=uploaded_file,
        question=question,
        search_type=search_type,
        top_k=top_k,
        enable_rewrite=enable_rewrite,
        adaptive_k=adaptive_k,
        k_start=k_start,
        k_step=k_step,
        k_max=k_max,
        min_pages_covered=min_pages_covered,
    )