"""Benchmark execution classes."""
import sys
import time
import statistics as stats
import os
from typing import Dict, Tuple, List
from pathlib import Path
import pandas as pd
# Polars will be imported lazily in PolarsBenchmark class to avoid blocking

from benchmark_config import (
    WARMUP_RUNS,
    PERFORMANCE_RUNS,
    CSV_FILE,
    PANDAS_DTYPES,
    POLARS_SCHEMA
)
from data_quality import calculate_quality_scores


class SystemInfo:
    """Encapsulates system configuration information."""
    
    def __init__(self):
        try:
            import psutil
            self.cpu_count = os.cpu_count() or 1
            self.memory_gb = psutil.virtual_memory().total / (1024**3)
            self.python_version = f"{os.sys.version_info.major}.{os.sys.version_info.minor}"
            from datetime import datetime
            self.timestamp = datetime.now().isoformat()
        except Exception as e:
            # Fallback if psutil fails
            self.cpu_count = os.cpu_count() or 1
            self.memory_gb = 8.0  # Default
            self.python_version = f"{os.sys.version_info.major}.{os.sys.version_info.minor}"
            from datetime import datetime
            self.timestamp = datetime.now().isoformat()
    
    def to_dict(self) -> Dict:
        """Convert to dictionary for serialization."""
        return {
            "cpu_count": self.cpu_count,
            "memory_gb": self.memory_gb,
            "python_version": self.python_version,
            "timestamp": self.timestamp
        }


class BenchmarkResults:
    """Encapsulates benchmark results."""
    
    def __init__(
        self,
        mean_time: float,
        std_time: float,
        cv: float,
        quality_scores: Dict[str, float],
        system_info: SystemInfo,
        raw_times: List[float]
    ):
        self.mean_time = mean_time
        self.std_time = std_time
        self.cv = cv
        self.quality_scores = quality_scores
        self.system_info = system_info
        self.raw_times = raw_times  # Store raw execution times for visualization
    
    def to_tuple(self) -> Tuple:
        """Convert to tuple for backward compatibility."""
        return (
            self.mean_time,
            self.std_time,
            self.cv,
            self.quality_scores,
            self.system_info.to_dict()
        )


class BaseBenchmark:
    """Base class for benchmark runners."""
    
    def __init__(self, csv_file: str = CSV_FILE):
        self.csv_file = csv_file
        self._validate_file()
    
    def _validate_file(self) -> None:
        """Validate that CSV file exists."""
        if not Path(self.csv_file).exists():
            raise FileNotFoundError(
                f"CSV file not found: {self.csv_file}. "
                "Please ensure the dataset file exists."
            )
    
    def run_warmup(self) -> None:
        """Run warmup iterations."""
        raise NotImplementedError
    
    def run_performance_benchmark(self) -> List[float]:
        """Run performance benchmark and return times."""
        raise NotImplementedError
    
    def run_quality_validation(self) -> Dict[str, float]:
        """Run externalized data quality validation."""
        raise NotImplementedError
    
    def run(self) -> BenchmarkResults:
        """Run complete benchmark."""
        import sys
        print(f"   System: Initializing...", flush=True)
        sys.stdout.flush()
        system_info = SystemInfo()
        print(f"   System: {system_info.cpu_count} cores, {system_info.memory_gb:.1f}GB RAM", flush=True)
        sys.stdout.flush()
        
        # Warmup
        self.run_warmup()
        
        # Performance benchmark
        times = self.run_performance_benchmark()
        
        if len(times) == 0:
            raise ValueError("No performance measurements collected")
        
        mean_time = stats.mean(times)
        std_time = stats.pstdev(times) if len(times) > 1 else 0.0
        cv = (std_time / mean_time) * 100.0 if mean_time > 0 else 0.0
        
        # Quality validation
        quality_scores = self.run_quality_validation()
        
        # Create result with raw times for visualization
        return BenchmarkResults(
            mean_time=mean_time,
            std_time=std_time,
            cv=cv,
            quality_scores=quality_scores,
            system_info=system_info,
            raw_times=times
        )


