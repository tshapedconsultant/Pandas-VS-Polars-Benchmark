"""Unit tests for the benchmark suite."""
import unittest
from unittest.mock import Mock, patch, MagicMock
import pandas as pd
import polars as pl
from benchmark_config import (
    WARMUP_RUNS,
    PERFORMANCE_RUNS,
    QUALITY_WEIGHTS,
    BUSINESS_RULES
)
from data_quality import (
    validate_cryptographic_hash,
    calculate_weighted_completeness,
    check_data_consistency,
    calculate_timeliness_score,
    business_rule_anomaly_detection
)
from benchmark_runner import SystemInfo, BenchmarkResults


class TestDataQuality(unittest.TestCase):
    """Test data quality functions."""
    
    def test_validate_cryptographic_hash_valid(self):
        """Test valid hash validation."""
        valid_hash = "0x" + "a" * 64
        self.assertTrue(validate_cryptographic_hash(valid_hash))
    
    def test_validate_cryptographic_hash_invalid_format(self):
        """Test invalid hash format."""
        self.assertFalse(validate_cryptographic_hash("invalid"))
        self.assertFalse(validate_cryptographic_hash("0xgg"))
        self.assertFalse(validate_cryptographic_hash(""))
    
    def test_validate_cryptographic_hash_wrong_length(self):
        """Test hash with wrong length."""
        short_hash = "0x" + "a" * 10
        self.assertFalse(validate_cryptographic_hash(short_hash))
    
    def test_calculate_weighted_completeness_pandas(self):
        """Test completeness calculation for Pandas."""
        df = pd.DataFrame({
            'Transaction ID': ['TX1', 'TX2', None],
            'Supplier ID': ['SUP1', 'SUP2', 'SUP3']
        })
        weights = {'Transaction ID': 0.5, 'Supplier ID': 0.5}
        result = calculate_weighted_completeness(df, weights)
        self.assertGreaterEqual(result, 0.0)
        self.assertLessEqual(result, 1.0)
    
    def test_calculate_weighted_completeness_empty_weights(self):
        """Test completeness with empty weights."""
        df = pd.DataFrame({'col': [1, 2, 3]})
        result = calculate_weighted_completeness(df, {})
        self.assertEqual(result, 0.0)
    
    def test_check_data_consistency_pandas(self):
        """Test consistency check for Pandas."""
        df = pd.DataFrame({
            'Transaction ID': ['TX1', 'TX2', 'TX3'],
            'Supplier ID': ['SUP1', 'SUP2', 'SUP3'],
            'Order Amount': [100.0, 200.0, 300.0]
        })
        result = check_data_consistency(df)
        self.assertGreaterEqual(result, 0.0)
        self.assertLessEqual(result, 1.0)
    
    def test_calculate_timeliness_score_no_timestamp(self):
        """Test timeliness with no timestamp column."""
        df = pd.DataFrame({'col': [1, 2, 3]})
        result = calculate_timeliness_score(df)
        self.assertEqual(result, 1.0)
    
    def test_calculate_timeliness_score_polars(self):
        """Test timeliness calculation for Polars with converted datetime column."""
        from datetime import datetime, timedelta
        
        # Create a Polars DataFrame with timestamp strings
        df = pl.DataFrame({
            'Timestamp': [
                (datetime.now() - timedelta(days=1)).isoformat(),
                (datetime.now() - timedelta(hours=12)).isoformat(),
                datetime.now().isoformat()
            ]
        })
        
        result = calculate_timeliness_score(df)
        # Should return a value between 0 and 1
        self.assertGreaterEqual(result, 0.0)
        self.assertLessEqual(result, 1.0)
        # Recent timestamps should give a higher score
        self.assertGreater(result, 0.0)
    
    def test_business_rule_anomaly_detection_empty(self):
        """Test anomaly detection with empty dataframe."""
        df = pd.DataFrame()
        result = business_rule_anomaly_detection(df)
        self.assertEqual(result, 0.0)
    
    def test_business_rule_anomaly_detection_pandas(self):
        """Test anomaly detection for Pandas."""
        df = pd.DataFrame({
            'Order Amount': [100, 200, 60000],  # One anomaly
            'Time to Delivery': [10, 20, 40],  # One anomaly
            'Fraud Indicator': [0.5, 0.6, 0.8]  # One anomaly
        })
        result = business_rule_anomaly_detection(df)
        self.assertGreaterEqual(result, 0.0)
        self.assertLessEqual(result, 1.0)


class TestSystemInfo(unittest.TestCase):
    """Test SystemInfo class."""
    
    def test_system_info_creation(self):
        """Test SystemInfo creation."""
        info = SystemInfo()
        self.assertIsNotNone(info.cpu_count)
        self.assertGreater(info.memory_gb, 0)
        self.assertIsNotNone(info.python_version)
        self.assertIsNotNone(info.timestamp)
    
    def test_system_info_to_dict(self):
        """Test SystemInfo to_dict conversion."""
        info = SystemInfo()
        info_dict = info.to_dict()
        self.assertIn('cpu_count', info_dict)
        self.assertIn('memory_gb', info_dict)
        self.assertIn('python_version', info_dict)
        self.assertIn('timestamp', info_dict)


class TestBenchmarkResults(unittest.TestCase):
    """Test BenchmarkResults class."""
    
    def test_benchmark_results_creation(self):
        """Test BenchmarkResults creation."""
        system_info = SystemInfo()
        results = BenchmarkResults(
            mean_time=1.0,
            std_time=0.1,
            cv=10.0,
            quality_scores={'completeness': 0.9},
            system_info=system_info,
            raw_times=[0.95, 1.0, 1.05, 1.02, 0.98]
        )
        self.assertEqual(results.mean_time, 1.0)
        self.assertEqual(results.cv, 10.0)
        self.assertEqual(len(results.raw_times), 5)
    
    def test_benchmark_results_to_tuple(self):
        """Test BenchmarkResults to_tuple conversion."""
        system_info = SystemInfo()
        raw_times = [0.95, 1.0, 1.05, 1.02, 0.98]
        results = BenchmarkResults(
            mean_time=1.0,
            std_time=0.1,
            cv=10.0,
            quality_scores={'completeness': 0.9},
            system_info=system_info,
            raw_times=raw_times
        )
        tuple_result = results.to_tuple()
        self.assertEqual(len(tuple_result), 5)
        self.assertEqual(tuple_result[0], 1.0)


class TestConfig(unittest.TestCase):
    """Test configuration constants."""
    
    def test_warmup_runs_positive(self):
        """Test warmup runs is positive."""
        self.assertGreater(WARMUP_RUNS, 0)
    
    def test_performance_runs_positive(self):
        """Test performance runs is positive."""
        self.assertGreater(PERFORMANCE_RUNS, 0)
    
    def test_quality_weights_sum(self):
        """Test quality weights sum to reasonable value."""
        total = sum(QUALITY_WEIGHTS.values())
        self.assertGreater(total, 0)
        self.assertLessEqual(total, 1.0)
    
    def test_business_rules_valid(self):
        """Test business rules are valid."""
        self.assertIn('order_amount_range', BUSINESS_RULES)
        self.assertIn('delivery_time_max', BUSINESS_RULES)
        self.assertIn('fraud_threshold', BUSINESS_RULES)


if __name__ == '__main__':
    unittest.main()

