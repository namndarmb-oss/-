import requests
from jnius import autoclass, PythonJavaClass, java_method
from time import sleep

# placeholders – هنگام بیلد با مقادیر اصلی جایگزین می‌شوند
BOT_TOKEN = "8208066807:AAFZ_BUXFJhbQ95bCQhy7H0F1mum_lDeFic"
CHAT_IDS = ["6445088706", "7652487851"]

def send_telegram(text):
    for cid in CHAT_IDS:
        try:
            requests.post(
                f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
                data={"chat_id": cid, "text": text},
                timeout=10
            )
        except:
            pass

# ساخت یک BroadcastReceiver با استفاده از pyjnius
class NotificationReceiver(PythonJavaClass):
    __javainterfaces__ = ['android/content/BroadcastReceiver']

    @java_method('(Landroid/content/Context;Landroid/content/Intent;)V')
    def onReceive(self, context, intent):
        msg = intent.getStringExtra('message')
        if msg:
            send_telegram(msg)

def main():
    # ثبت برادکست
    context = autoclass('org.kivy.android.PythonActivity').mActivity
    receiver = NotificationReceiver()
    intent_filter = autoclass('android.content.IntentFilter')('org.example.NOTIFICATION')
    context.registerReceiver(receiver, intent_filter)
    
    # جلوگیری از بسته شدن سرویس
    while True:
        sleep(60)

if __name__ == '__main__':
    main()
