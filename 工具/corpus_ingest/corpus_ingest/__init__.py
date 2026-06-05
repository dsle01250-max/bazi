"""corpus_ingest — 异构文献批量入库管线。

模块划分：
    config      配置加载与校验（config.yaml -> Config dataclass）
    logging_setup  结构化日志
    detect      文件类型/编码探测
    converters/ 各类型转换器（epub / markdown_text / plain_text / pdf）
    splitter    章节切分（供 markdown/plain 用）
    toc         _目录.md 生成
    state       断点续跑账本 + 并发锁
    pipeline    编排（对每个 job 跑 detect->convert->write->record）
    cli         argparse 命令行
"""
__version__ = "1.0.0"
