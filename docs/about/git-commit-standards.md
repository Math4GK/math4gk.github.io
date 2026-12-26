# Git 提交命名规范

提交标题采用英文，格式为 `type(scope): imperative summary`；不需要 scope 时写作 `type: imperative summary`．标题首行（包括类型、scope、冒号及空格）不得超过 72 个字符；摘要使用动词原形开头，简要说明本次提交的主要目的，不加句末标点．一次提交尽量只处理一个明确的主题；必要时在正文补充变更原因、重要细节及影响，不使用无实际信息的占位内容．

- `feat`：新增数学正文、知识章节、图示或站点功能．新增数学正文一律使用 `feat`，不因内容是文档而改用 `docs`．
- `fix`：修正数学错误、排版或渲染问题、配置错误，以及检查工具与既定规范不一致的行为．
- `refactor`：在不新增知识范围或功能的前提下，调整现有内容、代码结构或表述方式．
- `docs`：编写或修订文档编写规范、项目说明等维护性文档；不用于新增数学正文．

同一提交同时具有两类目的时，允许用斜杠连接类型，写作 `type1/type2(scope): imperative summary`，例如 `fix/docs` 表示修正检查行为并同步修订规范．复合类型仍须遵守标题首行不超过 72 个字符的限制；不要用复合类型代替本应拆分的无关变更．新增数学正文仍须包含 `feat`．

scope 不建议省略；使用时应表示稳定的领域或模块，例如 `plane-geometry`、`asymptote` 或 `docs`，不要使用 `plane-geometry/vectors.md` 之类带文件名的路径．配套的导航、检查脚本或测试修改可随同一主题提交，不必仅因涉及多个文件就拆成多个提交．例如：

``` text
feat(plane-geometry): add plane vector coordinates
refactor(plane-geometry): refine vector explanations
fix(docs): align figure checks with documentation standards
fix/docs(standards): make figure descriptions optional
docs: clarify documentation and commit conventions
```
