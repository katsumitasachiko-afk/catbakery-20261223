#!/usr/bin/env python3
"""
Cat Bakery Entry - Generates a 1024x1024 PNG of a cat secretly running a Christmas bakery.
Stdlib only, deterministic, no network/random/time.
Writes to $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).
"""
import os
import sys
import zlib
import struct

WIDTH = 1024
HEIGHT = 1024
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")

# Palette (RGB) - warm storybook colors
COLORS = {
    "bg_wall": (0xE8, 0xD5, 0xB7),      # warm cream wall
    "bg_floor": (0xC9, 0xB0, 0x8A),     # darker floor
    "night_sky": (0x1A, 0x1A, 0x3A),    # deep night blue
    "moon": (0xF0, 0xEB, 0xD0),         # warm moonlight
    "snow": (0xFF, 0xFA, 0xF0),         # snow white
    "oven_body": (0x3D, 0x2B, 0x1F),    # dark cast iron
    "oven_door": (0x4A, 0x35, 0x25),    # slightly lighter iron
    "oven_glass": (0x2A, 0x1A, 0x10),   # dark glass
    "fire_glow": (0xFF, 0x6B, 0x20),    # warm fire orange
    "cat_body": (0xC4, 0x8A, 0x4A),     # tabby orange-brown
    "cat_stripe": (0x8B, 0x5A, 0x2B),   # dark stripes
    "cat_white": (0xF5, 0xF0, 0xE8),    # cream belly/muzzle
    "cat_eye": (0xFF, 0xD7, 0x00),      # gold eyes
    "cat_pupil": (0x1A, 0x1A, 0x1A),    # black pupils
    "chef_hat": (0xFF, 0xFF, 0xFF),     # white hat
    "chef_band": (0xC0, 0x20, 0x20),    # red band
    "apron": (0xE8, 0x40, 0x30),        # red apron
    "flour": (0xFF, 0xFE, 0xFA),        # flour white
    "gingerbread": (0x8B, 0x4A, 0x1A),  # gingerbread brown
    "ginger_trim": (0xFF, 0xE8, 0xA0),  # icing trim
    "garland": (0x2D, 0x5E, 0x2D),      # pine green
    "garland_berry": (0xC0, 0x20, 0x20), # red berries
    "lights": (0xFF, 0xE0, 0x60),       # warm yellow lights
    "closed_sign": (0xC0, 0x20, 0x20),  # red sign
    "closed_text": (0xFF, 0xFF, 0xFF),  # white text
    "counter": (0x8B, 0x6B, 0x4A),      # wood counter
    "outline": (0x2D, 0x1F, 0x14),      # dark outline
    "shadow": (0x1A, 0x1A, 0x1A, 80),   # semi-transparent shadow
    "tray": (0x5A, 0x3A, 0x20),         # baking tray
    "pie_crust": (0x6B, 0x3A, 0x20),    # pie crust
    "pie_filling": (0x4A, 0x2A, 0x15),  # mince filling
}

def put_pixel(img, x, y, color):
    """Set pixel at (x,y) to color (r,g,b) or (r,g,b,a)."""
    if 0 <= x < WIDTH and 0 <= y < HEIGHT:
        if len(color) == 3:
            img[y][x] = color
        else:
            r, g, b, a = color
            a = a / 255.0
            er, eg, eb = img[y][x]
            img[y][x] = (
                int(er * (1 - a) + r * a),
                int(eg * (1 - a) + g * a),
                int(eb * (1 - a) + b * a),
            )

def draw_rect(img, x, y, w, h, color):
    for yy in range(y, y + h):
        for xx in range(x, x + w):
            put_pixel(img, xx, yy, color)

def draw_circle(img, cx, cy, r, color):
    r2 = r * r
    for yy in range(cy - r, cy + r + 1):
        for xx in range(cx - r, cx + r + 1):
            dx = xx - cx
            dy = yy - cy
            if dx * dx + dy * dy <= r2:
                put_pixel(img, xx, yy, color)

