import os

token = os.environ.get("DEPLOY_TOKEN", "")
print("publish step ready, token configured:", bool(token))
