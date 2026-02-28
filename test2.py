# High: possible hardcoded secret
api_key = "sk_live_abc123secretkey"
password = "superSecret123"

# High: possible SQL injection
def get_user(user_id):
    cursor.execute("SELECT * FROM users WHERE id = " + user_id)

# Medium: bare except
try:
    risky_operation()
except:
    pass

# Medium: HTTP request without timeout
import requests
requests.get("https://api.example.com/data")

# Low: open() without "with"
f = open("data.txt")
data = f.read()
f.close()
