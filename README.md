## OpenCV Shape Detection and Core Operations — Notes and Script Guide

Comprehensive, skimmable notes and a script-by-script guide based on this folder. Use this as a future reference for OpenCV basics and shape detection.

### What’s inside (high-level)
- **Image basics**: loading, saving, viewing, dimensions, grayscale, resize, crop, rotate, flip, blur/filters, thresholding, edges.
- **Drawing**: lines, rectangles, circles, polygons, text.
- **Logic ops**: bitwise AND/OR/NOT for masking/composition.
- **Contours**: extraction and visualization.
- **Shape detection**: polygon approximation, aspect ratios, circularity.
- **Video**: capture from camera, save to disk, play AVI.

---

## Setup and running
- **Python packages**: `opencv-python`, `numpy` (already in `myvenv`).
- **Activate venv (Windows)**: `myvenv\Scripts\Activate.ps1` (PowerShell) or `myvenv\Scripts\activate.bat` (CMD)
- **Run any script**: `python script_name.py`
- **Close windows**: press any key in image windows; for video, press `q` to quit.
- **Windows paths**: use raw strings `r'path\to\file.png'` or forward slashes `path/to/file.png`.

---

## Image fundamentals (cheat sheet)
- **BGR image**: NumPy array `(H, W, 3)` in BGR order.
- **Grayscale**: `(H, W)` single-channel.
- **Read/Write/View**
  - `cv2.imread(path[, flags])`, `cv2.imwrite(path, img)`, `cv2.imshow(title, img)`
  - `cv2.waitKey(ms)` then `cv2.destroyAllWindows()`
- **Info**: `h, w, c = img.shape`
- **Resize**: `cv2.resize(img, (W, H), interpolation=cv2.INTER_AREA)` (best for downscale)
- **Crop**: `img[y1:y2, x1:x2]`
- **Rotate/Flip**: `cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)`, `cv2.flip(img, 0|1)`
- **Color convert**: `cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)`

---

## Filtering and edges
- **Gaussian blur**: `cv2.GaussianBlur(img, (5,5), 0)` (denoise)
- **Box/mean blur**: `cv2.blur(img, (5,5))`
- **Median blur**: `cv2.medianBlur(img, 5)` (salt-pepper noise)
- **Bilateral**: `cv2.bilateralFilter(img, 9, 75, 75)` (preserve edges)
- **Custom filter (sharpen)**: `cv2.filter2D(img, -1, kernel)`
- **Canny edges**: `cv2.Canny(gray, 100, 200)`

---

## Thresholding (binarization)
- **Global**: `cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)`
- **Inverse**: `cv2.THRESH_BINARY_INV` if object is darker
- **Otsu**: `cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY+cv2.THRESH_OTSU)`
- **Adaptive**: `cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 11, 2)`

---

## Morphology (mask cleanup)
- Create kernel: `cv2.getStructuringElement(cv2.MORPH_RECT, (k,k))`
- **Open** (remove dots): `cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)`
- **Close** (fill holes): `cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)`

---

## Contours — key APIs
- Find: `contours, hierarchy = cv2.findContours(binary, mode, method)`
  - **Mode**: `cv2.RETR_EXTERNAL` (outer only) or `cv2.RETR_TREE` (full hierarchy)
  - **Method**: `cv2.CHAIN_APPROX_SIMPLE` (compressed) or `NONE` (all points)
- Features:
  - **Area**: `cv2.contourArea(c)` | **Perimeter**: `cv2.arcLength(c, True)`
  - **Centroid**: `M = cv2.moments(c)` → `(M['m10']/M['m00'], M['m01']/M['m00'])`
  - **Bounding box**: `cv2.boundingRect(c)` → `(x,y,w,h)`
  - **Rotated box**: `cv2.minAreaRect(c)` (width, height, angle)
  - **Hull**: `cv2.convexHull(c)` | **Solidity**: `area/hull_area`
  - **Circularity**: `4πA / P^2` (≈ 1 for circles)
- Draw: `cv2.drawContours(img, [c], -1, (0,255,0), 2)`

---

## Shape detection (how it works in this project)
- Pipeline used in `shapeDetection.py`:
  - Resize → Grayscale → Threshold (127) → `findContours` → pick largest → `approxPolyDP` → classify → draw/label
- **Polygon approximation**:
  - `epsilon = 0.02 * cv2.arcLength(c, True)`; `approx = cv2.approxPolyDP(c, epsilon, True)`
  - `len(approx)` gives vertices. Heuristics:
    - 3 → Triangle
    - 4 → Square vs Rectangle by aspect ratio `w/h` from `cv2.boundingRect(approx)` (≈1 → Square)
    - 5 → Pentagon; 6 → Hexagon; >6 → Circle (heuristic)
- Improvements you can add:
  - Use `cv2.RETR_EXTERNAL` to ignore holes
  - Use `cv2.minAreaRect` for rotation-aware square vs rectangle
  - Use circularity (> 0.85) or `cv2.HoughCircles` for circles
  - Filter small contours by area before classifying
  - Optionally detect and label all contours, not just the largest

---

