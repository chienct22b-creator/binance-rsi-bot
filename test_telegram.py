import requests

TOKEN = "8722185111:AAGigiMJHpkPt2XMk4U-y5BAO_hsmTSWCis"
CHAT_ID = "6472583070"

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

r = requests.post(url, data={
    "chat_id": CHAT_ID,
    "text": "✅ Test thành công!"
})

print(r.status_code)
print(r.text)