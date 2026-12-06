import cv2
from hand_tracking import HandTracker
from gesture import GestureDetector
from draw import Drawer
from effects import ParticleSystem

def main():
    cap = cv2.VideoCapture(0)
    cap.set(3, 1280)
    cap.set(4, 720)

    tracker = HandTracker()
    gesture = GestureDetector()
    drawer = Drawer()
    particles = ParticleSystem()

    # 🔥 SUPER VIVID COLORS
    colors = [
        (255, 0, 0),     # blue
        (0, 255, 0),     # green
        (0, 0, 255),     # red
        (255, 255, 0),   # cyan
        (255, 0, 255),   # magenta
        (0, 255, 255),   # yellow
        (255, 128, 0),   # orange
        (128, 0, 255),   # purple
        (0, 128, 255),   # sky blue
        (128, 255, 0),   # lime
        (255, 255, 255), # white
        (255, 50, 150),  # neon pink
        (128, 128, 0),   # olive
        (0, 0, 51),      # navy
        (102, 102, 0),   # dark yellow
    ]

    color_index = 0
    cooldown = 0
    clear_frames = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)

        # 🔥 qora fon
        black = frame.copy()
        black[:] = (0, 0, 0)

        hands = tracker.find_hands(frame, black)

        clear_count = 0

        if hands:
            for i, hand in enumerate(hands):

                h, w, _ = frame.shape

                # 👉 index barmoq uchi
                x = int(hand.landmark[8].x * w)
                y = int(hand.landmark[8].y * h)

                # 🧹 CLEAR
                if gesture.is_clear(hand):
                    clear_count += 1

                # 🎨 COLOR CHANGE
                if gesture.is_color(hand) and cooldown == 0:
                    color_index = (color_index + 1) % len(colors)
                    drawer.set_color(colors[color_index])
                    cooldown = 10

                # 🧽 ERASER
                elif gesture.is_pinch(hand, w, h):
                    drawer.erase(x, y)

                    # 🔥 eraser indicator
                    cv2.circle(black, (x, y), 40, (0, 255, 0), 2)

                    drawer.reset_hand(i)
                    continue

                # ✍️ DRAW
                elif gesture.is_index(hand):
                    drawer.draw(frame, i, x, y)
                    particles.add(x, y, drawer.color)

                else:
                    drawer.reset_hand(i)

        # 🔥 CLEAR LOGIC (stabil)
        if clear_count >= 2:
            clear_frames += 1
        else:
            clear_frames = 0

        if clear_frames > 5:
            drawer.canvas = None
            drawer.prev_points = {}
            clear_frames = 0

        if cooldown > 0:
            cooldown -= 1

        # 🔥 NEON DRAW
        canvas = drawer.get_canvas()

        if canvas is not None:
            frame = cv2.addWeighted(black, 1, canvas, 1, 0)
        else:
            frame = black

        # 🌟 particle
        particles.update(frame)

        cv2.imshow("AI DRAW NEON FINAL", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()