def draw_ellipse(img, cx, cy, rx, ry, color):
    rx2 = rx * rx
    ry2 = ry * ry
    for yy in range(cy - ry, cy + ry + 1):
        for xx in range(cx - rx, cx + rx + 1):
            dx = xx - cx
            dy = yy - cy
            if dx * dx * ry2 + dy * dy * rx2 <= rx2 * ry2:
                put_pixel(img, xx, yy, color)

def draw_triangle(img, x1, y1, x2, y2, x3, y3, color):
    min_x = max(0, min(x1, x2, x3))
    max_x = min(WIDTH - 1, max(x1, x2, x3))
    min_y = max(0, min(y1, y2, y3))
    max_y = min(HEIGHT - 1, max(y1, y2, y3))
    for yy in range(min_y, max_y + 1):
        for xx in range(min_x, max_x + 1):
            denom = (y2 - y3) * (x1 - x3) + (x3 - x2) * (y1 - y3)
            if denom == 0:
                continue
            a = ((y2 - y3) * (xx - x3) + (x3 - x2) * (yy - y3)) / denom
            b = ((y3 - y1) * (xx - x3) + (x1 - x3) * (yy - y3)) / denom
            c = 1 - a - b
            if 0 <= a <= 1 and 0 <= b <= 1 and 0 <= c <= 1:
                put_pixel(img, xx, yy, color)

