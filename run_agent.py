import asyncio
import argparse
from agents.gmail_agent import GmailAgent
from agents.gmail_api_agent import send_email as send_email_via_api
from automation.browser import Browser

async def main(instruction: str, provider: str, use_api: bool):
    intent = {
        "to": "ireneeiradukunda9@gmail.com",
        "subject": "Meeting Reminder",
        "body": instruction
    }

    if provider == "gmail" and use_api:
        # Use Gmail API directly
        send_email_via_api(intent["to"], intent["subject"], intent["body"])
        return

    browser = Browser()
    await browser.launch()

    if provider == "gmail":
        agent = GmailAgent(browser)
        await agent.send_email(intent["to"], intent["subject"], intent["body"])

    elif provider == "outlook":
        # Similar instantiation for OutlookAgent if you have one
        pass

    else:
        print(f"❌ Unsupported provider: {provider}")

    await browser.close()

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--instruction", required=True)
    parser.add_argument("--provider", required=True)
    parser.add_argument("--use_api", action="store_true", help="Use Gmail API instead of browser automation")
    args = parser.parse_args()

    asyncio.run(main(args.instruction, args.provider, args.use_api))

