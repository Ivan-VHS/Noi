"""Runtime coordination for Noi's single desktop application.

Worker functions must not interact with Tk. They receive a cancellation token
and return data; completions are queued for the UI thread to consume.
"""
from __future__ import annotations

from concurrent.futures import Future, ThreadPoolExecutor
from dataclasses import dataclass
from itertools import count
from queue import Empty, SimpleQueue
from threading import Event, RLock
from typing import Any, Callable


class KernelError(RuntimeError):
    """Base error for application-kernel contracts."""


class KernelClosedError(KernelError):
    """Raised when new work is submitted after shutdown has started."""


class DuplicateServiceError(KernelError):
    """Raised when a service is registered twice without replacement."""


class ServiceNotFoundError(KernelError):
    """Raised when a required service is not registered."""


class TaskCancelled(KernelError):
    """Cooperative cancellation signal for background operations."""


class CancellationToken:
    """Thread-safe cooperative cancellation token passed to worker functions."""

    __slots__ = ("_cancelled",)

    def __init__(self) -> None:
        self._cancelled = Event()

    @property
    def cancelled(self) -> bool:
        return self._cancelled.is_set()

    def cancel(self) -> None:
        self._cancelled.set()

    def raise_if_cancelled(self) -> None:
        if self.cancelled:
            raise TaskCancelled("background task was cancelled")


class ServiceRegistry:
    """Small, thread-safe registry for application-owned services."""

    def __init__(self) -> None:
        self._services: dict[str, Any] = {}
        self._lock = RLock()

    @staticmethod
    def _validate_name(name: str) -> str:
        if not isinstance(name, str) or not name.strip():
            raise ValueError("service name must be a non-empty string")
        return name.strip()

    def register(self, name: str, service: Any, *, replace: bool = False) -> None:
        key = self._validate_name(name)
        if service is None:
            raise ValueError("a registered service cannot be None")
        with self._lock:
            if key in self._services and not replace:
                raise DuplicateServiceError(f"service is already registered: {key}")
            self._services[key] = service

    def resolve(self, name: str, expected_type: type | tuple[type, ...] | None = None) -> Any:
        key = self._validate_name(name)
        with self._lock:
            try:
                service = self._services[key]
            except KeyError as exc:
                raise ServiceNotFoundError(f"service is not registered: {key}") from exc
        if expected_type is not None and not isinstance(service, expected_type):
            raise TypeError(f"service {key!r} does not satisfy {expected_type!r}")
        return service

    def unregister(self, name: str) -> bool:
        key = self._validate_name(name)
        with self._lock:
            return self._services.pop(key, None) is not None

    def names(self) -> tuple[str, ...]:
        with self._lock:
            return tuple(sorted(self._services))


@dataclass(frozen=True, slots=True)
class TaskCompleted:
    """A worker result delivered to the UI thread through the completion queue."""

    task_id: int
    name: str
    key: str | None
    result: Any = None
    error: BaseException | None = None
    cancelled: bool = False

    @property
    def succeeded(self) -> bool:
        return not self.cancelled and self.error is None


class TaskHandle:
    """Public handle for cancellation and inspection of one submitted task."""

    __slots__ = ("task_id", "name", "key", "token", "_future")

    def __init__(
        self,
        task_id: int,
        name: str,
        key: str | None,
        token: CancellationToken,
        future: Future[Any],
    ) -> None:
        self.task_id = task_id
        self.name = name
        self.key = key
        self.token = token
        self._future = future

    @property
    def done(self) -> bool:
        return self._future.done()

    @property
    def cancelled(self) -> bool:
        return self.token.cancelled or self._future.cancelled()

    def cancel(self) -> bool:
        self.token.cancel()
        cancelled_before_start = self._future.cancel()
        return cancelled_before_start or not self._future.done()


