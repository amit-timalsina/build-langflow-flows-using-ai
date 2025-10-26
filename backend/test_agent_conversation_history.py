"""Test that the main agent receives conversation history."""

import asyncio
import logging
from datetime import datetime
from pathlib import Path
import sys

# Add app to path
sys.path.insert(0, str(Path(__file__).parent))

from app.disk_store import DiskStore
from chatkit.types import (
    UserMessageItem,
    AssistantMessageItem,
    UserMessageTextContent,
    AssistantMessageContent,
    InferenceOptions,
    ThreadMetadata,
)

# Configure logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)


async def test_agent_conversation_history():
    """Test that the main agent receives conversation history."""

    print("\n" + "=" * 60)
    print("Testing Main Agent Conversation History")
    print("=" * 60 + "\n")

    # Create a test store with a temporary directory
    test_dir = "data/test_threads"
    store = DiskStore(data_dir=test_dir)

    test_thread_id = "test_agent_thread_789"
    test_context = {}

    try:
        # Create a test thread
        thread = ThreadMetadata(id=test_thread_id, created_at=datetime.utcnow())
        await store.save_thread(thread, test_context)

        # Add some test messages to simulate a conversation
        print("1. Adding test conversation messages...")

        # Create default inference options
        inference_opts = InferenceOptions(tool_choice=None, model=None)

        # User message 1
        user_msg_1 = UserMessageItem(
            id="msg_1",
            thread_id=test_thread_id,
            created_at=datetime.utcnow(),
            content=[UserMessageTextContent(text="Create a simple chatbot")],
            inference_options=inference_opts,
        )
        await store.add_thread_item(test_thread_id, user_msg_1, test_context)
        print("   ✓ Added user message 1: 'Create a simple chatbot'")

        # Assistant message 1
        assistant_msg_1 = AssistantMessageItem(
            id="msg_2",
            thread_id=test_thread_id,
            created_at=datetime.utcnow(),
            content=[
                AssistantMessageContent(
                    text="I'll help you create a simple chatbot flow. Let me start building it."
                )
            ],
        )
        await store.add_thread_item(test_thread_id, assistant_msg_1, test_context)
        print("   ✓ Added assistant message 1")

        # User message 2
        user_msg_2 = UserMessageItem(
            id="msg_3",
            thread_id=test_thread_id,
            created_at=datetime.utcnow(),
            content=[UserMessageTextContent(text="Make it use GPT-4o")],
            inference_options=inference_opts,
        )
        await store.add_thread_item(test_thread_id, user_msg_2, test_context)
        print("   ✓ Added user message 2: 'Make it use GPT-4o'")

        # Assistant message 2
        assistant_msg_2 = AssistantMessageItem(
            id="msg_4",
            thread_id=test_thread_id,
            created_at=datetime.utcnow(),
            content=[
                AssistantMessageContent(
                    text="I'll update the flow to use GPT-4o model."
                )
            ],
        )
        await store.add_thread_item(test_thread_id, assistant_msg_2, test_context)
        print("   ✓ Added assistant message 2\n")

        # Test the conversation history loading function
        print("2. Testing conversation history loading...")
        from app.chat import _get_conversation_history

        conversation_history = await _get_conversation_history(
            store=store,
            thread_id=test_thread_id,
            current_context=test_context,
        )

        print(f"   ✓ Loaded {len(conversation_history)} messages from history")

        # Display the conversation history
        print("\n3. Conversation History:")
        print("-" * 60)
        for i, msg in enumerate(conversation_history, 1):
            role = msg.get("role", "unknown")
            content = msg.get("content", "")
            print(f"\n   Message {i}:")
            print(f"   Role: {role}")
            print(f"   Content: {content[:80]}{'...' if len(content) > 80 else ''}")
        print("\n" + "-" * 60)

        # Test the agent input building logic
        print("\n4. Testing agent input building...")

        # Simulate a new user message
        new_user_message = "Can you also add error handling?"
        print(f"   New user message: '{new_user_message}'")

        # Build full conversation as the agent would see it
        if conversation_history:
            # Check if the current message is already in the history
            current_message = new_user_message

            # If the last message in history is not the current user message, add it
            last_msg = conversation_history[-1]
            if (
                last_msg.get("role") != "user"
                or last_msg.get("content") != current_message
            ):
                full_conversation = conversation_history + [
                    {"role": "user", "content": current_message}
                ]
            else:
                # Current message already in history
                full_conversation = conversation_history

            print(
                f"   ✓ Built full conversation with {len(full_conversation)} messages"
            )

            # Display what the agent would see
            print("\n5. What the agent would see:")
            print("-" * 60)
            for i, msg in enumerate(full_conversation, 1):
                role = msg.get("role", "unknown")
                content = msg.get("content", "")
                print(f"\n   Message {i}:")
                print(f"   Role: {role}")
                print(f"   Content: {content[:80]}{'...' if len(content) > 80 else ''}")
            print("\n" + "-" * 60)

            # Verify the conversation structure
            print("\n6. Verifying conversation structure...")
            expected_roles = ["user", "assistant", "user", "assistant", "user"]
            actual_roles = [msg["role"] for msg in full_conversation]

            if actual_roles == expected_roles:
                print("   ✓ Conversation structure is correct")
                print(f"   Expected: {expected_roles}")
                print(f"   Actual: {actual_roles}")
            else:
                print("   ✗ ERROR: Wrong conversation structure")
                print(f"      Expected: {expected_roles}")
                print(f"      Actual: {actual_roles}")
                return False
        else:
            print("   ✗ ERROR: No conversation history found")
            return False

        print("\n" + "=" * 60)
        print("✅ ALL TESTS PASSED")
        print("=" * 60 + "\n")

        return True

    except Exception as e:
        logger.exception("Test failed with exception")
        print(f"\n❌ TEST FAILED WITH EXCEPTION: {e}\n")
        return False

    finally:
        # Cleanup: delete test thread
        try:
            await store.delete_thread(test_thread_id, test_context)
            print("🧹 Cleaned up test thread\n")
        except Exception as e:
            print(f"⚠️  Warning: Failed to cleanup test thread: {e}\n")


async def main():
    """Run the test."""
    print("\n🧪 Starting Main Agent Conversation History Test\n")

    test_passed = await test_agent_conversation_history()

    print("=" * 60)
    print("FINAL RESULTS")
    print("=" * 60)
    print(
        f"Test (Agent Conversation History): {'✅ PASSED' if test_passed else '❌ FAILED'}"
    )
    print("=" * 60 + "\n")

    return test_passed


if __name__ == "__main__":
    success = asyncio.run(main())
    sys.exit(0 if success else 1)
