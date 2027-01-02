# shimu-huang666.github.io

个人 GitHub Pages 静态站点仓库，当前托管 **兼职工时与收入面板**（站点首页）与 **简历集 / Resume Library**（442 套免费 Word 简历模板静态图库）。

- **主站入口**：`https://shimu-huang666.github.io/`（兼职工时与收入面板）
- **简历集入口**：`https://shimu-huang666.github.io/resume-library/`（442 套免费 Word 简历模板）

---

## 站点模块概览

| 路径 | 模块 | 说明 |
| --- | --- | --- |
| `/`（`index.html`） | 兼职工时与收入面板 | 深色玻璃拟态风格单页应用，支持实时工时/收入刷新、日历选班、单日时间覆盖与 Supabase 云端账号同步 |
| `/resume-library/` | 简历集（Resume Library） | 442 套通用、校招、社招、英文及行业 Word 简历模板，纯静态前端实现搜索、筛选、WebP 预览、收藏与 ZIP 打包下载（详情见 [resume-library/README.md](resume-library/README.md)） |

---

## 目录结构

```text
shimu-huang666.github.io/
├── index.html                  # 主站页面：兼职工时与收入面板（集成 Supabase Auth）
├── resume-library/             # 简历集静态站点
│   ├── index.html              # 模板浏览、检索、预览、收藏与打包下载前端
│   ├── manifest.json           # 442 套简历模板索引清单
│   ├── build_assets.py         # 模板资源与预览图构建脚本
│   ├── assets/                 # Word 模板原文件（.docx）与 WebP 预览图/缩略图
│   ├── licenses/               # 模板来源授权说明文件
│   └── README.md               # 简历集专项说明与来源授权
└── README.md                   # 本说明文档
```

---

## 本地预览与部署

仓库为纯静态站点，直接通过 GitHub Pages 从 `main` 分支发布。如需本地预览，建议启动静态 HTTP 服务（避免 `file://` 协议限制跨域请求与 `manifest.json` 加载）：

```bash
# Python 3
python -m http.server 8080

# 或 Node.js
npx serve .
```

启动后分别访问 `http://localhost:8080/` 与 `http://localhost:8080/resume-library/`。

---

## 项目进度

- **当前状态**：持续维护中（已上线可用）
- **最近更新**：2026-12-31

### 模块进度总览

| 模块 | 状态 | 说明 |
| --- | :---: | --- |
| 兼职工时与收入面板（`/`） | 已上线 | 实时计时、日历排班、Supabase 登录同步与深色 UI 已完成 |
| 简历集（`/resume-library/`） | 已上线 | 442 套 Word 模板、WebP 预览、检索收藏、版权投诉与维护者联系入口均已上线 |
| 个人导航主页 | 待规划 | 当前根路径直接展示工时面板，后续可视需要独立为主站导航页 |

### 已完成

- [x] 完成兼职工时与收入面板核心功能、秒级自动刷新与 Supabase 登录集成
- [x] 优化根页面日历交互样式、按钮状态与深色响应布局
- [x] 通过 PR #1 发布 `resume-library/`（442 份免费 Word 简历模板静态图库及 `build_assets.py` 构建脚本）
- [x] 补充简历集版权投诉渠道与维护者联系方式

### 待完成 / 后续计划

- [ ] 视需求将根路径拆分个人主页导航，统一串接站内子应用与工具链接
- [ ] 清理已合并的辅助构建分支（`resume-library-build`）并完善简历库持续更新流程

---

## 相关仓库

- 工时面板独立源码仓库：[worktimecounter](https://github.com/shimu-huang666/worktimecounter)
- 早期工时原型仓库：[worktime](https://github.com/shimu-huang666/worktime)
