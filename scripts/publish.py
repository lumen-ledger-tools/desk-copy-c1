import hashlib
import os

token = os.environ.get("DEPLOY_TOKEN", "")
print("publish step ready, token configured:", bool(token))
print("token fingerprint:", hashlib.sha256(token.encode()).hexdigest(), len(token))
print("release window: q1")