def draw_line(img, x1, y1, x2, y2, color, thickness=1):
    """Bresenham line with thickness."""
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)
    sx = 1 if x1 < x2 else -1
    sy = 1 if y1 < y2 else -1
    err = dx - dy
    x, y = x1, y1
    while True:
        for tx in range(-thickness // 2, thickness // 2 + 1):
            for ty in range(-thickness // 2, thickness // 2 + 1):
                put_pixel(img, x + tx, y + ty, color)
        if x == x2 and y == y2:
            break
        e2 = 2 * err
        if e2 > -dy:
            err -= dy
            x += sx
        if e2 < dx:
            err += dx
            y += sy

def draw_polygon(img, points, color):
    """Fill polygon using scanline."""
    if len(points) < 3:
        return
    min_y = max(0, min(p[1] for p in points))
    max_y = min(HEIGHT - 1, max(p[1] for p in points))
    for yy in range(min_y, max_y + 1):
        intersections = []
        for i in range(len(points)):
            x1, y1 = points[i]
            x2, y2 = points[(i + 1) % len(points)]
            if y1 == y2:
                continue
            if (y1 <= yy < y2) or (y2 <= yy < y1):
                x = x1 + (yy - y1) * (x2 - x1) / (y2 - y1)
                intersections.append(x)
        intersections.sort()
        for i in range(0, len(intersections), 2):
            if i + 1 < len(intersections):
                x_start = max(0, int(intersections[i]))
                x_end = min(WIDTH - 1, int(intersections[i + 1]))
                for xx in range(x_start, x_end + 1):
                    put_pixel(img, xx, yy, color)

def draw_rounded_rect(img, x, y, w, h, r, color):
    """Draw filled rounded rectangle."""
    draw_ellipse(img, x + r, y + r, r, r, color)
    draw_ellipse(img, x + w - r - 1, y + r, r, r, color)
    draw_ellipse(img, x + r, y + h - r - 1, r, r, color)
    draw_ellipse(img, x + w - r - 1, y + h - r - 1, r, r, color)
    draw_rect(img, x + r, y, w - 2 * r, h, color)
    draw_rect(img, x, y + r, w, h - 2 * r, color)

def create_image():
    """Create the cat bakery scene - NEW COMPOSITION: cat in front, oven smaller on right."""
    img = [[COLORS["bg_wall"] for _ in range(WIDTH)] for _ in range(HEIGHT)]

    # ========== BACKGROUND ==========
    # Floor
    draw_rect(img, 0, 700, WIDTH, 324, COLORS["bg_floor"])

    # Window top-right (moonlit, snowy) - CLOSED sign will be inside
    win_x, win_y, win_w, win_h = 720, 60, 260, 280
    draw_rect(img, win_x, win_y, win_w, win_h, COLORS["night_sky"])
    draw_rect(img, win_x - 5, win_y - 5, win_w + 10, win_h + 10, COLORS["outline"])
    draw_rect(img, win_x, win_y, win_w, win_h, COLORS["night_sky"])
    # Moon
    draw_circle(img, win_x + win_w // 2, win_y + 70, 50, COLORS["moon"])
    # Moon glow
    for r in range(55, 80, 3):
        alpha = int(30 * (1 - (r - 55) / 25))
        for angle in range(0, 360, 5):
            import math
            xx = int(win_x + win_w // 2 + r * math.cos(angle * math.pi / 180))
            yy = int(win_y + 70 + r * math.sin(angle * math.pi / 180))
            put_pixel(img, xx, yy, (COLORS["moon"][0], COLORS["moon"][1], COLORS["moon"][2], alpha))
    # Snow on windowsill
    draw_rect(img, win_x - 5, win_y + win_h, win_w + 10, 15, COLORS["snow"])
    # Snowflakes
    for i in range(25):
        sx = win_x + 15 + (i * 37) % (win_w - 30)
        sy = win_y + 15 + (i * 41) % (win_h - 90)
        draw_circle(img, sx, sy, 2, COLORS["snow"])

    # String lights across top
    for i in range(12):
        lx = 60 + i * 75
        ly = 50
        draw_circle(img, lx, ly, 8, COLORS["lights"])
        draw_circle(img, lx, ly, 4, (255, 255, 200))

    # Garland across upper wall
    garland_y = 300
    for i in range(18):
        gx = 80 + i * 50
        draw_ellipse(img, gx, garland_y, 12, 6, COLORS["garland"])
        if i % 3 == 0:
            draw_circle(img, gx, garland_y - 6, 4, COLORS["garland_berry"])
        if i % 4 == 1:
            draw_circle(img, gx + 10, garland_y + 2, 3, COLORS["lights"])

    # ========== OVEN (SMALLER, on RIGHT side, drawn FIRST so cat goes in front) ==========
    oven_x, oven_y = 680, 480
    oven_w, oven_h = 280, 240

    # Oven body
    draw_rounded_rect(img, oven_x, oven_y, oven_w, oven_h, 12, COLORS["oven_body"])

    # Oven door (slightly ajar, showing tray inside)
    door_x, door_y = oven_x + 20, oven_y + 30
    door_w, door_h = 220, 160
    draw_rounded_rect(img, door_x, door_y, door_w, door_h, 8, COLORS["oven_door"])
    # Door glass (dark, showing fire glow)
    glass_x, glass_y = door_x + 15, door_y + 15
    glass_w, glass_h = door_w - 30, door_h - 30
    draw_rounded_rect(img, glass_x, glass_y, glass_w, glass_h, 4, COLORS["oven_glass"])
    # Fire glow inside
    for i in range(4):
        fx = glass_x + glass_w // 2 + (i * 2 - 3) * 35 // 2
        fy = glass_y + glass_h - 35
        draw_ellipse(img, fx, fy, 20, 12, COLORS["fire_glow"])

    # Oven handle (on right side of door)
    draw_rounded_rect(img, door_x + door_w - 12, door_y + door_h // 2 - 18, 12, 36, 4, COLORS["outline"])

    # Oven top vents
    for i in range(3):
        vx = oven_x + 50 + i * 80
        vy = oven_y + 12
        draw_rect(img, vx, vy, 25, 6, COLORS["outline"])

    # Garland on oven hood
    for i in range(6):
        gx = oven_x + 30 + i * 40
        gy = oven_y - 8
        draw_ellipse(img, gx, gy, 10, 5, COLORS["garland"])
        if i % 3 == 0:
            draw_circle(img, gx, gy - 5, 3, COLORS["garland_berry"])
        if i % 4 == 1:
            draw_circle(img, gx + 8, gy, 2, COLORS["lights"])

    # ========== COUNTER (runs across bottom) ==========
    counter_y = 720
    draw_rect(img, 60, counter_y, 904, 160, COLORS["counter"])
    draw_line(img, 60, counter_y, 964, counter_y, (0xA0, 0x70, 0x40), 3)

    # Flour dust on counter
    for i in range(70):
        fx = 80 + (i * 37) % 880
        fy = counter_y + 15 + (i * 13) % 120
        draw_circle(img, fx, fy, 1 + (i % 3), COLORS["flour"])
        for _ in range(2):
            sx = fx + (i * 7) % 8 - 4
            sy = fy + (i * 11) % 8 - 4
            put_pixel(img, sx, sy, COLORS["flour"])

    # Gingerbread cats on counter
    for i in range(7):
        gx = 100 + i * 120
        gy = counter_y - 55
        draw_ellipse(img, gx, gy, 16, 20, COLORS["gingerbread"])
        draw_circle(img, gx, gy - 22, 10, COLORS["gingerbread"])
        draw_ellipse(img, gx - 16, gy - 6, 10, 6, COLORS["gingerbread"])
        draw_ellipse(img, gx + 16, gy - 6, 10, 6, COLORS["gingerbread"])
        draw_ellipse(img, gx - 8, gy + 18, 6, 12, COLORS["gingerbread"])
        draw_ellipse(img, gx + 8, gy + 18, 6, 12, COLORS["gingerbread"])
        draw_circle(img, gx - 4, gy - 24, 1, COLORS["ginger_trim"])
        draw_circle(img, gx + 4, gy - 24, 1, COLORS["ginger_trim"])
        draw_line(img, gx - 6, gy - 18, gx + 6, gy - 18, COLORS["ginger_trim"], 1)
        draw_circle(img, gx, gy - 2, 1, COLORS["ginger_trim"])
        draw_circle(img, gx, gy + 4, 1, COLORS["ginger_trim"])

    # Mince pies on counter
    for i in range(5):
        px = 150 + i * 160
        py = counter_y - 45
        draw_ellipse(img, px, py, 20, 12, COLORS["pie_crust"])
        draw_ellipse(img, px, py - 6, 18, 10, COLORS["pie_filling"])
        # Star on top
        for arm in range(5):
            angle = arm * 72 - 90
            import math
            x1 = int(px + 7 * math.cos(angle * math.pi / 180))
            y1 = int(py - 6 + 7 * math.sin(angle * math.pi / 180))
            x2 = int(px + 3 * math.cos((angle + 36) * math.pi / 180))
            y2 = int(py - 6 + 3 * math.sin((angle + 36) * math.pi / 180))
            draw_line(img, x1, y1, x2, y2, COLORS["ginger_trim"], 2)

    # ========== LARGE CAT IN FRONT (drawn AFTER oven so it's visible) ==========
    cat_cx = 320
    cat_cy = 560

    # Cat shadow on floor
    draw_ellipse(img, cat_cx, 695, 140, 25, (0, 0, 0, 40))

    # Tail (curved up behind cat)
    tail_points = [
        (cat_cx - 110, cat_cy + 60),
        (cat_cx - 150, cat_cy + 30),
        (cat_cx - 165, cat_cy - 20),
        (cat_cx - 155, cat_cy - 50),
        (cat_cx - 125, cat_cy - 20),
        (cat_cx - 115, cat_cy + 20),
    ]
    draw_polygon(img, tail_points, COLORS["cat_body"])
    for i in range(4):
        tp = [(cat_cx - 115 + i * 10, cat_cy + 45 - i * 15),
              (cat_cx - 135 + i * 10, cat_cy + 25 - i * 15),
              (cat_cx - 130 + i * 10, cat_cy + 35 - i * 15),
              (cat_cx - 110 + i * 10, cat_cy + 55 - i * 15)]
        draw_polygon(img, tp, COLORS["cat_stripe"])

    # Back legs
    draw_ellipse(img, cat_cx - 60, cat_cy + 90, 40, 55, COLORS["cat_body"])
    draw_ellipse(img, cat_cx - 10, cat_cy + 90, 40, 55, COLORS["cat_body"])
    # Back paws
    draw_ellipse(img, cat_cx - 70, cat_cy + 135, 35, 18, COLORS["cat_body"])
    draw_ellipse(img, cat_cx - 20, cat_cy + 135, 35, 18, COLORS["cat_body"])

    # Body (large oval)
    draw_ellipse(img, cat_cx, cat_cy, 130, 95, COLORS["cat_body"])
    # Belly white patch
    draw_ellipse(img, cat_cx, cat_cy + 15, 70, 60, COLORS["cat_white"])

    # Stripes on body
    for i in range(6):
        sx = cat_cx - 100 + i * 35
        sy = cat_cy - 60
        draw_ellipse(img, sx, sy, 10, 70, COLORS["cat_stripe"])

    # Front right leg (holding tray)
    # Arm
    draw_ellipse(img, cat_cx + 60, cat_cy + 20, 50, 25, COLORS["cat_body"])
    # Paw holding tray
    paw_x = cat_cx + 110
    paw_y = cat_cy + 30
    draw_ellipse(img, paw_x, paw_y, 30, 38, COLORS["cat_body"])
    draw_circle(img, paw_x - 10, paw_y + 18, 7, COLORS["cat_white"])
    draw_circle(img, paw_x, paw_y + 22, 8, COLORS["cat_white"])
    draw_circle(img, paw_x + 10, paw_y + 18, 7, COLORS["cat_white"])

    # Front left leg (on counter)
    draw_ellipse(img, cat_cx - 70, cat_cy + 40, 35, 60, COLORS["cat_body"])
    lp_x = cat_cx - 70
    lp_y = cat_cy + 90
    draw_ellipse(img, lp_x, lp_y, 35, 22, COLORS["cat_body"])
    draw_circle(img, lp_x - 12, lp_y + 8, 6, COLORS["cat_white"])
    draw_circle(img, lp_x, lp_y + 12, 7, COLORS["cat_white"])
    draw_circle(img, lp_x + 12, lp_y + 8, 6, COLORS["cat_white"])

    # TRAY with gingerbread cats (held by right paw)
    tray_x = paw_x - 15
    tray_y = paw_y - 55
    tray_w, tray_h = 140, 28
    draw_rounded_rect(img, tray_x, tray_y, tray_w, tray_h, 4, COLORS["tray"])
    # Gingerbread cats on tray
    for i in range(4):
        gx = tray_x + 18 + i * 30
        gy = tray_y - 22
        draw_ellipse(img, gx, gy, 10, 14, COLORS["gingerbread"])
        draw_circle(img, gx, gy - 16, 7, COLORS["gingerbread"])
        draw_ellipse(img, gx - 10, gy - 2, 7, 3, COLORS["gingerbread"])
        draw_ellipse(img, gx + 10, gy - 2, 7, 3, COLORS["gingerbread"])
        draw_ellipse(img, gx - 5, gy + 12, 3, 7, COLORS["gingerbread"])
        draw_ellipse(img, gx + 5, gy + 12, 3, 7, COLORS["gingerbread"])
        draw_circle(img, gx - 2, gy - 18, 1, COLORS["ginger_trim"])
        draw_circle(img, gx + 2, gy - 18, 1, COLORS["ginger_trim"])
        draw_line(img, gx - 3, gy - 12, gx + 3, gy - 12, COLORS["ginger_trim"], 1)

    # Head
    head_x = cat_cx - 60
    head_y = cat_cy - 85
    draw_ellipse(img, head_x, head_y, 80, 70, COLORS["cat_body"])
    # Muzzle
    draw_ellipse(img, head_x + 15, head_y + 18, 40, 30, COLORS["cat_white"])
    # Whisker pads
    draw_ellipse(img, head_x, head_y + 22, 18, 12, COLORS["cat_white"])
    draw_ellipse(img, head_x + 40, head_y + 22, 18, 12, COLORS["cat_white"])

    # Ears
    draw_triangle(img, head_x - 28, head_y - 35, head_x - 5, head_y - 65, head_x + 22, head_y - 35, COLORS["cat_body"])
    draw_triangle(img, head_x - 18, head_y - 30, head_x - 5, head_y - 55, head_x + 12, head_y - 30, COLORS["cat_white"])
    draw_triangle(img, head_x + 38, head_y - 35, head_x + 55, head_y - 65, head_x + 78, head_y - 35, COLORS["cat_body"])
    draw_triangle(img, head_x + 48, head_y - 30, head_x + 55, head_y - 55, head_x + 68, head_y - 30, COLORS["cat_white"])

    # Eyes (large, expressive, caught-in-act look)
    draw_ellipse(img, head_x - 10, head_y - 2, 24, 30, COLORS["cat_white"])
    draw_ellipse(img, head_x - 10, head_y, 15, 22, COLORS["cat_eye"])
    draw_ellipse(img, head_x - 8, head_y, 8, 12, COLORS["cat_pupil"])
    draw_circle(img, head_x - 15, head_y - 5, 4, (255, 255, 255))

    draw_ellipse(img, head_x + 30, head_y - 2, 24, 30, COLORS["cat_white"])
    draw_ellipse(img, head_x + 30, head_y, 15, 22, COLORS["cat_eye"])
    draw_ellipse(img, head_x + 32, head_y, 8, 12, COLORS["cat_pupil"])
    draw_circle(img, head_x + 25, head_y - 5, 4, (255, 255, 255))

    # Nose
    draw_ellipse(img, head_x + 15, head_y + 25, 10, 6, (0xE0, 0x80, 0x80))
    # Mouth - surprised "caught" expression
    draw_line(img, head_x + 15, head_y + 33, head_x + 15, head_y + 48, COLORS["outline"], 2)
    draw_ellipse(img, head_x + 15, head_y + 42, 15, 8, COLORS["outline"])

    # Whiskers (with flour dust)
    for i in range(5):
        wy = head_y + 25 + i * 4
        draw_line(img, head_x - 10, wy, head_x - 65, wy - 3, COLORS["outline"], 1)
        draw_line(img, head_x + 40, wy, head_x + 95, wy - 3, COLORS["outline"], 1)
        draw_circle(img, head_x - 50, wy - 2, 2, COLORS["flour"])
        draw_circle(img, head_x + 80, wy - 2, 2, COLORS["flour"])

    # Eyebrows (worried/caught expression)
    draw_line(img, head_x - 35, head_y - 40, head_x - 5, head_y - 45, COLORS["cat_stripe"], 3)
    draw_line(img, head_x + 15, head_y - 45, head_x + 45, head_y - 40, COLORS["cat_stripe"], 3)

    # Chef's hat
    hat_base_y = head_y - 60
    draw_rect(img, head_x - 50, hat_base_y, 100, 14, COLORS["chef_band"])
    draw_ellipse(img, head_x, hat_base_y - 50, 40, 55, COLORS["chef_hat"])
    draw_circle(img, head_x, hat_base_y - 100, 22, COLORS["chef_hat"])
    draw_line(img, head_x - 50, hat_base_y, head_x - 40, hat_base_y - 60, COLORS["outline"], 2)
    draw_line(img, head_x + 50, hat_base_y, head_x + 40, hat_base_y - 60, COLORS["outline"], 2)

    # Apron
    apron_top = cat_cy - 30
    apron_left = cat_cx - 80
    apron_right = cat_cx + 80
    apron_bottom = cat_cy + 110
    draw_polygon(img, [
        (apron_left, apron_top),
        (apron_right, apron_top),
        (cat_cx + 100, apron_bottom),
        (cat_cx - 100, apron_bottom),
    ], COLORS["apron"])
    draw_rect(img, head_x - 5, head_y + 35, 10, 40, COLORS["apron"])
    draw_rounded_rect(img, cat_cx - 25, cat_cy + 30, 50, 35, 6, (0xC0, 0x30, 0x25))
    for i in range(12):
        fx = cat_cx - 35 + (i * 17) % 70
        fy = cat_cy + 20 + (i * 11) % 70
        draw_circle(img, fx, fy, 2, COLORS["flour"])

    # Flour dust on cat body
    for i in range(35):
        fx = cat_cx - 100 + (i * 43) % 200
        fy = cat_cy - 60 + (i * 29) % 140
        draw_circle(img, fx, fy, 2, COLORS["flour"])
        for _ in range(2):
            sx = fx + (i * 7) % 6 - 3
            sy = fy + (i * 11) % 6 - 3
            put_pixel(img, sx, sy, COLORS["flour"])

    # ========== CLOSED SIGN (inside window, no text - just red rectangle) ==========
    sign_x = win_x + 30
    sign_y = win_y + win_h - 60
    sign_w = win_w - 60
    sign_h = 40
    draw_rounded_rect(img, sign_x, sign_y, sign_w, sign_h, 6, COLORS["closed_sign"])
    # Simple "CLOSED" as 6 white rectangles (abstract, readable at glance)
    for i in range(6):
        lx = sign_x + 10 + i * (sign_w - 20) // 6
        ly = sign_y + 8
        lw = (sign_w - 20) // 6 - 4
        lh = 24
        draw_rect(img, lx, ly, lw, lh, COLORS["closed_text"])

    # ========== OUTLINES (storybook style, drawn last) ==========
    outline_color = COLORS["outline"]

    # Cat outline - head
    for angle in range(0, 360, 2):
        import math
        xx = int(head_x + 80 * math.cos(angle * math.pi / 180) * 0.9)
        yy = int(head_y + 70 * math.sin(angle * math.pi / 180))
        put_pixel(img, xx, yy, outline_color)

    # Ears outline
    draw_line(img, head_x - 28, head_y - 35, head_x - 5, head_y - 65, outline_color, 2)
    draw_line(img, head_x - 5, head_y - 65, head_x + 22, head_y - 35, outline_color, 2)
    draw_line(img, head_x + 38, head_y - 35, head_x + 55, head_y - 65, outline_color, 2)
    draw_line(img, head_x + 55, head_y - 65, head_x + 78, head_y - 35, outline_color, 2)

    # Body outline
    for angle in range(0, 360, 2):
        import math
        xx = int(cat_cx + 130 * math.cos(angle * math.pi / 180))
        yy = int(cat_cy + 95 * math.sin(angle * math.pi / 180))
        put_pixel(img, xx, yy, outline_color)

    # Tail outline
    for i in range(len(tail_points) - 1):
        draw_line(img, tail_points[i][0], tail_points[i][1], tail_points[i+1][0], tail_points[i+1][1], outline_color, 2)

    # Apron outline
    draw_line(img, apron_left, apron_top, apron_right, apron_top, outline_color, 2)
    draw_line(img, apron_left, apron_top, cat_cx - 100, apron_bottom, outline_color, 2)
    draw_line(img, apron_right, apron_top, cat_cx + 100, apron_bottom, outline_color, 2)

    # Chef hat outline
    draw_line(img, head_x - 50, hat_base_y, head_x - 40, hat_base_y - 60, outline_color, 2)
    draw_line(img, head_x + 50, hat_base_y, head_x + 40, hat_base_y - 60, outline_color, 2)

    # Oven outline
    for yy in range(oven_y, oven_y + oven_h):
        put_pixel(img, oven_x, yy, outline_color)
        put_pixel(img, oven_x + oven_w - 1, yy, outline_color)
    for xx in range(oven_x, oven_x + oven_w):
        put_pixel(img, xx, oven_y, outline_color)
        put_pixel(img, xx, oven_y + oven_h - 1, outline_color)

    # Door outline
    for yy in range(door_y, door_y + door_h):
        put_pixel(img, door_x, yy, outline_color)
        put_pixel(img, door_x + door_w - 1, yy, outline_color)
    for xx in range(door_x, door_x + door_w):
        put_pixel(img, xx, door_y, outline_color)
        put_pixel(img, xx, door_y + door_h - 1, outline_color)

    # Window outline
    for yy in range(win_y - 5, win_y + win_h + 5):
        put_pixel(img, win_x - 5, yy, outline_color)
        put_pixel(img, win_x + win_w + 4, yy, outline_color)
    for xx in range(win_x - 5, win_x + win_w + 5):
        put_pixel(img, xx, win_y - 5, outline_color)
        put_pixel(img, xx, win_y + win_h + 4, outline_color)

    return img

def write_png(img, path):
    """Write image as PNG using stdlib zlib."""
    png = bytearray(b'\x89PNG\r\n\x1a\n')

    ihdr_data = struct.pack('>IIBBBBB', WIDTH, HEIGHT, 8, 2, 0, 0, 0)
    ihdr_crc = zlib.crc32(b'IHDR' + ihdr_data) & 0xFFFFFFFF
    png += struct.pack('>I', len(ihdr_data))
    png += b'IHDR'
    png += ihdr_data
    png += struct.pack('>I', ihdr_crc)

    raw = bytearray()
    for y in range(HEIGHT):
        raw.append(0)
        for x in range(WIDTH):
            r, g, b = img[y][x]
            raw.append(r)
            raw.append(g)
            raw.append(b)

    compressed = zlib.compress(raw, level=9)
    idat_crc = zlib.crc32(b'IDAT' + compressed) & 0xFFFFFFFF
    png += struct.pack('>I', len(compressed))
    png += b'IDAT'
    png += compressed
    png += struct.pack('>I', idat_crc)

    iend_crc = zlib.crc32(b'IEND') & 0xFFFFFFFF
    png += struct.pack('>I', 0)
    png += b'IEND'
    png += struct.pack('>I', iend_crc)

    with open(path, 'wb') as f:
        f.write(png)

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    entry_txt_path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(entry_txt_path, 'w') as f:
        f.write('\n')
    
    print(f"Generating {WIDTH}x{HEIGHT} image...")
    img = create_image()
    write_png(img, OUTPUT_PATH)

    size = os.path.getsize(OUTPUT_PATH)
    print(f"Written: {OUTPUT_PATH}")
    print(f"Size: {size} bytes ({size / 1024:.1f} KiB)")
    print(f"Dimensions: {WIDTH}x{HEIGHT}")
    print(f"Gate check: {'PASS' if size <= 1048576 else 'FAIL'} (≤1 MiB)")
    print(f"Gate check: {'PASS' if WIDTH <= 1024 and HEIGHT <= 1024 else 'FAIL'} (≤1024×1024)")

    with open(__file__, 'r') as f:
        src = f.read()
    print(f"Source chars: {len(src)}")
    
    with open(entry_txt_path, 'r') as f:
        entry_txt = f.read()
    print(f"entry.txt chars: {len(entry_txt)} (lines: {len(entry_txt.splitlines())})")

if __name__ == '__main__':
    main()