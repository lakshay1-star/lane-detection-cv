import cv2
import numpy as np
from typing import List, Tuple

def apply_canny_detector(image: np.ndarray) -> np.ndarray:
    """
    Applies the Canny edge detector to an image.

    Args:
        image (np.ndarray): The input image in BGR format.

    Returns:
        np.ndarray: A binary image with detected edges.
    """
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    blurred_image = cv2.GaussianBlur(gray_image, (5, 5), 0)
    canny_edges = cv2.Canny(blurred_image, 50, 150)
    return canny_edges

def mask_region_of_interest(edges: np.ndarray) -> np.ndarray:
    """
    Masks the image to focus on a triangular region of interest where lanes are expected.

    Args:
        edges (np.ndarray): The binary edge-detected image.

    Returns:
        np.ndarray: The masked edge image.
    """
    height, width = edges.shape
    mask = np.zeros_like(edges)
    
    # Define a triangular polygon for the region of interest
    polygon = np.array([[(0, height), (width, height), (width // 2, height // 2)]], np.int32)
    cv2.fillPoly(mask, polygon, 255)
    
    masked_edges = cv2.bitwise_and(edges, mask)
    return masked_edges

def detect_lines(edges: np.ndarray) -> np.ndarray:
    """
    Detects straight lines in the edge image using the Hough Transform.

    Args:
        edges (np.ndarray): The masked, edge-detected image.

    Returns:
        np.ndarray: An array of detected lines, or None if no lines are found.
    """
    return cv2.HoughLinesP(
        edges,
        rho=1,
        theta=np.pi / 180,
        threshold=50,
        minLineLength=100,
        maxLineGap=50
    )

def draw_lines_on_image(image: np.ndarray, lines: np.ndarray) -> np.ndarray:
    """
    Draws the detected lines onto a copy of the original image.

    Args:
        image (np.ndarray): The original input image.
        lines (np.ndarray): The array of lines detected by the Hough Transform.

    Returns:
        np.ndarray: The image with lane lines drawn on it.
    """
    overlay = image.copy()
    if lines is not None:
        for line in lines:
            x1, y1, x2, y2 = line[0]
            cv2.line(overlay, (x1, y1), (x2, y2), (0, 255, 0), 5)
    return overlay