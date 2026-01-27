import sys
import os

print(f"PID: {os.getpid()}")
print("Step 1: Importing app.config")
try:
    import app.config
    print("Success: app.config")
    print(f"DATABASE_URL: {app.config.DATABASE_URL}")
except Exception as e:
    print(f"Failed app.config: {e}")

print("Step 2: Importing app.database")
try:
    import app.database
    print("Success: app.database")
except Exception as e:
    print(f"Failed app.database: {e}")

print("Step 3: Importing app.models")
try:
    import app.models
    print("Success: app.models")
except Exception as e:
    print(f"Failed app.models: {e}")

print("Step 4: Importing app.schemas.verificationReview")
try:
    import app.schemas.verificationReview
    print("Success: app.schemas.verificationReview")
except Exception as e:
    print(f"Failed app.schemas: {e}")

print("Step 5: Importing app.routes modules...")
try:
    from app.routes import kyc_document_routes
    print("Success: kyc_document_routes")
    from app.routes import verification_review_routes
    print("Success: verification_review_routes")
except Exception as e:
    print(f"Failed routes: {e}")

print("Step 6: Importing app.main")
try:
    import app.main
    print("Success: app.main")
except Exception as e:
    print(f"Failed app.main: {e}")

print("Debug sequence complete.")
