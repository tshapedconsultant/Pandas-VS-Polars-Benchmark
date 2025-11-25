"""Configuration constants for the benchmark."""
from typing import Dict, Tuple, Union

# Benchmark Configuration
WARMUP_RUNS: int = 8
PERFORMANCE_RUNS: int = 20
CSV_FILE: str = "trust_chain_dataset.csv"

# Explicit data type schemas for both libraries
PANDAS_DTYPES: Dict[str, str] = {
    'Transaction ID': 'string',
    'Timestamp': 'string',
    'Supplier ID': 'string',
    'Customer ID': 'string',
    'Order Amount': 'float64',
    'Transaction Hash': 'string',
    'Fraud Indicator': 'int64',
    'Order Status': 'string',
    'Payment Status': 'string',
    'Time to Delivery': 'int64',
    'Quantity Mismatch': 'int64',
    'Smart Contract Status': 'string',
    'GPS Coordinates': 'string',
    'Temperature': 'float64',
    'Humidity': 'float64',
    'Email': 'string',
    'Phone': 'string',
    'Supplier Trust Score': 'float64',
    'Customer Trust Score': 'float64'
}

# Lazy Polars schema - import polars only when needed
_POLARS_SCHEMA_CACHE = None

def get_polars_schema():
    """Get Polars schema with lazy import to avoid blocking on module import."""
    global _POLARS_SCHEMA_CACHE
    if _POLARS_SCHEMA_CACHE is None:
        import polars as pl
        _POLARS_SCHEMA_CACHE = {
            'Transaction ID': pl.Utf8,
            'Timestamp': pl.Utf8,
            'Supplier ID': pl.Utf8,
            'Customer ID': pl.Utf8,
            'Order Amount': pl.Float64,
            'Transaction Hash': pl.Utf8,
            'Fraud Indicator': pl.Int64,
            'Order Status': pl.Utf8,
            'Payment Status': pl.Utf8,
            'Time to Delivery': pl.Int64,
            'Quantity Mismatch': pl.Int64,
            'Smart Contract Status': pl.Utf8,
            'GPS Coordinates': pl.Utf8,
            'Temperature': pl.Float64,
            'Humidity': pl.Float64,
            'Email': pl.Utf8,
            'Phone': pl.Utf8,
            'Supplier Trust Score': pl.Float64,
            'Customer Trust Score': pl.Float64
        }
    return _POLARS_SCHEMA_CACHE

# For backward compatibility - property that calls the function
class _POLARS_SCHEMA:
    """Lazy Polars schema accessor."""
    def __call__(self):
        return get_polars_schema()
    
    def __getitem__(self, key):
        return get_polars_schema()[key]
    
    def keys(self):
        return get_polars_schema().keys()
    
    def items(self):
        return get_polars_schema().items()

POLARS_SCHEMA = _POLARS_SCHEMA()

# Data Quality Weights (external to performance timing)
QUALITY_WEIGHTS: Dict[str, float] = {
    "Transaction ID": 0.30,
    "Supplier ID": 0.25,
    "Customer ID": 0.25,
    "Order Amount": 0.20
}

BUSINESS_RULES: Dict[str, Union[Tuple[float, float], int, float]] = {
    "order_amount_range": (100, 50000),
    "delivery_time_max": 30,
    "fraud_threshold": 0.7
}
