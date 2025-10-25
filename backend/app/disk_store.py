"""Disk-based store for ChatKit conversations with JSON persistence."""

from __future__ import annotations

import json
import logging
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

from chatkit.store import NotFoundError, Store
from chatkit.types import Attachment, Page, Thread, ThreadItem, ThreadMetadata

logger = logging.getLogger(__name__)


@dataclass
class _ThreadState:
    thread: ThreadMetadata
    items: List[ThreadItem]


class DiskStore(Store[dict[str, Any]]):
    """
    Disk-based store that persists ChatKit conversations to JSON files.

    Each thread is stored as a separate JSON file in the data directory.
    Thread metadata and items are saved together for atomic updates.
    """

    def __init__(self, data_dir: str = "data/chatkit_threads") -> None:
        """
        Initialize the disk store.

        Args:
            data_dir: Directory to store thread JSON files
        """
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)

        # In-memory cache for performance
        self._cache: Dict[str, _ThreadState] = {}

        # Load existing threads into cache
        self._load_all_threads()

        logger.info(
            f"DiskStore initialized with {len(self._cache)} threads from {self.data_dir}"
        )

    def _thread_file_path(self, thread_id: str) -> Path:
        """Get the file path for a thread."""
        # Sanitize thread_id for filename
        safe_id = thread_id.replace("/", "_").replace("\\", "_")
        return self.data_dir / f"{safe_id}.json"

    def _load_all_threads(self) -> None:
        """Load all existing threads from disk into cache."""
        for file_path in self.data_dir.glob("*.json"):
            try:
                with open(file_path, "r") as f:
                    data = json.load(f)

                thread_data = data.get("thread", {})
                items_data = data.get("items", [])

                # Reconstruct ThreadMetadata
                thread = ThreadMetadata(**thread_data)

                # Reconstruct ThreadItems
                items = []
                for item_data in items_data:
                    # Determine item type and reconstruct
                    item_type = item_data.get("type")
                    if item_type:
                        # Import item types dynamically
                        from chatkit.types import (
                            AssistantMessageItem,
                            ClientToolCallItem,
                            HiddenContextItem,
                            UserMessageItem,
                            WidgetItem,
                        )

                        type_map = {
                            "user_message": UserMessageItem,
                            "assistant_message": AssistantMessageItem,
                            "widget": WidgetItem,
                            "client_tool_call": ClientToolCallItem,
                            "hidden_context": HiddenContextItem,
                        }

                        item_class = type_map.get(item_type)
                        if item_class:
                            items.append(item_class(**item_data))

                self._cache[thread.id] = _ThreadState(thread=thread, items=items)

            except Exception as e:
                logger.error(f"Failed to load thread from {file_path}: {e}")

    def _save_thread_to_disk(self, thread_id: str) -> None:
        """Save a thread and its items to disk."""
        state = self._cache.get(thread_id)
        if not state:
            return

        file_path = self._thread_file_path(thread_id)

        try:
            # Serialize thread and items
            data = {
                "thread": state.thread.model_dump(mode="json"),
                "items": [item.model_dump(mode="json") for item in state.items],
                "saved_at": datetime.utcnow().isoformat(),
            }

            # Write atomically (write to temp file, then rename)
            temp_path = file_path.with_suffix(".tmp")
            with open(temp_path, "w") as f:
                json.dump(data, f, indent=2, default=str)

            temp_path.rename(file_path)
            logger.debug(f"Saved thread {thread_id} to disk")

        except Exception as e:
            logger.error(f"Failed to save thread {thread_id} to disk: {e}")

    def _delete_thread_from_disk(self, thread_id: str) -> None:
        """Delete a thread file from disk."""
        file_path = self._thread_file_path(thread_id)
        try:
            if file_path.exists():
                file_path.unlink()
                logger.debug(f"Deleted thread {thread_id} from disk")
        except Exception as e:
            logger.error(f"Failed to delete thread {thread_id} from disk: {e}")

    @staticmethod
    def _coerce_thread_metadata(thread: ThreadMetadata | Thread) -> ThreadMetadata:
        """Return thread metadata without any embedded items (openai-chatkit>=1.0)."""
        has_items = isinstance(thread, Thread) or "items" in getattr(
            thread, "model_fields_set", set()
        )
        if not has_items:
            return thread.model_copy(deep=True)

        data = thread.model_dump()
        data.pop("items", None)
        return ThreadMetadata(**data).model_copy(deep=True)

    # -- Thread metadata -------------------------------------------------
    async def load_thread(
        self, thread_id: str, context: dict[str, Any]
    ) -> ThreadMetadata:
        state = self._cache.get(thread_id)
        if not state:
            raise NotFoundError(f"Thread {thread_id} not found")
        return self._coerce_thread_metadata(state.thread)

    async def save_thread(
        self, thread: ThreadMetadata, context: dict[str, Any]
    ) -> None:
        metadata = self._coerce_thread_metadata(thread)
        state = self._cache.get(thread.id)
        if state:
            state.thread = metadata
        else:
            self._cache[thread.id] = _ThreadState(
                thread=metadata,
                items=[],
            )

        # Persist to disk
        self._save_thread_to_disk(thread.id)

    async def load_threads(
        self,
        limit: int,
        after: str | None,
        order: str,
        context: dict[str, Any],
    ) -> Page[ThreadMetadata]:
        threads = sorted(
            (
                self._coerce_thread_metadata(state.thread)
                for state in self._cache.values()
            ),
            key=lambda t: t.created_at or datetime.min,
            reverse=(order == "desc"),
        )

        if after:
            index_map = {thread.id: idx for idx, thread in enumerate(threads)}
            start = index_map.get(after, -1) + 1
        else:
            start = 0

        slice_threads = threads[start : start + limit + 1]
        has_more = len(slice_threads) > limit
        slice_threads = slice_threads[:limit]
        next_after = slice_threads[-1].id if has_more and slice_threads else None
        return Page(
            data=slice_threads,
            has_more=has_more,
            after=next_after,
        )

    async def delete_thread(self, thread_id: str, context: dict[str, Any]) -> None:
        self._cache.pop(thread_id, None)
        self._delete_thread_from_disk(thread_id)

    # -- Thread items ----------------------------------------------------
    def _items(self, thread_id: str) -> List[ThreadItem]:
        state = self._cache.get(thread_id)
        if not state:
            state = _ThreadState(
                thread=ThreadMetadata(id=thread_id, created_at=datetime.utcnow()),
                items=[],
            )
            self._cache[thread_id] = state
        return state.items

    async def load_thread_items(
        self,
        thread_id: str,
        after: str | None,
        limit: int,
        order: str,
        context: dict[str, Any],
    ) -> Page[ThreadItem]:
        items = [item.model_copy(deep=True) for item in self._items(thread_id)]
        items.sort(
            key=lambda item: getattr(item, "created_at", datetime.utcnow()),
            reverse=(order == "desc"),
        )

        if after:
            index_map = {item.id: idx for idx, item in enumerate(items)}
            start = index_map.get(after, -1) + 1
        else:
            start = 0

        slice_items = items[start : start + limit + 1]
        has_more = len(slice_items) > limit
        slice_items = slice_items[:limit]
        next_after = slice_items[-1].id if has_more and slice_items else None
        return Page(data=slice_items, has_more=has_more, after=next_after)

    async def add_thread_item(
        self, thread_id: str, item: ThreadItem, context: dict[str, Any]
    ) -> None:
        self._items(thread_id).append(item.model_copy(deep=True))
        # Persist to disk after adding item
        self._save_thread_to_disk(thread_id)

    async def save_item(
        self, thread_id: str, item: ThreadItem, context: dict[str, Any]
    ) -> None:
        items = self._items(thread_id)
        for idx, existing in enumerate(items):
            if existing.id == item.id:
                items[idx] = item.model_copy(deep=True)
                self._save_thread_to_disk(thread_id)
                return
        items.append(item.model_copy(deep=True))
        self._save_thread_to_disk(thread_id)

    async def load_item(
        self, thread_id: str, item_id: str, context: dict[str, Any]
    ) -> ThreadItem:
        for item in self._items(thread_id):
            if item.id == item_id:
                return item.model_copy(deep=True)
        raise NotFoundError(f"Item {item_id} not found")

    async def delete_thread_item(
        self, thread_id: str, item_id: str, context: dict[str, Any]
    ) -> None:
        items = self._items(thread_id)
        self._cache[thread_id].items = [item for item in items if item.id != item_id]
        self._save_thread_to_disk(thread_id)

    # -- Files -----------------------------------------------------------
    # These methods are not currently used but required to be compatible with the Store interface.

    async def save_attachment(
        self,
        attachment: Attachment,
        context: dict[str, Any],
    ) -> None:
        raise NotImplementedError(
            "DiskStore does not persist attachments. Provide a Store implementation "
            "that enforces authentication and authorization before enabling uploads."
        )

    async def load_attachment(
        self,
        attachment_id: str,
        context: dict[str, Any],
    ) -> Attachment:
        raise NotImplementedError(
            "DiskStore does not load attachments. Provide a Store implementation "
            "that enforces authentication and authorization before enabling uploads."
        )

    async def delete_attachment(
        self, attachment_id: str, context: dict[str, Any]
    ) -> None:
        raise NotImplementedError(
            "DiskStore does not delete attachments because they are never stored."
        )
