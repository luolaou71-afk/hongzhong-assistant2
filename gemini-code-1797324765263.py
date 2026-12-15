import os
from PIL import Image, ImageDraw, ImageFont


def get_chinese_font(size: int) -> ImageFont.FreeTypeFont:
    """自动查找 Windows / macOS / Linux 常见中文字体，保证“中”字清晰居正"""
    font_candidates = [
        # Windows
        "C:/Windows/Fonts/msyhbd.ttc",
        "C:/Windows/Fonts/simhei.ttf",
        "C:/Windows/Fonts/simsun.ttc",
        # macOS
        "/System/Library/Fonts/PingFang.ttc",
        "/System/Library/Fonts/STHeiti Medium.ttc",
        # Linux / Android 常见字体路径
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
        "/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc",
    ]
    for path in font_candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size=size)
    return ImageFont.load_default()


def generate_hongzhong_icon(size: int, output_path: str):
    """生成指定尺寸的透明背景圆角红中桌面图标"""
    # 使用 4 倍超采样抗锯齿绘制，最后缩放到目标尺寸，边缘更平滑
    scale = 4
    canvas_size = size * scale
    img = Image.new("RGBA", (canvas_size, canvas_size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # 1. 深色圆角底座
    bg_radius = int(canvas_size * 0.20)
    draw.rounded_rectangle(
        [0, 0, canvas_size - 1, canvas_size - 1],
        radius=bg_radius,
        fill=(15, 23, 42, 255),        # #0f172a
        outline=(56, 189, 248, 120),   # 浅蓝微光描边
        width=max(2, int(canvas_size * 0.012))
    )

    # 2. 白色立体麻将牌体（带底部翡翠绿牌背阴影）
    tile_w = int(canvas_size * 0.62)
    tile_h = int(canvas_size * 0.76)
    tile_x = (canvas_size - tile_w) // 2
    tile_y = (canvas_size - tile_h) // 2
    tile_r = int(canvas_size * 0.08)
    shadow_offset = int(canvas_size * 0.03)

    # 底部绿背厚度阴影
    draw.rounded_rectangle(
        [tile_x, tile_y + shadow_offset, tile_x + tile_w, tile_y + tile_h + shadow_offset],
        radius=tile_r,
        fill=(16, 185, 129, 255)       # #10b981
    )
    # 象牙白正面牌身
    draw.rounded_rectangle(
        [tile_x, tile_y, tile_x + tile_w, tile_y + tile_h],
        radius=tile_r,
        fill=(248, 250, 252, 255)      # #f8fafc
    )

    # 3. 居中绘制正红色“中”字
    font = get_chinese_font(int(canvas_size * 0.46))
    text = "中"
    bbox = draw.textbbox((0, 0), text, font=font)
    text_w = bbox[2] - bbox[0]
    text_h = bbox[3] - bbox[1]
    text_x = (canvas_size - text_w) // 2 - bbox[0]
    text_y = (canvas_size - text_h) // 2 - bbox[1]

    draw.text((text_x, text_y), text, font=font, fill=(220, 38, 38, 255))  # #dc2626

    # 4. 高质量抗锯齿下采样保存
    final_img = img.resize((size, size), resample=Image.Resampling.LANCZOS)
    final_img.save(output_path, "PNG")
    print(f"[成功] 已生成 {size}x{size} 透明圆角图标: {output_path}")


if __name__ == "__main__":
    generate_hongzhong_icon(192, "icon-192.png")
    generate_hongzhong_icon(512, "icon-512.png")