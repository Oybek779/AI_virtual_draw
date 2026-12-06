import cv2
import time

def show_fps(frame, prev_time):
    current_time = time.time()
    fps = int(1 / (current_time - prev_time + 0.0001))

    cv2.putText(frame, f"FPS: {fps}", (20,40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

    return current_time


def clamp(val, min_val, max_val):
    return max(min_val, min(val, max_val))