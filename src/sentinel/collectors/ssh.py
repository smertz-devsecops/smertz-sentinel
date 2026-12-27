#  function that identifies successful and failed SSH auth messages
def classify_ssh_message(ssh_message: str) -> str | None:
    if "Failed password" in ssh_message:
        return "failed"
    elif "Accepted publickey" in ssh_message or "Accepted password" in ssh_message:
        return "success"
    else:
        return None
