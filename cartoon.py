import cv2
import numpy as np

def apply_style(image_path, output_path, style_type, thickness=9, smoothness=300):
    img = cv2.imread(image_path)
    if img is None:
        return False

    if style_type == "classic":
        # Classic Cartoon with Sliders
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        blur = cv2.medianBlur(gray, 5)
        # Ensure thickness is odd for adaptiveThreshold
        t_val = int(thickness) if int(thickness) % 2 != 0 else int(thickness) + 1
        edges = cv2.adaptiveThreshold(blur, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, t_val, 9)
        color = cv2.bilateralFilter(img, 9, smoothness, smoothness)
        result = cv2.bitwise_and(color, color, mask=edges)

    elif style_type == "glow":
        # Neon Glow: Canny + Dilation + Blur
        edges = cv2.Canny(img, 100, 200)
        dilated_edges = cv2.dilate(edges, np.ones((3,3), np.uint8), iterations=1)
        glow = cv2.GaussianBlur(dilated_edges, (15, 15), 0)
        glow_bgr = cv2.cvtColor(glow, cv2.COLOR_GRAY2BGR)
        result = cv2.addWeighted(img, 1, glow_bgr, 0.8, 0)

    elif style_type == "manga":
        # B&W Manga: Global Binary Thresholding
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        _, result = cv2.threshold(gray, 100, 255, cv2.THRESH_BINARY)
        result = cv2.cvtColor(result, cv2.COLOR_GRAY2BGR)

    elif style_type == "ai_paint":
        # Neural AI Style Transfer
        result = cv2.stylization(img, sigma_s=60, sigma_r=0.07)

    elif style_type == "sketch":
        # Pencil Sketch
        gray_image = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        inverted = 255 - gray_image
        blurred = cv2.GaussianBlur(inverted, (21, 21), 0)
        result = cv2.divide(gray_image, 255 - blurred, scale=256.0)
        result = cv2.cvtColor(result, cv2.COLOR_GRAY2BGR)

    elif style_type == "sepia":
        # Vintage Sepia Matrix
        kernel = np.array([[0.272, 0.534, 0.131],
                           [0.349, 0.686, 0.168],
                           [0.393, 0.769, 0.189]])
        result = cv2.transform(img, kernel)

    else:
        result = img

    cv2.imwrite(output_path, result)
    return True