"""CPU-only PyTorch runtime primitives shared by production factories."""

from __future__ import annotations

from contextlib import nullcontext
from dataclasses import asdict, dataclass
from typing import Any, ContextManager

import torch


@dataclass(frozen=True)
class RuntimeConfig:
    """Resource-bounded CPU execution settings."""

    intraop_threads: int = 2
    interop_threads: int = 1
    device: str = "cpu"

    def __post_init__(self) -> None:
        if self.device != "cpu":
            raise ValueError("The shared production baseline supports CPU only.")
        if self.intraop_threads < 1 or self.interop_threads < 1:
            raise ValueError("Thread counts must be positive integers.")


@dataclass(frozen=True)
class RuntimeMetadata:
    """Runtime facts to attach to every persisted model result."""

    framework: str
    framework_version: str
    device: str
    intraop_threads: int
    interop_threads: int

    def as_dict(self) -> dict[str, Any]:
        return asdict(self)


def configure_runtime(config: RuntimeConfig | None = None) -> RuntimeMetadata:
    """Configure bounded CPU execution and return reproducibility metadata."""
    selected = config or RuntimeConfig()
    if selected.device != "cpu":
        raise ValueError("GPU execution is not part of the supported baseline.")

    torch.set_num_threads(selected.intraop_threads)
    try:
        torch.set_num_interop_threads(selected.interop_threads)
    except RuntimeError:
        # PyTorch permits this setting only before inter-op work begins.
        # The effective value is still reported so callers can audit it.
        pass

    return RuntimeMetadata(
        framework="pytorch",
        framework_version=torch.__version__,
        device="cpu",
        intraop_threads=torch.get_num_threads(),
        interop_threads=torch.get_num_interop_threads(),
    )


def inference_context() -> ContextManager[Any]:
    """Return PyTorch's low-overhead inference context."""
    if hasattr(torch, "inference_mode"):
        return torch.inference_mode()
    return torch.no_grad()


def run_inference(model: Any, *args: Any, **kwargs: Any) -> Any:
    """Run a model on CPU without retaining autograd state."""
    model.to("cpu")
    model.eval()
    with inference_context():
        return model(*args, **kwargs)
