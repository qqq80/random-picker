## 这次更新：公信力凭证 + 大名单与双场景闭环（v2.0.0）

面向年会与课堂点名双场景，按低预算 5+2 范围交付。单文件、零外链、离线可用的形态不变。

### 新增能力

- **公信力凭证（F-01）**：开奖前公示名单指纹、规则快照指纹、锁定 UTC 时间戳与熵源；结果在动画前由 crypto 确定并锁定，动画仅为呈现。凭证 6 字段固定顺序 canonical，内联 jsSHA 3.3.3 计算纯 JS SHA-256（不依赖 WebCrypto / `crypto.subtle`），可复制凭证文本，附「能证明 / 不能证明」白话说明与独立 10,000 次分布自检。
- **只追加事件流**：`DRAW / UNDO` 只追加、不改历史序列；撤销后原凭证哈希与锁定时间戳保持不变。
- **大名单分级渲染与 O(1) 不放回池（F-02）**：内联 Clusterize.js 1.0.0 做虚拟列表（可视 DOM ≤60 节点）；抽奖池复用 random-js 洗牌 + 索引游标；20,000 条提示分批/分组。
- **输入清洗单一管线（F-03）**：内联 Papa Parse 5.7.2 解析 Excel 整列粘贴与 UTF-8 BOM CSV 模板；去 BOM/零宽空格/NBSP、可视化清洗报告、规范化「姓名 + #标签」唯一键，无标签同名不自动合并并提示人工消歧。
- **名单锁定与缺席切换（F-04）**：开奖前锁定名单快照，临时排除缺席者不删除条目；切换后有效名单指纹重算并留痕。
- **持久化降级（F-10）**：`schema_version=2.0`、2MB 水位与 80% 提示、最近 3 份本地快照、逃生备份导出；未启用 IndexedDB；v1.4.1 数据只增字段兼容。
- **轻量大屏与审计包（F-07 / F-08）**：全屏按钮、关键姓名 ≥ 内容区高度 1/15、输出「内容区/物理屏高比」；JSON 审计包导出/回导（含 `confirmed/voided` 与 `parent_record_id` 预留）。

### 重要：Android 签名密钥变更

原 `randompicker.jks` 私钥本机丢失，本版启用新签名密钥（alias `randompicker`，RSA 2048，证书 SHA-256 `3e1eb84d8eac27e9f37ad3ef23cba370432dbe842dcf14dec4ed022bf8650bf2`）。

- **旧版 APK 无法覆盖安装到 v2.0.0**：请先卸载旧版后再安装；卸载会清空旧版本机名单、历史记录与奖项进度（v1.4.1 无审计包导出能力）。
- 建议先导出 CSV 记录留底，或继续直接使用 `random-picker.html` / Pages 网页版；单文件与 PWA 用户不受签名变更影响。

### 发布后核验记录（2026-12-27）

- 静态门禁 PASS：`random-picker.html` 319,791 字节、纯 LF 4,228 行、UTF-8 无 BOM、外链 0、8 个内联 JS 块全部通过语法检查、重复 DOM ID 0。
- 行为自测 PASS：E1+E2 清洗/存储兼容与 2MB 水位、E3 万次终态抽检不一致 0 与不放回重复 0（5,000 清洗 P95 15.3 ms / 首抽 P95 6.7 ms）、E4 凭证 canonical 与篡改校验、E6 审计包导出/回导一致性与幂等。
- CI PASS：`Release APK` run `52088489944` job `apk` success；`pages build and deployment` run `52088471203` success。
- 产物一致：tag `v2.0.0` 原始 `random-picker.html`、Release `random-picker.html` 资产、APK 内 `assets/random-picker.html` 三者 SHA-256 均为 `1408b1380e60cc14369986aece046674e6015555511e546a245e0558fc79ee8f`。
- APK 本地复核 PASS：168,816 字节，SHA-256 `c6a073f3ed6db97c6ff98b0be87f6d5086a7a2bba8e924fc23cbcaea2130015d`（与 `.apk.sha256` 及 Release asset digest 一致）；含 APK Signature Scheme v2 签名块；v1 `MANIFEST.MF` 资产摘要匹配；证书 SHA-256 `3e1eb84d8eac27e9f37ad3ef23cba370432dbe842dcf14dec4ed022bf8650bf2`；包名 `io.github.qqq80.randompicker`，`versionName=2.0.0`，`versionCode=4`。
- 卸载重装公告：已写入本说明与仓库 README「公告」小节。

### 仍待补做（不阻断当前版本使用，补录后再签署）

- 真机 30 分钟基准 + 200 次连续抽取（崩溃 / ANR / 白屏 = 0）。
- `TC-F10-N04` 覆盖安装演练实跑记录（同一新密钥下 v2.0.0 → 后续版本的数据继承）。
