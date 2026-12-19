
import cv2
import re
import matplotlib.pyplot as plt
import easyocr

reader=easyocr.Reader(["en"], gpu=False)
keywords=("total", "amount", "jumlah", "amaun")

def image_preprocess(img):
    gray=cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray=cv2.resize(gray, None, fx=3, fy=3, interpolation=cv2.INTER_CUBIC)
    clahe=cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
    enhanced=clahe.apply(gray)
    smooth=cv2.GaussianBlur(enhanced, (0, 0), 1)
    sharp=cv2.addWeighted(enhanced, 1.5,smooth, -0.5, 0)

    return sharp

amount_pattern=re.compile(r"^(?:\d{1,3}(?:,\d{3})+|\d{1,3}(?:\.\d{3})+|\d+)\.\d{2}$")
def remove_prefix(text):
    text=text.upper().replace(" ","")
    if text.startswith("RM"):
        return text[2:]
    two=text[2:]
    if amount_pattern.fullmatch(two) and float(two.replace(",",""))>0: #remove thousand separators
        return two
    return re.sub(r"^\D+","", text) #character not digit

def extract_amount(path):
    img=cv2.imread(path)
    if img is None:
        raise FileNotFoundError(path)
    sharp=image_preprocess(img)
    results=reader.readtext(sharp)
    
    print(f"\n{path}: OCR DETECTED TEXT")
    keyword_positions=[]
    for bbox, text, conf in results: 
        print(f"Detected: {text!r} | Confidence: {conf:.2f}")
        clean_text=re.sub(r"[^a-z]", "", text.lower())

        if any(keyword in clean_text for keyword in keywords):
            xs=[point[0] for point in bbox]
            ys=[point[1] for point in bbox]

            x1, x2=int(min(xs)), int(max(xs))
            y1, y2=int(min(ys)), int(max(ys))

            keyword_positions.append({
                "text": text,
                "bbox": (x1, y1, x2, y2),
                "confidence": conf
            })

    candidates=[]
    print("\nCROPPING")
    for item in keyword_positions:
        print(f"\nKeyword: {item['text']}")
        x1, y1, x2, y2=item["bbox"]

        crop_x1=max(0, x1 - 150) #left padding of keyword
        crop_y1=max(0, y1 + int((y2 - y1) * 0.95)) #top 
        crop_x2=min(sharp.shape[1], x2 + 80) #right
        crop_y2=min(sharp.shape[0], y2 + 70) #bottom
        roi=sharp[crop_y1:crop_y2, crop_x1:crop_x2] #roi=region of interest, img to resize
        if roi.size==0: #no pixel in cropped region
            continue
        roi=cv2.resize(roi, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)

        plt.figure(figsize=(6, 3))
        plt.imshow(roi, cmap="gray") #display grayscale image
        plt.title(f"Cropped region: {item['text']}")
        plt.axis("off")
        plt.show()

        cropped_results=reader.readtext(
            roi,
            allowlist="RMrm0123456789,." #allow torecognise these char
        )
        print("\nOCR results from cropped region:")
        fragments=[]
        for bbox, text, conf in cropped_results:
            print(f"Detected: {text!r} | "f"Confidence: {conf:.2f}")
            xs=[point[0] for point in bbox] #get fragments coordinates
            ys=[point[1] for point in bbox]
            fragments.append({
                "text": text,
                "x": min(xs),
                "y": (min(ys) + max(ys)) / 2,
                "confidence": conf
            })

        fragments.sort(key=lambda item: item["x"]) #sort left to right
        combined_text="".join(item["text"].replace(" ", "") for item in fragments)

        print("\nCombined OCR text:", combined_text)
        clean_amount=remove_prefix(combined_text)
        print("After removing prefix:", clean_amount)

        if amount_pattern.fullmatch(clean_amount):
            if clean_amount.count(".")>1:
                clean_amount = clean_amount.replace(".", "", clean_amount.count(".")-1)
            numeric_amount = float(clean_amount.replace(",", ""))

            if fragments:
                avg_conf=sum(f["confidence"] for f in fragments) / len(fragments)
            else:
                avg_conf=0

            candidates.append({
                "amount": clean_amount,
                "value": numeric_amount,
                "confidence": avg_conf,
                "keyword": item["text"]
            })
        else:
            print("Could not recognise a valid amount:", combined_text)

    print("\nFINAL RESULT")
    if not candidates: #if list not empty
        print("No valid monetary amount detected.")
        print("Please check the receipt manually.")
        return None
    #loop all in list
    for candidate in candidates:
        print(
            f"Possible amount: RM{candidate['amount']} "
            f"| Confidence: {candidate['confidence']:.2f}"
        )

    best=max( #largest value
        candidates,
        key=lambda candidate: candidate["confidence"]
    )

    if best["value"]<=0:
        print("Invalid amount. Please check manually.")
        return None

    print("\nSelected amount: RM", best["amount"])

    if best["confidence"]<0.50:
        print("WARNING: Low OCR confidence. Manual verification required.")
    else:
        print("OCR confidence is higher, but verify the amount.")

    return best["value"]

for path in ("ocr1.jpg", "ocr2.jpg"):
    extract_amount(path)
