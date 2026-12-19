# Optical Character Recognition (OCR)

## Objective
Extract the deposit amount [ocr1=RM60.00, Eng] [ ocr2=RM1,000.00, Malay]

## Approach
1. Imports and Setup

- OpenCV (cv2) handles image processing, re handles pattern matching, matplotlib shows the cropped image and easyocr reads the text
- orc model loads at the start as loading is slow
- keywords are the words the most likely appear in the receipt near the total amount

2. Image processing

- grayscale removes colour, resize x3 to make small digits larger
- CLACHE improve contrast, blur and addWeighted is an unsharp mask that sharpens the text edges

3. Amount pattern and remove prefix

- if text starts with "RM", drop the RM
- assume first 2 characters are a misread and drop them, keep result if is valid above 0
- if fails, remove leading non-digit characters

4. Read image, find and crop keywords

- return each text with box position and confidence score
- crop is enlarged x2, max & min stop the crop from exceeding the image
- limit the character of the OCR to prevent random letters

5. Format the keywords

- sort and join in one string, remove spaces when necessary
- remove the prefix and check the proper amount
- converts text to number and average confidence is shown

6. Final result output

- check if there is any candidates in the list
- select highest average confidence if consists several keywords
- below 0.5 is low confidence
- loop and check the image

## Technologies and Tools

Python, OpenCV, EasyOCR, Matplotlib, Regular expressions

## Steps to Reproduce

1. Check python version
2. Install required libraries
3. Create and activate a virtual environment to provide project a separate space
4. Put both images into the OCR folder
5. Run python main.py
6. Expected output for image1 is RM60.00, image2 is RM1,000.00

## Limitations and Future Work

- crops are in fixed pixel values, so different image might be in different size
    -> implement adaptive cropping techniques based on image dimensions and text bounding boxes
- relies on detecting keyword as they might not be clear to detect
    -> implement monetary detection approach independently when keywords cant be recognised