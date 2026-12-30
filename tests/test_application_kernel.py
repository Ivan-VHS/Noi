from __future__ import annotations

import threading
import time

import pytest

from noi.application_kernel import (
    ApplicationKernel,
    DuplicateServiceError,
    KernelClosedError,
    KernelError,
    ServiceNotFoundError,
)


def _wait_for_completion(kernel: ApplicationKernel, *, timeout: float = 2.0):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        completed = kernel.drain_completions()
        if completed:
            return completed
        time.sleep(0.005)
    raise AssertionError("worker completion was not delivered")


def test_service_registry_enforces_identity_and_explicit_replacement():
    kernel = ApplicationKernel()
    service = object()
    replacement = object()
    kernel.register_service("settings", service)
    assert kernel.resolve_service("settings") is service
    assert kernel.services.names() == ("settings",)
    with pytest.raises(DuplicateServiceError):
        kernel.register_service("settings", replacement)
    kernel.register_service("settings", replacement, replace=True)
    assert kernel.resolve_service("settings") is replacement
    assert kernel.unregister_service("settings") is True
    with pytest.raises(ServiceNotFoundError):
        kernel.resolve_service("settings")
    kernel.close()


def test_worker_completion_is_returned_as_data_not_ui_callback():
    kernel = ApplicationKernel(max_workers=1)
    kernel.submit("sample", lambda token: {"value": 42}, key="sample")
    results = _wait_for_completion(kernel)
    assert results[0].name == "sample"
    assert results[0].result == {"value": 42}
    assert results[0].succeeded
    kernel.close()


def test_key_replacement_cooperatively_cancels_obsolete_work():
    kernel = ApplicationKernel(max_workers=1)
    started = threading.Event()
    release = threading.Event()

    def slow(token):
        started.set()
        release.wait(timeout=1)
        return "obsolete"

    first = kernel.submit("probe", slow, key="active-probe")
    assert started.wait(timeout=1)
    second = kernel.submit(
        "probe",
        lambda token: "current",
        key="active-probe",
        replace_key=True,
    )
    assert first.token.cancelled
    release.set()
    completions = _wait_for_completion(kernel)
    while len(completions) < 2:
        completions.extend(_wait_for_completion(kernel))
    by_id = {item.task_id: item for item in completions}
    assert by_id[first.task_id].cancelled
    assert by_id[second.task_id].succeeded
    assert by_id[second.task_id].result == "current"
    kernel.close()


def test_worker_exceptions_are_reported_as_failed_completions():
    kernel = ApplicationKernel()

    def fail(token):
        raise RuntimeError("decode failed")

    kernel.submit("decode", fail)
    completion = _wait_for_completion(kernel)[0]
    assert not completion.succeeded
    assert isinstance(completion.error, RuntimeError)
    assert str(completion.error) == "decode failed"
    kernel.close()


def test_cancelled_worker_does_not_publish_a_stale_result():
    kernel = ApplicationKernel(max_workers=1)
    started = threading.Event()
    release = threading.Event()

    def work(token):
        started.set()
        release.wait(timeout=1)
        token.raise_if_cancelled()
        return "must not surface"

    task = kernel.submit("media-probe", work, key="media-probe")
    assert started.wait(timeout=1)
    assert kernel.cancel("media-probe")
    release.set()
    completion = _wait_for_completion(kernel)[0]
    assert completion.task_id == task.task_id
    assert completion.cancelled
    assert completion.result is None
    kernel.close()


def test_shutdown_cancels_tasks_and_rejects_new_work():
    kernel = ApplicationKernel(max_workers=1)
    started = threading.Event()
    release = threading.Event()

    def work(token):
        started.set()
        release.wait(timeout=1)
        token.raise_if_cancelled()

    task = kernel.submit("pending", work)
    assert started.wait(timeout=1)
    kernel.close(wait=False)
    assert kernel.closed
    assert task.token.cancelled
    with pytest.raises(KernelClosedError):
        kernel.submit("late", lambda token: None)
    release.set()


def test_invalid_limits_and_duplicate_active_keys_are_rejected():
    with pytest.raises(ValueError):
        ApplicationKernel(max_workers=0)
    kernel = ApplicationKernel()
    started = threading.Event()
    release = threading.Event()

    def held(token):
        started.set()
        release.wait(timeout=1)
        return 1

    kernel.submit("first", held, key="same")
    assert started.wait(timeout=1)
    with pytest.raises(KernelError):
        kernel.submit("second", lambda token: 2, key="same")
    with pytest.raises(ValueError):
        kernel.drain_completions(limit=0)
    release.set()
    kernel.close(wait=True)


def test_worker_pool_respects_its_concurrency_bound():
    kernel = ApplicationKernel(max_workers=2)
    lock = threading.Lock()
    release = threading.Event()
    started = threading.Event()
    active = 0
    peak = 0

    def work(token):
        nonlocal active, peak
        with lock:
            active += 1
            peak = max(peak, active)
            if active == 2:
                started.set()
        release.wait(timeout=1)
        with lock:
            active -= 1
        return "done"

    for index in range(4):
        kernel.submit(f"job-{index}", work)
    assert started.wait(timeout=1)
    with lock:
        assert peak == 2
    release.set()
    completions = []
    while len(completions) < 4:
        completions.extend(_wait_for_completion(kernel))
    assert len(completions) == 4
    kernel.close(wait=True)
