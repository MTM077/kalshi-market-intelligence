import unittest
from src.monitor import KalshiMonitor

class TestKalshiMonitor(unittest.TestCase):
    def setUp(self):
        self.monitor = KalshiMonitor()
    
    def test_init(self):
        self.assertEqual(self.monitor.update_interval, 60)
        self.assertEqual(self.monitor.price_spike_threshold, 0.05)

if __name__ == '__main__':
    unittest.main()
