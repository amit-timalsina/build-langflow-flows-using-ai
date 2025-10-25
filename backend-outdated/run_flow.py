#!/usr/bin/env python3
"""
Run a Langflow flow via API and see the results.

Usage:
    python run_flow.py <flow_id> "Your message here"
    python run_flow.py c43960ed-20e0-4154-96f6-98681e591027 "Hello, how are you?"

Environment Variables:
    LANGFLOW_BASE_URL: Langflow instance URL (default: http://127.0.0.1:7860)
    LANGFLOW_API_KEY: Langflow API key (optional for local dev)
"""

import argparse
import asyncio
import json
import os
import sys

import httpx
from dotenv import load_dotenv

load_dotenv()


class LangflowRunner:
    """Client for running Langflow flows via API."""

    def __init__(self, base_url: str | None = None, api_key: str | None = None):
        self.base_url = base_url or os.getenv("LANGFLOW_BASE_URL", "http://127.0.0.1:7860")
        self.api_key = api_key or os.getenv("LANGFLOW_API_KEY", "")

    def _get_headers(self) -> dict[str, str]:
        """Get request headers with API key if available."""
        headers = {
            "Content-Type": "application/json",
        }
        if self.api_key:
            headers["x-api-key"] = self.api_key
        return headers

    async def run_flow(
        self,
        flow_id: str,
        message: str,
        tweaks: dict | None = None,
        stream: bool = False,
    ) -> dict:
        """
        Run a Langflow flow with the given message.

        Args:
            flow_id: ID of the flow to run
            message: User message to send to the flow
            tweaks: Optional tweaks to modify component parameters
            stream: Whether to stream the response

        Returns:
            Response from the flow execution
        """
        url = f"{self.base_url}/api/v1/run/{flow_id}"

        # Build the request payload
        payload = {
            "input_value": message,
            "output_type": "chat",
            "input_type": "chat",
        }

        if tweaks:
            payload["tweaks"] = tweaks

        if stream:
            payload["stream"] = True

        print(f"🚀 Running flow: {flow_id}")
        print(f"📝 Message: {message}")
        print(f"🔗 URL: {url}\n")

        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(
                url,
                json=payload,
                headers=self._get_headers(),
            )

            if response.status_code != 200:
                print(f"❌ Error: HTTP {response.status_code}")
                print(f"Response: {response.text}")
                return {"error": response.text, "status_code": response.status_code}

            return response.json()

    def format_response(self, response: dict) -> None:
        """Pretty print the flow response."""
        print("=" * 80)
        print("📊 FLOW EXECUTION RESULT")
        print("=" * 80)

        if "error" in response:
            print(f"❌ Error: {response['error']}")
            return

        # Extract the main output
        outputs = response.get("outputs", [])

        if not outputs:
            print("⚠️  No outputs received")
            print(f"Raw response: {json.dumps(response, indent=2)}")
            return

        for idx, output in enumerate(outputs):
            if idx > 0:
                print("\n" + "-" * 80)

            # Get the results
            results = output.get("results", {})

            # Try to find the message in various places
            message_found = False

            # Check for message in results
            if "message" in results:
                msg = results["message"]
                if isinstance(msg, dict):
                    text = msg.get("text", "") or msg.get("content", "")
                    sender = msg.get("sender_name", "AI")
                else:
                    text = str(msg)
                    sender = "AI"

                if text:
                    print(f"💬 {sender}: {text}")
                    message_found = True

            # Check outputs array
            if "outputs" in results:
                for out in results["outputs"]:
                    if isinstance(out, dict):
                        if "results" in out and "message" in out["results"]:
                            msg_data = out["results"]["message"]
                            if isinstance(msg_data, dict):
                                text = msg_data.get("text", msg_data.get("content", ""))
                                if text:
                                    print(f"💬 AI: {text}")
                                    message_found = True

            # If still not found, dump the whole response
            if not message_found:
                print("📦 Raw Output:")
                print(json.dumps(output, indent=2))

        # Show session info if available
        session_id = response.get("session_id")
        if session_id:
            print(f"\n🔑 Session ID: {session_id}")

    async def get_flow_info(self, flow_id: str) -> dict:
        """Get information about a flow."""
        url = f"{self.base_url}/api/v1/flows/{flow_id}"

        async with httpx.AsyncClient() as client:
            response = await client.get(url, headers=self._get_headers())
            if response.status_code == 200:
                return response.json()
            return {"error": f"HTTP {response.status_code}: {response.text}"}


async def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Run a Langflow flow via API",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Run a flow with a message
  python run_flow.py c43960ed-20e0-4154-96f6-98681e591027 "Hello!"
  
  # Get flow info
  python run_flow.py c43960ed-20e0-4154-96f6-98681e591027 --info
  
  # Run with custom tweaks
  python run_flow.py <flow_id> "Hello" --tweaks '{"temperature": 0.9}'
        """,
    )

    parser.add_argument("flow_id", help="ID of the flow to run")
    parser.add_argument(
        "message",
        nargs="?",
        default="Hello! How can you help me?",
        help="Message to send to the flow (default: 'Hello! How can you help me?')",
    )
    parser.add_argument(
        "--info", action="store_true", help="Get flow information instead of running it"
    )
    parser.add_argument("--tweaks", type=str, help="JSON string of tweaks to apply")
    parser.add_argument("--stream", action="store_true", help="Stream the response")
    parser.add_argument(
        "--url", type=str, help="Langflow base URL (default: http://127.0.0.1:7860)"
    )

    args = parser.parse_args()

    # Parse tweaks if provided
    tweaks = None
    if args.tweaks:
        try:
            tweaks = json.loads(args.tweaks)
        except json.JSONDecodeError as e:
            print(f"❌ Error: Invalid JSON in --tweaks: {e}")
            sys.exit(1)

    # Create runner
    runner = LangflowRunner(base_url=args.url)

    # Get info or run flow
    if args.info:
        print("=" * 80)
        print("📋 FLOW INFORMATION")
        print("=" * 80)
        info = await runner.get_flow_info(args.flow_id)
        print(json.dumps(info, indent=2))
    else:
        # Run the flow
        response = await runner.run_flow(
            flow_id=args.flow_id,
            message=args.message,
            tweaks=tweaks,
            stream=args.stream,
        )

        # Format and display response
        runner.format_response(response)


if __name__ == "__main__":
    asyncio.run(main())
