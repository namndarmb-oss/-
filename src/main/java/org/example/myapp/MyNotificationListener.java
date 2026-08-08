package org.example.myapp;

import android.service.notification.NotificationListenerService;
import android.service.notification.StatusBarNotification;
import android.content.Intent;
import android.os.Bundle;

public class MyNotificationListener extends NotificationListenerService {
    @Override
    public void onNotificationPosted(StatusBarNotification sbn) {
        String pkg = sbn.getPackageName();
        // فقط نوتیفیکیشن‌های تلگرام و نسخه‌های مختلف
        if (pkg.equals("org.telegram.messenger") ||
            pkg.equals("org.telegram.messenger.web") ||
            pkg.equals("org.telegram.messenger.beta") ||
            pkg.equals("org.telegram.messenger.beta.web")) {
            
            Bundle extras = sbn.getNotification().extras;
            String title = extras.getString("android.title");
            String text = extras.getString("android.text");
            String full = title + " : " + text;

            Intent intent = new Intent("org.example.NOTIFICATION");
            intent.putExtra("message", full);
            sendBroadcast(intent);
        }
    }

    @Override
    public void onNotificationRemoved(StatusBarNotification sbn) {}
}
