import unittest

import torch

from ae_intelligence import RuntimeConfig, configure_runtime, run_inference


class RuntimeTests(unittest.TestCase):
    def test_runtime_is_cpu_only_and_reports_metadata(self):
        metadata = configure_runtime(RuntimeConfig(intraop_threads=1, interop_threads=1))
        self.assertEqual(metadata.device, "cpu")
        self.assertEqual(metadata.framework, "pytorch")
        self.assertEqual(metadata.intraop_threads, 1)

    def test_gpu_device_is_rejected(self):
        with self.assertRaises(ValueError):
            RuntimeConfig(device="cuda")

    def test_inference_runs_on_cpu_without_gradients(self):
        model = torch.nn.Linear(2, 1)
        result = run_inference(model, torch.ones(1, 2))
        self.assertEqual(result.device.type, "cpu")
        self.assertFalse(result.requires_grad)


if __name__ == "__main__":
    unittest.main()
