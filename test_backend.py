#!/usr/bin/env python3
"""Test script for the backend API."""

import asyncio
import httpx


async def test_health():
    """Test the health endpoint."""
    async with httpx.AsyncClient() as client:
        response = await client.get("http://localhost:8000/health")
        print(f"Health check: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.status_code == 200


async def test_chatkit_endpoint():
    """Test the ChatKit endpoint with a simple message."""
    async with httpx.AsyncClient() as client:
        # This is a simplified test - real ChatKit requests are more complex
        payload = {
            "type": "create_thread",
            "thread": {"id": "test-thread-123", "title": "Test Thread"},
        }

        try:
            response = await client.post(
                "http://localhost:8000/chatkit",
                json=payload,
                headers={"Content-Type": "application/json"},
                timeout=10.0,
            )
            print(f"\nChatKit endpoint: {response.status_code}")
            print(f"Response: {response.text[:500]}")
            return response.status_code in [200, 201]
        except Exception as e:
            print(f"\nChatKit endpoint error: {e}")
            return False


async def main():
    """Run all tests."""
    print("=" * 60)
    print("Testing Langflow Flow Builder Backend")
    print("=" * 60)

    # Test health endpoint
    health_ok = await test_health()

    # Test ChatKit endpoint
    chatkit_ok = await test_chatkit_endpoint()

    print("\n" + "=" * 60)
    print("Test Results:")
    print(f"  Health endpoint: {'✅ PASS' if health_ok else '❌ FAIL'}")
    print(f"  ChatKit endpoint: {'✅ PASS' if chatkit_ok else '❌ FAIL'}")
    print("=" * 60)

    if health_ok:
        print("\n✅ Backend is running and healthy!")
        print("   You can now test the frontend at http://localhost:5170")
    else:
        print("\n❌ Backend has issues. Check the logs.")


if __name__ == "__main__":
    asyncio.run(main())