## Drawing primitives and text
- **Line**: `cv2.line(img, pt1, pt2, color, thickness)`
- **Rectangle**: `cv2.rectangle(img, (x1,y1), (x2,y2), color, thickness)`
- **Circle**: `cv2.circle(img, center, radius, color, thickness)`
- **Polygon**: `cv2.polylines(img, [points], isClosed=True, color, thickness)`
- **Text**: `cv2.putText(img, 'OpenCV', org, cv2.FONT_HERSHEY_SIMPLEX, scale, color, thickness)`

---

## Bitwise operations (mask logic)
- `cv2.bitwise_and(a, b)`, `cv2.bitwise_or(a, b)`, `cv2.bitwise_not(a)`
- Useful for combining masks and images (e.g., keep only parts inside a shape)

---

## Video
- **Capture camera**: `cv2.VideoCapture(0)` → loop → `cv2.imshow` → break on `'q'`
- **Write video**: `cv2.VideoWriter_fourcc(*'XVID')`; `cv2.VideoWriter('output.avi', fourcc, 20.0, (640,480))`
- **Play AVI**: `cv2.VideoCapture('output.avi')` and display frames in a loop

---

## Script-by-script guide (this folder)

- `loading.py`
  - Read and show `imageYuvi.jpg`. Basics of `imread`, `imshow`, `waitKey`, `destroyAllWindows`.

- `savingImg.py`
  - Save an image to `output.jpg` and print success.

- `dimensions.py`
  - Print `(height, width, channels)` via `image.shape`.

- `grayScale.py`, `Assignment01.py`
  - Convert to grayscale and display; `Assignment01.py` also writes `new_gray_image.jpg`.

- `ImageManipulation.py`
  - Resize, crop, rotate, flip, grayscale, blur; shows each result in separate windows.

- `LineDrawing.py`
  - Draw a line on `imageYuvi.jpg` with chosen color and thickness.

- `textDrawing.py`
  - Resize and draw text using `cv2.putText`.

- `drawingfigures.py`
  - Create synthetic shapes on a blank canvas: rectangle, circle, line, text, polygon (pentagon). Saves to `output_figures/` and displays all.

- `filteringImages.py`
  - Gaussian, box, median, bilateral, and sharpening via `filter2D`. Shows each filtered image.

- `ImageProcessing.py`
  - End-to-end: binary threshold, adaptive threshold, Canny, bitwise AND/OR/NOT; displays all.

- `ThresholdImage.py`
  - Resize and global threshold with value 127; show original and mask.

- `CannyImageDetection.py`
  - Canny edges with thresholds 100 and 200 on `anime.webp`.

- `findingContours.py`
  - Load `triangle.webp`, threshold, find and draw all contours.
  - IMPORTANT: fix line `img=cv2.r` → remove or replace with a valid call (likely a typo).

- `BinaryOperation.py`
  - Demonstrates bitwise AND/OR/NOT on simple synthetic rectangle/circle images.

- `shapeDetection.py`
  - Detects the largest shape in an image:
    - Resize to 400×400 (`INTER_AREA`)
    - Grayscale → threshold (127)
    - `findContours` (`RETR_TREE`, `CHAIN_APPROX_SIMPLE`)
    - Pick largest by `cv2.contourArea`
    - Approximation: `epsilon = 0.02 * perimeter`
    - Classify by vertices and aspect ratio (square vs rectangle)
    - Draw contour and label with `cv2.putText`
  - Test call (at bottom) uses `output_figures\polygon.png` (ensure this exists).

- `VideoProcessing.py`
  - Simple webcam preview; press `q` to exit.

- `saving_Video,py` (filename contains a comma)
  - Captures from camera, writes `output.avi` at 20 FPS (640×480), press `q` to snapshot `test.jpg` and exit.
  - TIP: consider renaming to `saving_Video.py` (without comma).

- `play_avi_file.py`
  - Opens and plays `output.avi`, prints video properties (resolution, FPS, total frames).

---

## Practical defaults and tuning (quick reference)
- **Threshold**: start with 127; try Otsu if lighting varies; invert if object is dark.
- **Canny**: `(100, 200)` or `(50, 150)` depending on noise.
- **Blur**: Gaussian `(5,5)`; median `5` for salt-and-pepper noise.
- **Approx epsilon**: `0.01–0.04 * perimeter` (use `0.02` for clean shapes).
- **Min contour area**: e.g., `> 0.001 * (W*H)` to ignore noise.
- **Aspect ratio range for square**: `0.95–1.05`.

---

## Common pitfalls and fixes
- **Path issues on Windows**: use raw strings or forward slashes.
- **Contours too noisy**: blur + morphology; filter by area; use `RETR_EXTERNAL`.
- **Square misread as rectangle**: use `cv2.minAreaRect` for rotation-aware ratio.
- **Circle misread**: compute circularity or use `cv2.HoughCircles`.
- **Broken edges**: increase blur, perform closing, lower Canny thresholds.
- **Typos**: fix `findingContours.py` line `img=cv2.r` (remove/replace).

---

## Next steps (suggested improvements)
- Detect and label all shapes (iterate over all contours) in `shapeDetection.py`.
- Use `minAreaRect` and circularity for more robust classification.
- Save outputs (`cv2.imwrite`) and optionally show intermediate images (`gray`, `thresh`, `edges`) for debugging.
- Add CLI args (e.g., `--image path`), and a requirements.txt for portability.
