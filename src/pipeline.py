import cv2
from pathlib import Path
from lane_detector import (
    apply_canny_detector,
    mask_region_of_interest,
    detect_lines,
    draw_lines_on_image
)

# Define base paths
BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"
RESULTS_DIR = BASE_DIR / "results"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

def run_lane_detection_pipeline():
    """
    Executes the full lane detection pipeline on the input image
    and saves the result.
    """
    print("Starting the lane detection pipeline...")

    # 1. Load the input image
    input_image_path = DATA_DIR / "road.png"
    image = cv2.imread(str(input_image_path))
    if image is None:
        raise FileNotFoundError(f"Could not read the image at {input_image_path}")
    print("Image loaded successfully.")

    # 2. Apply Canny edge detection
    edges = apply_canny_detector(image)
    
    # 3. Mask the region of interest
    masked_edges = mask_region_of_interest(edges)
    
    # 4. Detect lines using Hough Transform
    lines = detect_lines(masked_edges)
    
    # 5. Draw the detected lines on the original image
    output_image = draw_lines_on_image(image, lines)
    print("Lane detection complete.")

    # 6. Save the final image
    output_path = RESULTS_DIR / "lanes_detected.png"
    cv2.imwrite(str(output_path), output_image)
    print(f"Pipeline finished. Output image saved to {output_path}")

if __name__ == "__main__":
    run_lane_detection_pipeline()