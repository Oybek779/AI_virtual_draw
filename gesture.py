import math

class GestureDetector:

    def fingers(self, hand):
        fingers = []

        # thumb
        if hand.landmark[4].x > hand.landmark[3].x:
            fingers.append(1)
        else:
            fingers.append(0)

        tips = [8, 12, 16, 20]

        for tip in tips:
            if hand.landmark[tip].y < hand.landmark[tip - 2].y:
                fingers.append(1)
            else:
                fingers.append(0)

        return fingers

    # ✍️ DRAW
    def is_index(self, hand):
        return hand.landmark[8].y < hand.landmark[6].y

    # 🧹 CLEAR (tolerant)
    def is_clear(self, hand):
        f = self.fingers(hand)

        index_up = f[1] == 1
        middle_up = f[2] == 1

        others_down = (f[0] == 0) + (f[3] == 0) + (f[4] == 0)

        return index_up and middle_up and others_down >= 2

    # 🎨 COLOR (🔥 FAqat shu joy FIX)
    def is_color(self, hand):
        f = self.fingers(hand)

        thumb = f[0] == 1
        pinky = f[4] == 1

        others_down = (f[1] == 0) + (f[2] == 0) + (f[3] == 0)

        # 🔥 MUHIM FIX:
        # har ikkala qo‘l uchun tashqi tarafni qabul qilamiz
        # (orientation checkni olib tashladik)

        return thumb and pinky and others_down >= 2

    # 🧽 ERASER
    def is_pinch(self, hand, w, h, threshold=25):
        x1 = int(hand.landmark[4].x * w)
        y1 = int(hand.landmark[4].y * h)

        x2 = int(hand.landmark[8].x * w)
        y2 = int(hand.landmark[8].y * h)

        dist = math.hypot(x2 - x1, y2 - y1)
        return dist < threshold

    def get_distance(self, hand, w, h):
        x1 = int(hand.landmark[4].x * w)
        y1 = int(hand.landmark[4].y * h)

        x2 = int(hand.landmark[8].x * w)
        y2 = int(hand.landmark[8].y * h)

        return math.hypot(x2 - x1, y2 - y1)