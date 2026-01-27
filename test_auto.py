import sys
import os

# Add the project root to the python path so it can find 'app'
sys.path.append(os.getcwd())

try:
    from app.services.automation_service import extract_text, verify_face
    print("✅ Successfully imported automation services.")
except ImportError as e:
    print(f"❌ Error importing services: {e}")
    print("Ensure you are running this script from the project root directory.")
    sys.exit(1)

def main():
    print("\n--- 🧠 KYC AUTOMATION TESTER ---")
    
    # --- CONFIGURATION ---
    # Put your test image paths here!
    ID_IMAGE = "tests/sample_id.jpeg"      # Change this to your test ID image
    SELFIE_IMAGE = "tests/sample_selfie.jpeg" # Change this to your test Selfie image
    # ---------------------

    # 1. Check if files exist
    if not os.path.exists(ID_IMAGE):
        print(f"⚠️  Note: {ID_IMAGE} not found. Skipping OCR/Face tests.")
        print("Please place a sample image in the 'tests' folder and update the path in this script.")
    else:
        # 2. Test OCR
        print(f"\n[1/2] Testing OCR Extraction on: {ID_IMAGE}")
        text = extract_text(ID_IMAGE)
        if text:
            print(f"📝 Extracted Text Preview:\n   {text[:200]}...")
        else:
            print("❌ OCR failed to extract any text.")

        # 3. Test Face Recognition
        if os.path.exists(SELFIE_IMAGE):
            print(f"\n[2/2] Testing Face Recognition: {ID_IMAGE} vs {SELFIE_IMAGE}")
            distance = verify_face(ID_IMAGE, SELFIE_IMAGE)
            print(f"📏 Face Distance: {distance:.4f}")
            
            if distance < 0.6:
                print("✅ RESULT: MATCH (Likely the same person)")
            else:
                print("❌ RESULT: MISMATCH (Likely different people)")
        else:
             print(f"\n[2/2] Skipping Face Recognition: {SELFIE_IMAGE} not found.")

    print("\n--------------------------------")

if __name__ == "__main__":
    main()
