# Hunger G 五题实测封面

- 文章：`raw/article/程序员梦哥/实测神秘匿名模型 Hunger G，5 个案例看它到底几斤几两.md`。
- 封面文案：主标题两行「Hunger G / 五题实测」，副标题「几斤几两？」。
- 主视觉：天平一侧是微微透光的匿名黑箱，另一侧是五枚砝码。用「称斤两」对应文章问题，五枚砝码对应五道实测，不表示客观评分或模型排名。黑箱是视觉隐喻，不是产品真实外观或官方标识。
- 版式：黑金静物，左文右物；不推断厂商归属，不绘制未经确认的品牌标识。
- 工具：内置 image_gen 生成无字背景；封面技能 `scripts/compose_cover.py` 完成裁切与遮罩，`compose.py` 使用微软雅黑叠加准确文字。
- 成品：`cover.png`，900×383 RGB PNG；`thumbnail.png`，360×153 缩略图。原始背景 `background.png`；完整生成提示词见 `prompt.txt`。
- 复现：`python output/wechat-cover-hunger-g-20261201/compose.py`。
- 检查：`python output/wechat-cover-hunger-g-20261201/test_cover.py`；成品与缩略图须人工查看。未执行微信后台上传或实际裁剪测试。
