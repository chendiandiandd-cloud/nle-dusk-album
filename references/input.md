# 暮色来信的素材与参数

以河岸、街灯和夜色为主，穿插亮度较高的肖像。首尾优先使用构图平稳的照片。

## 如何填写

- inputs 按槽位顺序列出工作区内的真实文件路径，支持 JPEG、PNG、WebP 和 TIFF。脚本先校正 EXIF 方向，再裁切画面。
- cycle 默认关闭。只有用户接受重复素材时才可开启，按输入顺序循环填满空位。
- audio 可选，使用用户有权使用的本地音轨或带音轨的 MP4。音轨从头开始，过长截断，过短补静音，未传时导出无声视频。
- 支持从第一项开始按顺序部分覆盖 words，省略的尾项沿用默认。换字前检查字库和长度，保留必要的换行。
- 依次为开场三行、右侧九行、中心大标题、小标题、三行注释、回声三行。每行以 JSON 换行符分隔。

以下 JSON 展示完整槽位顺序，文件名仅用于说明。执行时换成实际投放返回的相对路径。

```json
{
  "inputs": [
    "media/01.jpg",
    "media/02.jpg",
    "media/03.jpg",
    "media/04.jpg",
    "media/05.jpg",
    "media/06.jpg",
    "media/07.jpg",
    "media/08.jpg",
    "media/09.jpg",
    "media/10.jpg",
    "media/11.jpg",
    "media/12.jpg",
    "media/13.jpg",
    "media/14.jpg",
    "media/15.jpg",
    "media/16.jpg",
    "media/17.jpg",
    "media/18.jpg",
    "media/19.jpg",
    "media/20.jpg",
    "media/21.jpg",
    "media/22.jpg",
    "media/23.jpg",
    "media/24.jpg",
    "media/25.jpg",
    "media/26.jpg"
  ],
  "words": [
    "it was like just before the sun goes to bed\ndown on the bayou. there was a\nmillion sparkles on the river.",
    "A MOMENT IN THE EVENING\nTHE LAST LIGHT OF THE DAY\nA LITTLE TIME TO PAUSE\nAND LOOK\nAROUND US\nIN SILENCE\nTHE COLORS GROW SOFT\nAND STILL\nWE TAKE OUR TIME HERE",
    "FAVORITE",
    "OUR DAILY",
    "A collection of quiet moments\nfrom the ordinary hours\nof a passing day.",
    "it was like just before the sun goes to bed\ndown on the bayou. there was a\nmillion sparkles on the river."
  ]
}
```

## 预览与发布前检查

保留闪白、暗场和短暂失焦。光晕、字体和色调采用近似还原。选材时优先让主体处在中间三分之一区域。

输出画布为 1280 × 720，共 866 帧，每秒 60 帧。质检图的六格从左到右、从上到下对应原时间轴第 3, 119, 280, 469, 653, 831 帧，首帧编号为 0。必要时再查看完整视频。