class ApplicationKernel:
    """Coordinates services and bounded, cancellable background work.

    The kernel deliberately has no Tk dependency. UI code polls
    drain_completions from its normal event loop and applies results there.
    """

    def __init__(self, *, max_workers: int = 2) -> None:
        if isinstance(max_workers, bool) or not isinstance(max_workers, int) or max_workers < 1:
            raise ValueError("max_workers must be a positive integer")
        self.services = ServiceRegistry()
        self._executor = ThreadPoolExecutor(max_workers=max_workers, thread_name_prefix="Noi-worker")
        self._completions: SimpleQueue[TaskCompleted] = SimpleQueue()
        self._tasks: dict[int, TaskHandle] = {}
        self._tasks_by_key: dict[str, TaskHandle] = {}
        self._ids = count(1)
        self._lock = RLock()
        self._closed = False

    @property
    def closed(self) -> bool:
        with self._lock:
            return self._closed

    def register_service(self, name: str, service: Any, *, replace: bool = False) -> None:
        self.services.register(name, service, replace=replace)

    def resolve_service(self, name: str, expected_type: type | tuple[type, ...] | None = None) -> Any:
        return self.services.resolve(name, expected_type)

    def unregister_service(self, name: str) -> bool:
        return self.services.unregister(name)

    def submit(
        self,
        name: str,
        operation: Callable[[CancellationToken], Any],
        *,
        key: str | None = None,
        replace_key: bool = False,
    ) -> TaskHandle:
        if not isinstance(name, str) or not name.strip():
            raise ValueError("task name must be a non-empty string")
        if not callable(operation):
            raise TypeError("task operation must be callable")
        if key is not None and (not isinstance(key, str) or not key.strip()):
            raise ValueError("task key must be None or a non-empty string")
        task_name = name.strip()
        task_key = key.strip() if key is not None else None

        with self._lock:
            if self._closed:
                raise KernelClosedError("application kernel is closed")
            previous = self._tasks_by_key.get(task_key) if task_key else None
            if previous is not None and not replace_key:
                raise KernelError(f"task key is already active: {task_key}")
            if previous is not None:
                previous.cancel()

            task_id = next(self._ids)
            token = CancellationToken()

            def invoke() -> Any:
                token.raise_if_cancelled()
                result = operation(token)
                token.raise_if_cancelled()
                return result

            future = self._executor.submit(invoke)
            handle = TaskHandle(task_id, task_name, task_key, token, future)
            self._tasks[task_id] = handle
            if task_key:
                self._tasks_by_key[task_key] = handle
            future.add_done_callback(lambda completed, task=handle: self._publish_completion(task, completed))
            return handle

    def _publish_completion(self, handle: TaskHandle, future: Future[Any]) -> None:
        result: Any = None
        error: BaseException | None = None
        cancelled = handle.token.cancelled or future.cancelled()
        if not cancelled:
            try:
                result = future.result()
            except BaseException as exc:
                if isinstance(exc, TaskCancelled) or handle.token.cancelled:
                    cancelled = True
                else:
                    error = exc

        if cancelled:
            result = None
            error = None

        with self._lock:
            self._tasks.pop(handle.task_id, None)
            if handle.key and self._tasks_by_key.get(handle.key) is handle:
                self._tasks_by_key.pop(handle.key, None)

        self._completions.put(
            TaskCompleted(
                task_id=handle.task_id,
                name=handle.name,
                key=handle.key,
                result=result,
                error=error,
                cancelled=cancelled,
            )
        )

    def cancel(self, key: str) -> bool:
        if not isinstance(key, str) or not key.strip():
            raise ValueError("task key must be a non-empty string")
        with self._lock:
            handle = self._tasks_by_key.get(key.strip())
        return handle.cancel() if handle is not None else False

    def cancel_all(self) -> int:
        with self._lock:
            handles = tuple(self._tasks.values())
        return sum(1 for handle in handles if handle.cancel())

    def drain_completions(self, *, limit: int = 64) -> list[TaskCompleted]:
        if isinstance(limit, bool) or not isinstance(limit, int) or limit < 1:
            raise ValueError("limit must be a positive integer")
        completed: list[TaskCompleted] = []
        for _ in range(limit):
            try:
                completed.append(self._completions.get_nowait())
            except Empty:
                break
        return completed

    def close(self, *, wait: bool = False) -> None:
        with self._lock:
            if self._closed:
                return
            self._closed = True
            handles = tuple(self._tasks.values())
        for handle in handles:
            handle.cancel()
        self._executor.shutdown(wait=wait, cancel_futures=True)
