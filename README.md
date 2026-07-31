# FractalSmileyGenerator

一个纯黑白递归分形笑脸头像生成器。

## 特性
- 递归嵌套笑脸，形成分形图案
- 纯黑白风格，线条清晰
- 可自定义递归深度、尺寸
- 所有线条等宽
- 先大图绘制，再缩放到最终尺寸，保证细节

## 示例
![max_depth=4, base_size=1024, output_size=512](example.png)

## 依赖安装
```bash
pip install -r requirements.txt
```

## 使用
基础用法（生成默认头像）：
```bash
python main.py
```

自定义参数：
```bash
python main.py --depth 5 --base 2048 --output 1024 --filename my_avatar.png
```

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `--depth` | 递归深度（越大细节越多） | 4 |
| `--base` | 绘制尺寸（建议≥1024） | 1024 |
| `--output` | 输出尺寸（最终图片大小） | 512 |
| `--filename` | 输出文件名 | avatar.png |

## 许可
[MIT](LICENSE)

###### 我自己都不知道我干嘛要把这玩意发到 GitHub 上