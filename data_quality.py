"""Data quality validation functions."""
from typing import Dict, Union, Any
import re
from datetime import datetime
import numpy as np
import pandas as pd
# Polars imported lazily when needed
from benchmark_config import QUALITY_WEIGHTS, BUSINESS_RULES

def _get_polars():
    """Lazy import of polars."""
    import polars as pl
    return pl


def validate_cryptographic_hash(hash_str: str) -> bool:
    """Cryptographic hash validation - used by both libraries."""
    if not isinstance(hash_str, str):
        return False
    if not re.match(r'^0x[a-fA-F0-9]+$', hash_str):
        return False
    hex_part = hash_str[2:]
    if len(hex_part) not in [32, 40, 64]:
        return False
    try:
        hex_bytes = bytes.fromhex(hex_part)
        if len(set(hex_bytes)) < 4:
            return False
        return True
    except ValueError:
        return False


def calculate_weighted_completeness(
    df: Union[pd.DataFrame, Any],  # Any for Polars DataFrame
    weights: Dict[str, float]
) -> float:
    """Weighted completeness calculation - used by both libraries."""
    total_weight = sum(weights.values())
    if total_weight == 0:
        return 0.0
    
    weighted_score = 0.0
    
    for field, weight in weights.items():
        if field in df.columns:
            if hasattr(df, 'isnull'):  # Pandas
                completeness = 1.0 - (df[field].isnull().sum() / len(df))
            else:  # Polars
                pl = _get_polars()  # Lazy import
                nulls = df.select(pl.col(field).is_null().sum()).item()
                completeness = 1.0 - (nulls / df.height)
            weighted_score += completeness * weight
    
    return weighted_score / total_weight


def check_data_consistency(
    df: Union[pd.DataFrame, Any]  # Any for Polars DataFrame
) -> float:
    """Consistency check - used by both libraries."""
    consistency_score = 1.0
    
    if 'Transaction ID' in df.columns and 'Supplier ID' in df.columns:
        if hasattr(df, 'select'):  # Polars
            pl = _get_polars()  # Lazy import
            tx_pattern = df.select(
                pl.col('Transaction ID').str.contains(r'^TX\d+$').mean()
            ).item()
            supplier_pattern = df.select(
                pl.col('Supplier ID').str.contains(r'^SUP\d+$').mean()
            ).item()
        else:  # Pandas
            tx_pattern = df['Transaction ID'].str.match(r'^TX\d+$').mean()
            supplier_pattern = df['Supplier ID'].str.match(r'^SUP\d+$').mean()
        consistency_score *= (tx_pattern + supplier_pattern) / 2.0
    
    if 'Order Amount' in df.columns:
        if hasattr(df, 'select'):  # Polars
            pl = _get_polars()  # Lazy import
            positive_amounts = df.select(
                (pl.col('Order Amount') > 0).mean()
            ).item()
        else:  # Pandas
            positive_amounts = (df['Order Amount'] > 0).mean()
        if positive_amounts is not None:
            consistency_score *= positive_amounts
    
    return consistency_score


def calculate_timeliness_score(
    df: Union[pd.DataFrame, Any]  # Any for Polars DataFrame
) -> float:
    """Timeliness calculation - used by both libraries."""
    if 'Timestamp' not in df.columns:
        return 1.0
    
    try:
        if hasattr(df, 'select'):  # Polars
            pl = _get_polars()  # Lazy import
            # Convert timestamp column and alias it to ensure correct datatype
            df_timestamped = df.with_columns(
                pl.col('Timestamp').str.to_datetime().alias('Timestamp_DT')
            )
            now = datetime.now()
            now_pl = pl.lit(now, dtype=pl.Datetime)
            # Use the converted column for subtraction
            time_diffs_expr = (
                (now_pl - pl.col('Timestamp_DT')).dt.total_seconds() / 86400.0
            )
            time_diffs = df_timestamped.select(time_diffs_expr).to_series().to_numpy()
        else:  # Pandas
            df_copy = df.copy()
            df_copy['Timestamp'] = pd.to_datetime(df_copy['Timestamp'])
            now = datetime.now()
            time_diffs = (now - df_copy['Timestamp']).dt.days.values
        
        if len(time_diffs) == 0:
            return 1.0
            
        max_age = float(np.max(time_diffs))
        if max_age == 0:
            return 1.0
        
        timeliness_score = float(np.exp(-time_diffs / (max_age * 0.1)).mean())
        return min(timeliness_score, 1.0)
    except (ValueError, TypeError, AttributeError, KeyError) as e:
        # Log error in production, return default for now
        return 0.5


