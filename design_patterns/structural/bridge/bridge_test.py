from bridge import EmailSender, SMSSender
from notification import RegularNotification, UrgentNotification


def test_regular_notifications():
    sender = SMSSender()
    notification = RegularNotification(sender=sender)
    notification.notify("Your order is complete")
    
def test_urgent_notifications():
    sender = EmailSender()
    notification = UrgentNotification(sender=sender)
    notification.notify("Your disk is full")
    
    
if __name__ == "__main__":
    test_regular_notifications()
    test_urgent_notifications()