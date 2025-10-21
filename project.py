# 引入必要套件
from flask import Flask, request, abort
from linebot import LineBotApi, WebhookHandler
from linebot.models import MessageEvent, TextMessage, TextSendMessage
from linebot.exceptions import InvalidSignatureError

app = Flask(__name__)

# 替換成你自己的 LINE Channel Token 與 Secret
line_bot_api = LineBotApi('YOUR_CHANNEL_ACCESS_TOKEN')
handler = WebhookHandler('YOUR_CHANNEL_SECRET')

@app.route("/callback", methods=['POST'])
def callback():
    signature = request.headers['X-Line-Signature']
    body = request.get_data(as_text=True)
    print("[收到 LINE 請求]：", body)

    try:
        handler.handle(body, signature)
    except InvalidSignatureError:
        abort(400)
    return 'OK'

@handler.add(MessageEvent, message=TextMessage)
def handle_message(event):
    user_text = event.message.text
    print(f"[使用者輸入]：{user_text}")

    reply = classify_text(user_text)  # 呼叫分類邏輯

    line_bot_api.reply_message(
        event.reply_token,
        TextSendMessage(text=reply)
    )

def classify_text(text):
    db = {
        "寶特瓶": "♻️ 資源回收",
        "電池": "⚠️ 有害垃圾",
        "便當盒": "🗑️ 一般垃圾",
        "玻璃瓶": "♻️ 資源回收",
        "口罩": "🗑️ 一般垃圾"
    }
    result = db.get(text, "❓ 尚未收錄此物品")
    return f"「{text}」屬於：{result}"

if __name__ == "__main__":
    app.run(port=5000)
