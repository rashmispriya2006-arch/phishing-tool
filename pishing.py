
# Phishing Email Awareness Simulation
# Educational Use Only

import random
import datetime

phishing_emails = [
    {
        "subject": "Urgent: Your Bank Account Will Be Suspended",
        "content": """
Dear Customer,

We detected unusual activity in your account.
Please verify your account immediately by clicking the link below.

http://secure-bank-login-update.com

Failure to verify within 24 hours will result in account suspension.

Bank Security Team
""",
        "type": "Phishing"
    },
    {
        "subject": "Congratulations! You Won a Free Smartphone",
        "content": """
Congratulations!

You have been selected to receive a free smartphone.
Click the link below and provide your details.

http://free-smartphone-reward.com

Claim your reward now!

Promotions Team
""",
        "type": "Phishing"
    },
    {
        "subject": "Company Monthly Meeting Schedule",
        "content": """
Hello Team,

The monthly meeting is scheduled for Friday at 3 PM.
Please join using the official company meeting portal.

Thank you.
""",
        "type": "Legitimate"
    },
    {
        "subject": "Library Book Return Reminder",
        "content": """
Dear Student,

This is a reminder that your borrowed library book
is due next week.

Please return it before the deadline.

Regards,
Library Department
""",
        "type": "Legitimate"
    }
]

score = 0
total = len(phishing_emails)

print("=" * 60)
print(" PHISHING EMAIL AWARENESS SIMULATOR ")
print("=" * 60)

random.shuffle(phishing_emails)

for i, email in enumerate(phishing_emails, start=1):

    print(f"\nEmail {i}")
    print("-" * 50)
    print("Subject:", email["subject"])
    print(email["content"])

    answer = input(
        "\nIs this email Phishing or Legitimate? "
        "(P/L): "
    ).upper()

    if (answer == "P" and email["type"] == "Phishing") or \
       (answer == "L" and email["type"] == "Legitimate"):

        print("Correct!")
        score += 1

    else:
        print("Incorrect!")
        print("Actual Type:", email["type"])

print("\n" + "=" * 60)
print("AWARENESS REPORT")
print("=" * 60)

percentage = (score / total) * 100

print(f"Correct Answers : {score}")
print(f"Total Emails    : {total}")
print(f"Score Percentage: {percentage:.2f}%")

if percentage >= 80:
    level = "Excellent Awareness"
elif percentage >= 60:
    level = "Good Awareness"
elif percentage >= 40:
    level = "Average Awareness"
else:
    level = "Needs Training"

print("Awareness Level :", level)

report_file = "phishing_report.txt"

with open(report_file, "w") as file:
    file.write("PHISHING AWARENESS REPORT\n")
    file.write("========================\n")
    file.write(f"Date: {datetime.datetime.now()}\n")
    file.write(f"Score: {score}/{total}\n")
    file.write(f"Percentage: {percentage:.2f}%\n")
    file.write(f"Level: {level}\n")

print("\nReport saved as phishing_report.txt")

print("\nCommon Signs of Phishing:")
print("1. Suspicious links")
print("2. Urgent requests")
print("3. Spelling mistakes")
print("4. Requests for passwords")
print("5. Unknown senders")

print("\nSimulation Completed Successfully.")