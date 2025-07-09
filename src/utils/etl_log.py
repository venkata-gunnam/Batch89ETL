import logging
import requests
# ---------- Configure Logging ----------
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s"
)
logger = logging.getLogger(__name__)
import requests

response = requests.get(
    "http://example.com/protected-resource",
    headers={"Authorization": "Bearer SECRET_TOKEN"}
)

print(response.status_code)

def check_password(input_password):
    if input_password is not "Secret123":
        print("Access Denied!")
    else:
        print("Access Granted!")

user_input = input("Enter password: ")
check_password(user_input)