LANG_DICT = {
    "मराठी": {
        "choose_lang": "🌐 तुमची भाषा निवडा", "continue": "पुढे जा ➡️",
        "login_title": "🔐 मोबाईल नंबरने प्रवेश करा", "mobile": "मोबाईल नंबर (+91)",
        "send_otp": "OTP पाठवा", "enter_otp": "OTP टाका (डेमो: 1234)",
        "terms_chk": "मी Terms & Conditions आणि Privacy Policy स्वीकारतो/स्वीकारते",
        "verify_btn": "स्वीकारा आणि पुढे जा ➡️", "setup_title": "🏢 Transport Agency सेटअप",
        "net_profit": "खरा निव्वळ नफा", "freight": "एकूण भाडे", "udhaar": "येणे बाकी (उधारी)",
        "expense": "डिझेल + इतर खर्च", "salary": "पगार खर्च", "save": "✅ सेव्ह करा"
    },
    "हिंदी": {
        "choose_lang": "🌐 अपनी भाषा चुनें", "continue": "आगे बढ़ें ➡️",
        "login_title": "🔐 मोबाइल नंबर से लॉगिन करें", "mobile": "मोबाइल नंबर (+91)",
        "send_otp": "OTP भेजें", "enter_otp": "OTP दर्ज करें (डेमो: 1234)",
        "terms_chk": "मैं Terms & Conditions और Privacy Policy स्वीकार करता हूँ",
        "verify_btn": "स्वीकार करें और आगे बढ़ें ➡️", "setup_title": "🏢 Transport Agency सेटअप",
        "net_profit": "शुद्ध लाभ", "freight": "कुल भाड़ा", "udhaar": "बकाया (उधारी)",
        "expense": "डीजल + अन्य खर्च", "salary": "वेतन खर्च", "save": "✅ सेव करें"
    },
    "English": {
        "choose_lang": "🌐 Select Your Language", "continue": "Continue ➡️",
        "login_title": "🔐 Login with Mobile Number", "mobile": "Mobile Number (+91)",
        "send_otp": "Send OTP", "enter_otp": "Enter OTP (Demo: 1234)",
        "terms_chk": "I agree to Terms & Conditions and Privacy Policy",
        "verify_btn": "Accept & Continue ➡️", "setup_title": "🏢 Transport Agency Setup",
        "net_profit": "Actual Net Profit", "freight": "Total Freight", "udhaar": "Due (Udhaar)",
        "expense": "Fuel + Other Exp", "salary": "Salary Paid", "save": "✅ Save"
    }
}

def t(lang, key):
    return LANG_DICT.get(lang, LANG_DICT["मराठी"]).get(key, key)
