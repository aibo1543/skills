# 模板与质检

## 跑通一次

从本 Skill 的 scripts 复制所需 Python 文件到独立的故事源码目录。执行命令时以该目录为工作目录。示例会写入相对路径 out/，已有成片先选择新版本目录。优先使用项目的 .venv、FFmpeg、ffprobe、numpy、Pillow、resvg_py、edge-tts 和 opencv-python。仅在缺少时补依赖。分析已有视频不需要重新配音。

```sh
python draw.py
python voice.py zh-CN-YunxiaNeural +12% +10Hz
python render.py
python review.py out/demo.mp4 --title-end 1.8 --folder out/demo_qc
```

- script_example.py 的 LINES 每行是编号、英文、句后停顿秒数、中文。voice.py 无参数时读英文，zh- 开头的声音读中文。需要联网。已有匹配的 out/voice.wav 与 out/words.json 时可直接渲染。不同语种用分开的输出目录。
- 选定后把 `script_example.py` 的 `TITLES` 换成用户确认的各语言首帧标题（每行一个字符串，按语义换行，仅用于画面绘制），并把 `LINES` 最开头的钩子句与过渡句（中文统一以「你敢相信吗？」起手 +「事情是这样的。」，英文统一以 “Can you believe...” 起手 + “Here is how it happened.”）换成用户一并确认的开场叙述原文。仅修改画面 `TITLES` 无需重录；修改开场叙述或正文台词须重新运行 `voice.py` 导出逐词时间。改造现有渲染器时也要在第 0 帧调用 `draw_title`。新镜头同时替换示例的军官与鸸鹋。
- 从 scripts 复制时保留各个脚本之间的相对位置。`storybook.py` 提供画布、背景、镜位、表情和固定种子短线，`company.py` 提供人物、动物和握持示例。主角以双眼中点定位，`put` 控制轮廓，`g` 组合道具与肢体，`render(scene, 270)` 可试构图。交付时从原始矢量重渲。
- `draw.py` 输出 `out/character.png` 和 `out/studies.png`，用于检查镜头调度。人物画法以[固定样图](character-style.png)和[绘制规范](acting-prompt.md)为准。`render.py` 用实录时间演示敬礼、嚼麦、队列亮相，最多三段。正式镜头另写分镜、表演与摄影，按实际台词重排。新故事不应保留示例人物。
- 声音示范可查《鸸鹋战争》V3 的 `music.py`。把接触声、停乐时刻、下一段配乐起点写到镜头表。音乐许可与署名逐片记录。
- motion.py 的 tween(t, (0, 0), (.3, -12), (.65, 80), (.8, 72)) 给出预备、过冲与回稳。anchor(局部握点, 道具中心, 角度, 倍率) 对应 SVG 的 translate rotate scale。joint(肩, 腕, 上臂长, 前臂长, bend=1) 计算肘点，镜像时更换弯曲侧。不可达会报错。优先修正姿势及握点。
- captions.py 的 captions(data, phrases) 读含 lines、words、end 的时间表。phrases 可省略，也可按行号指定切句，如 {3: ['手一滑', '全场安静了']}。文字应与实读词一致，合并的词界按字插值。draw_caption(image, t, cues, y=.845, avoid=[(左, 上, 右, 下)]) 可传多个屏幕坐标框。使用整镜的动作包围框稳定落位。过长或无处放置时重排。数字和多音字要实听。
- review.py 校验本项目的成片规格、音视频时长差与完整解码，按真实视频帧抽样。--cuts 传入镜头起始秒数，--events 传入接触、放手或撞击秒数，各额外查看前后两帧。传入 Python 列表可直接调用 review(video, cuts, events, folder)。不同轮次指定独立输出目录。

```sh
python review.py ../story_full_zh.mp4 --cuts 0 2.25 4.8 --events 1.35 3.76 --title-end 1.8 --folder out/final_qc
```

## 导出成片样张

用 `stills.py` 按秒选取不同作用的镜头。包含第 0 秒，其他位置换成当前片的表情峰值、动作接触和全景。它会写出原分辨率 PNG、带实际帧号与秒数的 `frames.csv` 和 `contact.jpg`。选择新的输出目录，避免旧图混入。需要无字画面时关闭文字层，从相同帧号另行矢量渲染到 `clean/`。

```sh
python stills.py out/demo.mp4 --times 0 1.5 3.8 --folder out/samples
```

## 把标题接到画面

在场景与运镜绘制完毕后调用。时间 `t` 从整片开头计秒。分段渲染时沿用全片时间，避免每镜重复出现。坐标框为画面像素，覆盖标题存续期间人物和道具的活动范围。

```python
from cover import draw_title
from captions import draw_caption

reserved = draw_title(image, t, title, hold=1.6, fade=.2, top=.075,
                      tilt=3, accent='#ffce30', avoid=action_boxes)
if t > 0:
    draw_caption(image, t, cues, y=.845, avoid=(*action_boxes, *reserved))
```

`top` 是画面高度占比，`tilt` 为度数。先按剧情调整布局和强调色。标题过长、出界或挡住传入的保护框时脚本报错。先改断行、字号或重新取景，保留确认的原文。标题透明度从第 0 帧开始为满值，`hold + fade` 是传给 `--title-end` 的退场结束时间。

检查 `review.py` 从实片导出的 `frame_0000.png` 和 `thumbnail.png`，对照抽帧查看退场和字幕交叠。脚本只检查技术规格、导出图片，标题的内容、吸引力与遮挡仍要看图判断。

## 常见返工

- 文字和动作错拍时，核对实际语言、停顿、裁静音偏移和时间表。用首个发音、关键重音、片尾三个位置复查。英文同词反复出现时按行号和序号找。
- 胡须、纹样和背景噪点固定种子。单帧内重复的 SVG 遮罩和渐变需唯一 ID。转场先检查四角有无透明边、重复帧和意外黑场。
- 配乐按实际许可记录曲名、作者、来源及署名，音效避开对白重音。渲染先写临时文件，检查进程退出码，成功后再替换目标版本。
- 质检表用于找问题。检查关节方向、视线、遮挡、重心、字幕和道具接触还需要实际看图。快速动作再看连续片段。无法复核的项目如实说明。
