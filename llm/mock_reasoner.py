def parse_instruction(instruction: str) -> dict:
    # Very naive mock parser for demo purposes
    if "email" in instruction.lower():
        return {
            "action": "send_email",
            "to": "alice@example.com",
            "subject": "Meeting Reminder",
            "body": "Don’t forget our meeting at 2pm."
        }
    raise ValueError("Unsupported instruction")
