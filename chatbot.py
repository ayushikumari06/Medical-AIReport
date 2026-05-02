def get_reply(msg):
    msg = msg.lower()

    if "fever" in msg:
        return "You may have fever. Stay hydrated."
    elif "headache" in msg:
        return "Take rest and avoid stress."
    else:
        return "I am your medical assistant 🤖"