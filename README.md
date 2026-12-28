# 光遇 · 乐器键盘

复刻《光·遇》（Sky: Children of the Light）乐器按键界面与演奏机制的网页应用。

## 特性
- 15 键（3×5）、8 键（2×4）、4 键（2×2）原版键位布局与 ○ / ◇ / ◇+○ 图案
- 31 件乐器，支持短按/长按原版机制：普通乐器一次性采样不延音；带 𝄐 的延音乐器按住持续、松开淡出
- 12 个调性弹窗选择、洞穴混响、多指和弦、滑动连奏
- 随时间连续变化的动态天空（可固定任意时刻）与漂浮光点
- 左下角显示当前音符、右下角显示乐器与调性
- 电脑键盘映射（A W S E D F T G Y H U J K O L 等，点「键位」显示）
- 启动预加载、截图叠层对照校准、光遇风格标签页图标

## 构建与运行
```bash
python3 fetch_anchors.py   # 从公开音源仓库下载游戏采样锚点（可选）
python3 build_samples.py   # 将 samples/ 下的 MP3 打包为 samples.js
python3 build.py           # 生成单文件 all.html（内嵌 samples.js）
```
直接在浏览器打开 `index.html`（需同目录 `samples.js`）或 `all.html`（单文件离线版）。

也可用静态服务器：
```bash
python3 -m http.server 8765
# 打开 http://127.0.0.1:8765/index.html
```

## 音源说明（重要）
本仓库**不包含**任何游戏音频文件。构建脚本引用的采样来自开源项目
[Specy/genshin-music](https://github.com/Specy/genshin-music) 中从游戏拆包的资源，
仅用于个人学习与练习。公开发布含游戏音源的成品可能涉及《光·遇》的素材版权，
请自行确认授权或替换为自己的录音。键位数据与包络参数同样参考自该项目。

## 许可
源码采用 MIT 许可，详见 [LICENSE](LICENSE)。

## GitHub Pages 部署
1. 把本仓库推送到 GitHub（或直接用网页上传本仓库的 9 个文件 + `.nojekyll`）。
2. 仓库页面 → **Settings** → **Pages** → Build and deployment
   - Source: **Deploy from a branch**
   - Branch: **main**，Folder: **/ (root)** → Save
3. 等待约 1 分钟，访问 `https://<你的用户名>.github.io/<仓库名>/` 即可在线演奏。

> 注意：因版权原因真实音源未入库，Pages 在线版会使用按实测包络拟合的合成音色；
> 如需与游戏完全一致的音色，可自行把 `samples.js` 与 `all.html` 加入仓库或单独托管（请自行确认授权）。
