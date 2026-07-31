import argparse
from PIL import Image, ImageDraw

LINE_WIDTH = 2  # 固定线宽（像素）

def generate_avatar_png(max_depth=4, base_size=1024, output_size=512, filename="avatar.png"):
    """
    生成纯黑白递归笑脸头像。
    """
    img = Image.new('RGB', (base_size, base_size), 'white')
    draw = ImageDraw.Draw(img)

    BLACK = (0, 0, 0)
    WHITE = (255, 255, 255)

    def bezier_points(p0, p1, p2, p3, num_points=20):
        pts = []
        for i in range(num_points + 1):
            t = i / num_points
            x = (1-t)**3 * p0[0] + 3*(1-t)**2*t * p1[0] + 3*(1-t)*t**2 * p2[0] + t**3 * p3[0]
            y = (1-t)**3 * p0[1] + 3*(1-t)**2*t * p1[1] + 3*(1-t)*t**2 * p2[1] + t**3 * p3[1]
            pts.append((x, y))
        return pts

    def draw_face(position, radius, depth):
        x, y = position
        draw.ellipse(
            (x - radius, y - radius, x + radius, y + radius),
            fill=WHITE, outline=BLACK, width=LINE_WIDTH
        )
        p0 = (x - radius * 0.6, y + radius * 0.3)
        p1 = (x - radius * 0.2, y + radius * 0.7)
        p2 = (x + radius * 0.2, y + radius * 0.7)
        p3 = (x + radius * 0.6, y + radius * 0.3)
        curve_pts = bezier_points(p0, p1, p2, p3)
        draw.line(curve_pts, fill=BLACK, width=LINE_WIDTH)

        if depth >= max_depth:
            eye_radius = radius * 0.10
            for dx, dy in [(-0.4, -0.3), (0.4, -0.3)]:
                ex = x + dx * radius
                ey = y + dy * radius
                draw.ellipse(
                    (ex - eye_radius, ey - eye_radius,
                     ex + eye_radius, ey + eye_radius),
                    fill=BLACK
                )
            return

        child_size = radius * 0.35
        for dx, dy in [(-0.4, -0.3), (0.4, -0.3)]:
            draw_face((x + dx * radius, y + dy * radius), child_size, depth + 1)

    root_radius = base_size * 0.46
    draw_face((base_size / 2, base_size / 2), root_radius, 0)

    if output_size != base_size:
        img = img.resize((output_size, output_size), Image.Resampling.LANCZOS)
    img.save(filename)
    print(f"生成成功：{filename}（绘制 {base_size}×{base_size} → 输出 {output_size}×{output_size}，深度 {max_depth}）")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="生成递归分形笑脸头像")
    parser.add_argument("--depth", type=int, default=4, help="递归深度（默认 4）")
    parser.add_argument("--base", type=int, default=1024, help="绘制尺寸（默认 1024）")
    parser.add_argument("--output", type=int, default=512, help="输出尺寸（默认 512）")
    parser.add_argument("--filename", type=str, default="avatar.png", help="输出文件名（默认 avatar.png）")
    args = parser.parse_args()

    generate_avatar_png(
        max_depth=args.depth,
        base_size=args.base,
        output_size=args.output,
        filename=args.filename
    )
