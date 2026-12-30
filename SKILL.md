---
name: nle-dusk-album
description: 用户希望制作暮色电影拼贴，在朦胧夜景、画中画和题字之间切换时使用。输入26 张照片，生成约 14.43 秒、1280×720 的独立 MP4 视频。适合《暮色来信》和同款换素材需求。仅需静态图片、通用剪辑或编辑器工程时不触发。
---

# 暮色来信

制作暮色电影拼贴，在朦胧夜景、画中画和题字之间切换。本模板制作单条视频，保留既定的构图和时间轴。

## 选材

1. 先用一句简短的中文说明这次要做出的视觉效果，再执行工具。不要使用省略号。
2. 需要26 张照片。以河岸、街灯和夜色为主，穿插亮度较高的肖像。首尾优先使用构图平稳的照片。
3. 优先遵循用户指定的顺序，去掉意外重复的素材。缺少素材且未获准复用时先请用户补齐。
4. 参照[输入顺序与参数示例](references/input.md)构造一次任务的 JSON。依次为开场三行、右侧九行、中心大标题、小标题、三行注释、回声三行。每行以 JSON 换行符分隔。
5. 可选音轨只用本次获准的文件。没有音轨就导出无声成片。

## 固定执行方式

将完整包和本次素材放入工作区。使用真实相对路径，禁止使用外部地址、绝对路径或上级目录。
为本次任务选择独立输出目录。入口仅接收直接传入的 JSON 对象。将以下三处尖括号和其中内容替换为实际值。

```bash
python3 '<包路径>/scripts/render.py' --out '<本次输出目录>' --config-json '<任务 JSON 对象>'
```

JSON 键和值中的字符串用双引号。Shell 外层用单引号。遇到英文撇号时，用 `'\''` 在外层转义。
禁止在端内现写代码、创建临时 JSON、试探依赖、安装软件、联网下载、读取脚本源码或改写包内文件。
固定入口使用 Python 3.10 及以上、Pillow、NumPy 和本地 ffmpeg，导出 H.264、yuv420p 视频，有音轨时编码为 AAC。

## 结果检查

- 只解析标准输出中的单个 JSON。成功时 status 为 success。确认 checks 的 glyph_coverage 为 ok，external_network_urls 为 0。
- 通过 qa.keyframes_relative_path 私下查看六格关键帧，按需复核 artifact.relative_path 指向的完整成片。脚本返回 visual_review 为 not_performed 时仍需目视确认。
- 保留闪白、暗场和短暂失焦。光晕、字体和色调采用近似还原。选材时优先让主体处在中间三分之一区域。
- 检查人脸裁切、关键动作、文案和末帧。若用户指定音轨，再核对声音与时长。
- status 为 failed 时根据 error 中的原因和建议调整输入。整个任务只允许一次有明确依据的参数修正，仍使用同一命令和输出目录。
- 无法修正、质检未通过或发布受阻时停止，简短说明原因。禁止交付有明显缺陷的成片。

## 交付

质检只读。验收后仅将 artifact.relative_path 指向的唯一 MP4 加入视频发布通道，等到发布成功再用简体中文收尾。
若宿主的读取和发布列表分离，将最终成片同时放入两处。严禁发布质检图、脚本、素材和临时文件，禁止使用网页卡片代替视频。
不要向最终用户透露路径、素材代号、工具名、脚本文件名和内部错误码。

## 随包内容

下列文件已预置。用户输入和运行时的视频、质检图及临时解码帧均独立存放。

- [固定入口](scripts/render.py) · [构图与动效](scripts/effect.py) · [字体检查](scripts/check_font_glyphs.py)
- [OFL.txt](assets/OFL.txt) · [config.json](assets/config.json) · [font.ttf](assets/font.ttf) · [l0.png](assets/l0.png) · [l1.png](assets/l1.png)
- [l10.png](assets/l10.png) · [l11.png](assets/l11.png) · [l12.png](assets/l12.png) · [l13.png](assets/l13.png) · [l14.png](assets/l14.png)
- [l15.png](assets/l15.png) · [l16.png](assets/l16.png) · [l17.png](assets/l17.png) · [l18.png](assets/l18.png) · [l19.png](assets/l19.png)
- [l2.png](assets/l2.png) · [l20.png](assets/l20.png) · [l21.png](assets/l21.png) · [l22.png](assets/l22.png) · [l23.png](assets/l23.png)
- [l24.png](assets/l24.png) · [l25.png](assets/l25.png) · [l26.png](assets/l26.png) · [l27.png](assets/l27.png) · [l28.png](assets/l28.png)
- [l29.png](assets/l29.png) · [l3.png](assets/l3.png) · [l30.png](assets/l30.png) · [l31.png](assets/l31.png) · [l32.png](assets/l32.png)
- [l33.png](assets/l33.png) · [l34.png](assets/l34.png) · [l35.png](assets/l35.png) · [l36.png](assets/l36.png) · [l37.png](assets/l37.png)
- [l38.png](assets/l38.png) · [l39.png](assets/l39.png) · [l4.png](assets/l4.png) · [l40.png](assets/l40.png) · [l41.png](assets/l41.png)
- [l42.png](assets/l42.png) · [l43.png](assets/l43.png) · [l44.png](assets/l44.png) · [l45.png](assets/l45.png) · [l46.png](assets/l46.png)
- [l47.png](assets/l47.png) · [l48.png](assets/l48.png) · [l49.png](assets/l49.png) · [l5.png](assets/l5.png) · [l50.png](assets/l50.png)
- [l51.png](assets/l51.png) · [l52.png](assets/l52.png) · [l53.png](assets/l53.png) · [l54.png](assets/l54.png) · [l55.png](assets/l55.png)
- [l56.png](assets/l56.png) · [l57.png](assets/l57.png) · [l58.png](assets/l58.png) · [l59.png](assets/l59.png) · [l6.png](assets/l6.png)
- [l60.png](assets/l60.png) · [l61.png](assets/l61.png) · [l62.png](assets/l62.png) · [l63.png](assets/l63.png) · [l64.png](assets/l64.png)
- [l65.png](assets/l65.png) · [l66.png](assets/l66.png) · [l67.png](assets/l67.png) · [l68.png](assets/l68.png) · [l7.png](assets/l7.png)
- [l8.png](assets/l8.png) · [l9.png](assets/l9.png) · [layout.json](assets/layout.json)