def business_rule_anomaly_detection(
    df: Union[pd.DataFrame, Any]  # Any for Polars DataFrame
) -> float:
    """Business rule anomaly detection - used by both libraries."""
    if hasattr(df, 'select'):  # Polars
        total_records = df.height
    else:  # Pandas
        total_records = len(df)
    
    if total_records == 0:
        return 0.0
    
    anomalies = 0
    
    # Order amount anomalies
    if 'Order Amount' in df.columns:
        min_amt, max_amt = BUSINESS_RULES['order_amount_range']
        if hasattr(df, 'select'):  # Polars
            pl = _get_polars()  # Lazy import
            amount_anomalies = df.select(
                ((pl.col('Order Amount') < min_amt) |
                 (pl.col('Order Amount') > max_amt)).sum()
            ).item()
        else:  # Pandas
            amount_anomalies = (
                (df['Order Amount'] < min_amt) |
                (df['Order Amount'] > max_amt)
            ).sum()
        anomalies += amount_anomalies
    
    # Delivery time anomalies
    if 'Time to Delivery' in df.columns:
        max_delivery = BUSINESS_RULES['delivery_time_max']
        if hasattr(df, 'select'):  # Polars
            pl = _get_polars()  # Lazy import
            delivery_anomalies = df.select(
                (pl.col('Time to Delivery') > max_delivery).sum()
            ).item()
        else:  # Pandas
            delivery_anomalies = (df['Time to Delivery'] > max_delivery).sum()
        anomalies += delivery_anomalies
    
    # Fraud indicator anomalies
    if 'Fraud Indicator' in df.columns:
        fraud_threshold = BUSINESS_RULES['fraud_threshold']
        if hasattr(df, 'select'):  # Polars
            pl = _get_polars()  # Lazy import
            fraud_anomalies = df.select(
                (pl.col('Fraud Indicator') > fraud_threshold).sum()
            ).item()
        else:  # Pandas
            fraud_anomalies = (df['Fraud Indicator'] > fraud_threshold).sum()
        anomalies += fraud_anomalies
    
    return max(0.0, 1.0 - (anomalies / (total_records * 3)))


def calculate_quality_scores(
    df: Union[pd.DataFrame, Any]  # Any for Polars DataFrame
) -> Dict[str, float]:
    """Calculate all quality scores for a dataframe."""
    # Calculate validity score
    validity_score = 1.0
    if 'Transaction Hash' in df.columns:
        if hasattr(df, 'apply'):  # Pandas
            validity_score = df['Transaction Hash'].apply(
                validate_cryptographic_hash
            ).mean()
        else:  # Polars
            pl = _get_polars()  # Lazy import
            validity_score = df.select(
                pl.col('Transaction Hash').map_elements(
                    validate_cryptographic_hash,
                    return_dtype=pl.Boolean
                )
            ).mean().item()
    
    return {
        'completeness': calculate_weighted_completeness(df, QUALITY_WEIGHTS),
        'validity': validity_score,
        'consistency': check_data_consistency(df),
        'timeliness': calculate_timeliness_score(df),
        'anomaly_detection': business_rule_anomaly_detection(df)
    }

