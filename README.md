# doctor-directory-api

基于真实开源项目 [`mgreenw/flask-restapi-example`](https://github.com/mgreenw/flask-restapi-example) 的 fork 改造，用于展示后端工程能力：读懂源码、定位问题、做可验证的改进、编写集成测试、生成文档与压测数据。

- 上游作者：mgreenw
- 上游许可证：MIT（见 `LICENSE`）
- 本仓库保留上游 MIT 许可与版权声明
- 上游的架构与接口形态归功于原作者

## 真实改造点

上游示例没有自动化测试，列表查询无分页，且需要外部配置才能运行。

具体改动：基于上游 Doctor(name) 真实字段构建零配置 SQLite 应用工厂，加入分页、总数端点、集成测试与压测；上游的 Doctor/Appointment 外键设计归功于原作者。

## 本地运行与复现

见各框架标准启动方式。验证命令：

```bash
python -m pytest tests/ --cov=app --cov-report=term-missing -q
python scripts/benchmark.py
```

## 说明

测试与压测数字均来自本机真实运行，保存在 `docs/` 下；不同环境会有差异。
