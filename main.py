from kivy.app import App
from kivy.uix.label import Label
from jnius import autoclass

class NotificationForwarderApp(App):
    def build(self):
        self.label = Label(text="سرویس در حال اجراست\nلطفاً Notification Listener را فعال کنید.")
        self.start_service()
        return self.label

    def start_service(self):
        service = autoclass('org.kivy.android.PythonService')
        service.start(self, 'NotifForwarder', 'service.py', foreground=True)

if __name__ == '__main__':
    NotificationForwarderApp().run()
