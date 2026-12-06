import cv2
import numpy as np

class Drawer:
    def __init__(self):
        self.prev_points = {}
        self.canvas = None
        self.color = (255, 0, 255)
        self.brush_size = 6  # 🔥 biroz qalinroq

    def set_color(self, color):
        # 🔥 SUPER BRIGHT (neon boost)
        self.color = tuple(min(255, int(c * 2)) for c in color)

    def set_brush(self, size):
        self.brush_size = size

    def draw(self, frame, hand_id, x, y):
        if self.canvas is None:
            self.canvas = np.zeros_like(frame)

        if hand_id not in self.prev_points:
            self.prev_points[hand_id] = (x, y)
            return

        prev_x, prev_y = self.prev_points[hand_id]

        # 🔥 line bug fix
        if abs(x - prev_x) > 100 or abs(y - prev_y) > 100:
            self.prev_points[hand_id] = (x, y)
            return

        dx = x - prev_x
        dy = y - prev_y
        steps = max(abs(dx), abs(dy))

        for i in range(steps):
            xi = int(prev_x + dx * i / steps)
            yi = int(prev_y + dy * i / steps)
            cv2.circle(self.canvas, (xi, yi), self.brush_size, self.color, -1)

        self.prev_points[hand_id] = (x, y)

    def get_canvas(self):
        if self.canvas is None:
            return None

        # 🔥 NEON GLOW (oq chiziqsiz!)
        blur = cv2.GaussianBlur(self.canvas, (15, 15), 0)
        glow = cv2.addWeighted(self.canvas, 1, blur, 2, 0)

        return glow

    def erase(self, x, y):
        if self.canvas is not None:
            cv2.circle(self.canvas, (x, y), 60, (0, 0, 0), -1)

    def reset_hand(self, hand_id):
        if hand_id in self.prev_points:
            del self.prev_points[hand_id]