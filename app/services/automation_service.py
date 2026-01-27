import easyocr
import face_recognition
from rapidfuzz import fuzz
from sqlalchemy.orm import Session
from app.models.automation import AutomatedVerificationResult
from app.models.kycSubmission import KYCSubmission
import os

# Initialize EasyOCR reader once (global variable) to avoid reloading model on every request
# 'en' for English. Add more languages if needed.
reader = easyocr.Reader(['en'])

def extract_text(image_path: str) -> str:
    """
    Extracts all text from an image and returns it as a single lowercase string.
    """
    try:
        if not os.path.exists(image_path):
            return ""
            
        results = reader.readtext(image_path)
        # results is a list of tuples: (bbox, text, prob)
        # We only care about the text, joined by spaces
        full_text = " ".join([text for _, text, _ in results])
        return full_text.lower()
    except Exception as e:
        print(f"Error extracting text: {e}")
        return ""

def verify_face(id_image_path: str, selfie_image_path: str) -> float:
    """
    Compares the face in the ID card with the selfie.
    Returns the Euclidean distance (lower is better).
    0.6 is the typical threshold for a match.
    Returns 1.0 (no match) if faces are not found or error occurs.
    """
    try:
        if not os.path.exists(id_image_path) or not os.path.exists(selfie_image_path):
            return 1.0

        # Load images
        id_img = face_recognition.load_image_file(id_image_path)
        selfie_img = face_recognition.load_image_file(selfie_image_path)

        # Get encodings (assumes the first face found is the target)
        id_encodings = face_recognition.face_encodings(id_img)
        selfie_encodings = face_recognition.face_encodings(selfie_img)

        # Check if faces were detected
        if not id_encodings or not selfie_encodings:
            return 1.0 # Fail safe: no face found

        # Calculate distance
        # face_distance returns a list of distances, we take the first one
        distance = face_recognition.face_distance([id_encodings[0]], selfie_encodings[0])[0]
        return float(distance)
        
    except Exception as e:
        print(f"Error verification face: {e}")
        return 1.0

def run_automation(submission_id: int, db: Session):
    """
    Main background task function.
    1. Fetches submission with documents and user claims
    2. Runs Face Recognition (Front ID vs Selfie)
    3. Runs OCR (Front ID vs Claims)
    4. Computes Scores & Decision
    5. Saves Result to DB
    """
    from sqlalchemy.orm import joinedload
    
    # 1. Fetch submission with relationships
    submission = db.query(KYCSubmission).options(
        joinedload(KYCSubmission.documents),
        joinedload(KYCSubmission.user_claim)
    ).filter(KYCSubmission.submission_id == submission_id).first()
    
    if not submission:
        return
    
    # Helper to find document path by category
    def find_doc(category):
        for doc in submission.documents:
            if doc.document_category == category:
                return doc.file_path
        return None

    front_id_path = find_doc("front_id_card")
    back_id_path = find_doc("back_id_card")
    selfie_path = find_doc("selfie")
    
    # 2. Face Check (compare front_id with selfie)
    face_distance = 1.0
    face_passed = False
    
    if front_id_path and selfie_path:
        face_distance = verify_face(front_id_path, selfie_path)
        face_passed = face_distance < 0.6
    
    # 3. Text/Data Check
    ocr_text = ""
    name_score = 0
    id_number_score = 0
    
    # Get user claims for comparison
    claim = submission.user_claim
    input_name = claim.full_name.lower() if claim else ""
    input_id_num = claim.id_number.lower() if claim and claim.id_number else ""
    
    if front_id_path:
        ocr_text = extract_text(front_id_path)
        
        if input_name:
            name_score = fuzz.token_sort_ratio(input_name, ocr_text)
        
        if input_id_num:
            id_number_score = int(fuzz.partial_ratio(input_id_num, ocr_text))
    
    # Average text score
    text_score = int((name_score + id_number_score) / 2)
    
    # 4. Logic & Decision
    decision = "MANUAL_REVIEW"
    reasons = []
    
    if not front_id_path:
        reasons.append("Missing Front ID image")
    if not selfie_path:
        reasons.append("Missing Selfie image")
    
    if front_id_path and selfie_path:
        if not face_passed:
            reasons.append(f"Face mismatch (Distance: {face_distance:.2f})")
        
        if name_score < 70:
            reasons.append(f"Low name match ({name_score}%)")
            
        if id_number_score < 70:
             reasons.append(f"Low ID number match ({id_number_score}%)")
             
        # Heuristic for Auto-Approval
        if face_passed and name_score > 85 and id_number_score > 85:
            decision = "APPROVED"
        
        # Heuristic for Auto-Rejection
        if face_distance > 0.8:
            decision = "REJECTED"
            reasons.append("Face verification failed significantly.")

    # 5. Save Results
    result = AutomatedVerificationResult(
        submission_id=submission.submission_id,
        face_match_score=face_distance,
        text_match_score=text_score,
        details={
            "name_score": name_score, 
            "id_number_score": id_number_score,
            "ocr_text_preview": ocr_text[:150]
        },
        decision=decision,
        failure_reason="; ".join(reasons) if reasons else None
    )
    
    db.add(result)
    db.commit()
    db.refresh(result)