class PandasBenchmark(BaseBenchmark):
    """Pandas benchmark runner."""
    
    def run_warmup(self) -> None:
        """Run warmup iterations for Pandas."""
        print(f"   Running {WARMUP_RUNS} warmup iterations...")
        for i in range(WARMUP_RUNS):
            _ = pd.read_csv(self.csv_file, dtype=PANDAS_DTYPES)
            if i % 2 == 0:
                print(f"     Warmup {i+1}/{WARMUP_RUNS}")
    
    def run_performance_benchmark(self) -> List[float]:
        """Run performance benchmark for Pandas."""
        def performance_only() -> float:
            """Isolated performance timing with realistic ETL workload."""
            t0 = time.perf_counter()
            # Read CSV with explicit schema
            df = pd.read_csv(self.csv_file, dtype=PANDAS_DTYPES)
            
            # Realistic ETL operations
            df = df.drop_duplicates()
            # Group by and aggregate (simulating real ETL)
            if 'Supplier ID' in df.columns and 'Order Amount' in df.columns:
                summary = df.groupby('Supplier ID')['Order Amount'].agg(['sum', 'mean', 'count'])
            # Filter operations
            if 'Order Amount' in df.columns:
                filtered = df[df['Order Amount'] > 0]
            # Sort operation
            if 'Timestamp' in df.columns:
                df_sorted = df.sort_values('Timestamp', na_position='last')
            
            # Touch data to ensure operations complete
            _ = len(df)
            return time.perf_counter() - t0
        
        times = []
        for i in range(PERFORMANCE_RUNS):
            elapsed = performance_only()
            times.append(elapsed)
            if i % 5 == 0:
                print(f"   Performance Run {i+1}/{PERFORMANCE_RUNS}: {elapsed:.4f}s")
        
        return times
    
    def run_quality_validation(self) -> Dict[str, float]:
        """Run externalized data quality validation for Pandas."""
        print("   Running externalized data quality validation...")
        df = pd.read_csv(self.csv_file, dtype=PANDAS_DTYPES)
        df = df.drop_duplicates()
        return calculate_quality_scores(df)


class PolarsBenchmark(BaseBenchmark):
    """Polars benchmark runner."""
    
    def __init__(self, csv_file: str = CSV_FILE):
        """Initialize Polars benchmark - import polars here to avoid blocking."""
        print("   ⏳ Initializing Polars (this may take 10-30 seconds)...", flush=True)
        sys.stdout.flush()
        import os
        
        # Set environment variable to skip CPU check if needed
        # This helps with older CPUs that don't have AVX2
        if 'POLARS_SKIP_CPU_CHECK' not in os.environ:
            os.environ['POLARS_SKIP_CPU_CHECK'] = '1'
        
        start = time.time()
        try:
            import polars as pl
            self.pl = pl
            elapsed = time.time() - start
            print(f"   ✅ Polars initialized successfully ({elapsed:.1f}s)", flush=True)
        except Exception as e:
            print(f"   ❌ ERROR: Polars import failed: {e}", flush=True)
            print("   Try installing: pip install 'polars[rtcompat]'", flush=True)
            raise
        sys.stdout.flush()
        super().__init__(csv_file)
    
    def run_warmup(self) -> None:
        """Run warmup iterations for Polars."""
        print(f"   Running {WARMUP_RUNS} warmup iterations...")
        for i in range(WARMUP_RUNS):
            schema = POLARS_SCHEMA()  # POLARS_SCHEMA is always callable and handles lazy loading
            _ = self.pl.read_csv(
                self.csv_file,
                schema=schema,
                truncate_ragged_lines=True,
                ignore_errors=True
            )
            if i % 2 == 0:
                print(f"     Warmup {i+1}/{WARMUP_RUNS}")
    
    def run_performance_benchmark(self) -> List[float]:
        """Run performance benchmark for Polars."""
        def performance_only() -> float:
            """Isolated performance timing with realistic ETL workload."""
            t0 = time.perf_counter()
            schema = POLARS_SCHEMA()  # POLARS_SCHEMA is always callable and handles lazy loading
            # Read CSV with explicit schema
            df = self.pl.read_csv(
                self.csv_file,
                schema=schema,
                truncate_ragged_lines=True,
                ignore_errors=True
            )
            
            # Realistic ETL operations
            df = df.unique()
            # Group by and aggregate (simulating real ETL)
            if 'Supplier ID' in df.columns and 'Order Amount' in df.columns:
                summary = df.group_by('Supplier ID').agg([
                    self.pl.col('Order Amount').sum().alias('total'),
                    self.pl.col('Order Amount').mean().alias('avg'),
                    self.pl.col('Order Amount').count().alias('count')
                ])
            # Filter operations
            if 'Order Amount' in df.columns:
                filtered = df.filter(self.pl.col('Order Amount') > 0)
            # Sort operation
            if 'Timestamp' in df.columns:
                df_sorted = df.sort('Timestamp', nulls_last=True)
            
            # Touch data to ensure operations complete
            _ = df.height
            return time.perf_counter() - t0
        
        times = []
        for i in range(PERFORMANCE_RUNS):
            elapsed = performance_only()
            times.append(elapsed)
            if i % 5 == 0:
                print(f"   Performance Run {i+1}/{PERFORMANCE_RUNS}: {elapsed:.4f}s")
        
        return times
    
    def run_quality_validation(self) -> Dict[str, float]:
        """Run externalized data quality validation for Polars."""
        print("   Running externalized data quality validation...")
        schema = POLARS_SCHEMA()  # POLARS_SCHEMA is always callable and handles lazy loading
        df = self.pl.read_csv(
            self.csv_file,
            schema=schema,
            truncate_ragged_lines=True,
            ignore_errors=True
        )
        df = df.unique()
        return calculate_quality_scores(df)

