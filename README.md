「智阅」论文知识库智能问答系统    Python / LangChain / 通义千问 / Chroma / Streamlit

项目描述：基于 RAG（检索增强生成）架构，独立设计并开发了一套论文学习知识库智能问答系统，支持多格式文档上传（PDF/Word/Markdown），实现多源知识融合、两阶段检索、引用溯源和多轮对话，覆盖论文原文、综述解读、实验笔记等场景。

- 设计并实现完整 RAG 链路：文档加载 → 智能分块（RecursiveCharacterTextSplitter + 零宽断言 (?<=。)，句末命中率从 25% 提升至 100%）→ 向量化（DashScope Embedding）→ 向量存储（Chroma）→ 语义检索 → LLM 生成，端到端单次问答延迟 < 3s
- 发现并修复 LangChain 默认 keep_separator=True 导致句号被推到下一 chunk 开头的隐蔽陷阱，改用 is_separator_regex=True + 零宽断言方案，Top-3 命中率从 55% 提升至 82%，检索相关性提升约 30%
- 实现 MMR 多样性检索 + BGE-Reranker 两阶段精排：先 fetch_k=20 大范围召回，再 Cross-Encoder 精排 Top-4，段落覆盖率从 40% 提升至 80%+，Top-1 命中率从 45% 提升至 78%
- 实现多源知识库融合（论文原文 + 综述解读 + 实验笔记），为每份文档注入来源元数据，生成答案自动标注来源页码，来源标注准确率 100%
- 实施 3 层 RAG 幻觉抑制策略（prompt 约束 + temperature=0 + 引用溯源），幻觉回答率从 30% 降至 5% 以下
- 使用 LCEL RunnableWithMessageHistory 实现带指代消解的多轮检索问答，自动解决追问中"它""这个"等指代问题，多轮追问准确率 90%+
- 建立量化评估体系（准确率/幻觉率/Recall@K/MRR），对比纯 LLM vs RAG 准确率从 60% 提升至 85%，用数据驱动技术决策