import unittest
from core.engine import process_data
from core.data_processing import clean_data
from utils.helpers import integrate_with_alarms

class TestCoreLogic(unittest.TestCase):

    def test_process_data(self):
        input_data = {'x': [1, 2, 3], 'y': [4, 5, 6]}
        expected_output = {'x': [0.3333333333333333, 0.6666666666666666, 1.0], 'y': [0.6666666666666666, 1.0, 1.3333333333333333]}
        self.assertEqual(process_data(input_data), expected_output)

    def test_clean_data(self):
        dirty_data = {'x': [None, 2, 3], 'y': [4, None, 6]}
        cleaned_data = {'x': [2, 3], 'y': [4, 6]}
        self.assertEqual(clean_data(dirty_data), cleaned_data)

    def test_integrate_with_alarms(self):
        device_id = "device_123"
        integrate_with_alarms(device_id)
        # Add assertions to verify that alarms are properly integrated with the device

if __name__ == '__main__':
    unittest.main()