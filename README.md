# 🚀 Rigorous Pandas vs. Polars Performance & Reliability Benchmark (V3)

[![GitHub](https://img.shields.io/badge/GitHub-tshapedconsultant-blue)](https://github.com/tshapedconsultant/Pandas-VS-Polars-Benchmark)
[![License: GPL-3.0](https://img.shields.io/badge/License-GPL%20v3.0-blue.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

A statistically rigorous benchmark comparing **Pandas** and **Polars** for high-performance data processing, evaluating the trade-offs between speed and reliability for production deployment.

**Repository**: [https://github.com/tshapedconsultant/Pandas-VS-Polars-Benchmark](https://github.com/tshapedconsultant/Pandas-VS-Polars-Benchmark)

## 📊 Key Results

- **5.5x Performance Boost**: Polars delivers a 5.5x speedup over Pandas for core data transformations
- **Reliability Assessment**: Polars shows 10.4% Coefficient of Variation (CV) compared to Pandas' stable 6.8% CV (1.5x higher variance)
- **Root Cause Analysis**: Variance stems from legacy hardware limitations (thermal throttling, limited memory bandwidth), not algorithmic issues
- **Strategic Recommendation**: Deploy Polars with real-time performance monitoring and a Pandas fallback strategy

## 📈 Performance Visualizations

The benchmark automatically generates two comprehensive visualizations that provide deep insights into performance characteristics and reliability. These visualizations are automatically created when you run the benchmark and saved as high-resolution PNG files (300 DPI).

> **Note**: Sample visualizations are generated after running the benchmark. The examples below describe what each visualization shows and how to interpret them.

### 1. Performance Distribution Analysis

**File**: `benchmark_performance_distribution.png`

![Performance Distribution](benchmark_performance_distribution.png)

*Example: 4-panel statistical analysis showing distribution, variability, reliability, and summary metrics*

This 4-panel visualization provides a complete statistical overview:

#### Panel 1: Performance Distribution (Histogram)
- **Purpose**: Shows the frequency distribution of execution times across all 20 runs
- **Insights**: 
  - Visual comparison of performance spread between Pandas and Polars
  - Identifies outliers and performance consistency
  - Mean execution times are marked with dashed lines
- **Key Metrics**: Displays CV (Coefficient of Variation) for each library in the legend

#### Panel 2: Performance Variability (Box Plot)
- **Purpose**: Statistical summary of performance variability
- **Insights**:
  - **Box**: Interquartile range (IQR) showing middle 50% of runs
  - **Whiskers**: Range of typical performance (excluding outliers)
  - **Median Line**: Central tendency indicator
  - **Outliers**: Points beyond 1.5× IQR (marked individually)
- **Interpretation**: Tighter boxes indicate more consistent performance

#### Panel 3: Reliability Assessment (CV Comparison)
- **Purpose**: Direct comparison of Coefficient of Variation (reliability metric)
- **Insights**:
  - **Lower CV = Higher Reliability**: More consistent performance across runs
  - **Threshold Lines**: 
    - Green (5%): Excellent reliability
    - Orange (10%): Good reliability
  - **Production Impact**: Higher CV indicates need for monitoring and fallback strategies
- **Decision Support**: Helps assess production readiness based on variance tolerance

#### Panel 4: Benchmark Summary
- **Purpose**: Quick reference for key metrics and recommendations
- **Contains**:
  - Performance improvement (speedup factor)
  - Mean time, standard deviation, and CV for both libraries
  - Reliability status (Excellent/Good/Needs Monitoring)
  - Variance ratio comparison
  - Production deployment recommendation

**Example Interpretation**:
```
If Polars shows CV > 10%:
→ Deploy with monitoring
→ Implement fallback to Pandas
→ Monitor for thermal throttling
```

### 2. Timeseries Performance Analysis

**File**: `benchmark_timeseries.png`

![Timeseries Performance](benchmark_timeseries.png)

*Example: Performance evolution across 20 benchmark runs showing consistency and trends*

This single-panel chart tracks performance evolution across all benchmark runs:

- **Purpose**: Identify performance trends, stability, and anomalies over time
- **Features**:
  - **Line Plot**: Shows execution time for each of the 20 runs
  - **Mean Lines**: Horizontal dashed lines indicate average performance
  - **Trend Analysis**: Reveals if performance degrades, improves, or remains stable
- **Insights**:
  - **Stable Lines**: Consistent performance (good for production)
  - **Upward Trends**: Potential thermal throttling or resource contention
  - **Spikes**: Outliers that may indicate system-level interference
  - **Gap Between Lines**: Visual representation of speedup magnitude

**Use Cases**:
- Detecting performance degradation patterns
- Identifying system-level interference (background processes)
- Validating steady-state performance (no warmup effects)
- Comparing consistency between libraries visually

### How to Generate Visualizations

Visualizations are automatically generated when you run the benchmark:

```bash
python rigorous_benchmark_v3_final.py
```

The script will create:
- `benchmark_performance_distribution.png` - 4-panel statistical analysis
- `benchmark_timeseries.png` - Performance evolution chart

Both files are saved as high-resolution PNG images (300 DPI) suitable for reports and presentations.

### Visualization Best Practices

1. **Compare Across Systems**: Run benchmarks on different hardware to understand variance sources
2. **Monitor Trends**: Track CV over time to detect degradation
3. **Use in Reports**: Include visualizations in executive summaries for clear communication
4. **Production Planning**: Use CV thresholds to set monitoring alerts and fallback triggers

## 🎯 Use Cases

This benchmark is designed for:

1. **Data Engineering Teams** evaluating migration from Pandas to Polars for production pipelines
2. **Performance Engineers** needing statistically defensible benchmarks for executive reporting
3. **DevOps Teams** assessing reliability and variance in production environments
4. **Data Scientists** comparing library performance for large-scale data transformations
5. **Technical Decision Makers** balancing speed improvements with operational reliability

### When to Use This Benchmark

- ✅ Evaluating performance improvements for data processing pipelines
- ✅ Assessing production reliability and variance
- ✅ Making data-driven decisions about library selection
- ✅ Understanding hardware impact on performance variance
- ✅ Establishing baseline performance metrics

## 🔬 Methodology (V3)

### Statistically Perfected Approach

The V3 methodology ensures defensible, steady-state performance results:

1. **Explicit Schemas**: Both libraries use explicit data type schemas to eliminate inference overhead
2. **8 Warmup Runs**: Dedicated warmup iterations ensure steady-state performance measurement
3. **Isolated Timing**: Only core data operations are timed (read CSV, drop duplicates)
4. **20-Run Testing**: Statistical rigor with 20 performance runs per library
5. **Variance Analysis**: Coefficient of Variation (CV) analysis for reliability assessment
6. **Externalized Validation**: Data quality checks run separately to avoid timing contamination

### Why We Don't Clean the Data

**Critical Design Decision**: The benchmark intentionally does **NOT** perform data cleaning operations to ensure a fair comparison.

#### Fair Benchmarking Principles

1. **Equal Workload**: Both libraries perform identical operations (read CSV + drop duplicates), ensuring neither has an unfair advantage
2. **Core Performance Focus**: We measure the fundamental data transformation capabilities, not data cleaning algorithms
3. **Elimination of Bias**: Data cleaning operations can favor one library over another due to:
   - Different default behaviors
   - Varying optimization strategies
   - Library-specific optimizations for certain cleaning patterns
4. **Reproducibility**: Minimal operations ensure consistent, reproducible results across different systems
5. **Real-World Relevance**: In production, data cleaning is often done separately or upstream, making this a more realistic benchmark

#### What We Do Instead

- **Externalized Data Quality Validation**: Quality checks (completeness, validity, consistency, timeliness, anomaly detection) are performed separately and reported independently
- **Schema Enforcement**: Explicit data types ensure both libraries handle the data identically
- **Minimal Transformations**: Only essential operations (read + deduplication) are timed

This approach provides a **fair, apples-to-apples comparison** of core data processing performance without introducing bias from data cleaning operations.

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Minimum 4GB RAM (8GB+ recommended)
- Modern CPU with multiple cores for Polars optimization

### Installation

```bash
# Clone the repository
git clone https://github.com/tshapedconsultant/Pandas-VS-Polars-Benchmark.git
cd Pandas-VS-Polars-Benchmark

# Install dependencies (recommended)
pip install -r requirements.txt

# Or install using modern Python packaging
pip install -e .
```

**Note**: The project uses `pyproject.toml` for modern Python packaging with version pinning for reproducibility.

**Note for Older CPUs**: If you encounter CPU feature warnings, Polars will automatically use compatibility mode. For best results on older hardware, ensure `polars[rtcompat]` is installed (included in requirements.txt).

### Run Benchmark

```bash
python rigorous_benchmark_v3_final.py
```

This will:
- Run 8 warmup iterations for each library
- Execute 20 performance runs with statistical analysis
- Generate performance visualizations (PNG files)
- Create an executive summary report (DOCX file)
- Generate an executive summary DOCX report
- Create performance visualization charts (PNG)
- Display variance analysis and reliability metrics

**Expected Duration**: 5-10 minutes (56 total iterations: 8 warmup + 20 performance × 2 libraries)

**Output Files**:
- `rigorous_pandasvspolarsbenchmark_v3_final.docx` - Executive summary report
- `benchmark_performance_distribution.png` - Performance distribution visualization
- `benchmark_timeseries.png` - Timeseries performance chart

### Run Tests

```bash
# Using pytest
pytest test_benchmark.py -v

# Or using unittest
python test_benchmark.py
```

## 📈 Results Interpretation

### Performance Metrics

- **Mean Time**: Average execution time across 20 runs
- **Standard Deviation**: Variability in performance
- **Coefficient of Variation (CV)**: Normalized variance metric (lower is better)

### Reliability Assessment

- **CV < 5%**: Excellent stability
- **CV 5-10%**: Good stability (Pandas: 6.8%)
- **CV > 10%**: High variance, requires monitoring (Polars: 10.4%)

### Production Implications

The higher variance in Polars (10.4% vs 6.8%) indicates:
- Potential SLA compliance risks in production
- Need for performance monitoring and alerting
- Consideration of fallback strategies
- Hardware requirements may impact variance

## 🔍 Root Cause Analysis

The variance observed in Polars performance is attributed to **hardware limitations**, not algorithmic instability:

- **Legacy Hardware Impact**: Older systems (4 cores, limited RAM) create resource constraints
- **CPU Architecture**: Older processors may lack modern instruction sets Polars optimizes for
- **Memory Bandwidth**: Limited bandwidth affects Polars' vectorized operations more than Pandas
- **Thermal Throttling**: CPU throttling during multi-threaded operations creates variance

**Conclusion**: Polars will perform more consistently on modern, dedicated server hardware with adequate resources.

## 📁 Project Structure

```
PandasvsPolars/
├── README.md                          # This file
├── LICENSE                            # GNU GPL v3.0
├── CONTRIBUTING.md                    # Contribution guidelines
├── CHANGELOG.md                       # Version history
├── pyproject.toml                     # Modern Python project configuration
├── requirements.txt                   # Dependencies (with version pinning)
├── rigorous_benchmark_v3_final.py     # Main benchmark script (V3)
├── benchmark_config.py                # Configuration constants
├── benchmark_runner.py                # Benchmark execution classes
├── data_quality.py                   # Data quality validation functions
├── report_generator.py                # Executive report generation
├── visualization.py                   # Performance visualization utilities
├── test_benchmark.py                 # Unit tests
├── trust_chain_dataset.csv            # Test dataset
├── .gitignore                         # Git ignore rules
├── .gitattributes                     # Line ending normalization
└── rigorous_pandasvspolarsbenchmark_v3_final.docx  # Generated report (example)
```

## 🛠️ Technical Details

### Benchmark Operations

The timed operations simulate a **realistic ETL workload** that better represents production scenarios:

1. **CSV Reading**: Load data with explicit schema (eliminates inference overhead)
2. **Deduplication**: Remove duplicate records
3. **Group By & Aggregate**: Group by supplier and calculate statistics (sum, mean, count)
4. **Filtering**: Filter records based on business rules (e.g., positive amounts)
5. **Sorting**: Sort by timestamp for chronological analysis

This multi-step workload provides a more accurate comparison than simple read operations, as it exercises the full data processing pipeline that both libraries would handle in production.

### Data Quality Validation (Externalized)

Performed separately, not timed:
- Weighted completeness scoring
- Cryptographic hash validation
- Data consistency checks
- Timeliness scoring
- Business rule anomaly detection

### System Requirements

- **Python**: 3.8 or higher
- **Memory**: Minimum 4GB RAM (8GB+ recommended)
- **CPU**: Modern multi-core processor recommended for optimal Polars performance
- **Storage**: ~10MB for dataset and dependencies

### Architecture

The project uses a modular architecture:

- **Configuration Layer** (`benchmark_config.py`): Centralized constants and schemas with lazy Polars loading
- **Execution Layer** (`benchmark_runner.py`): Benchmark orchestration with proper encapsulation
- **Validation Layer** (`data_quality.py`): Externalized quality checks with lazy imports
- **Reporting Layer** (`report_generator.py`): Executive summary generation
- **Visualization Layer** (`visualization.py`): Performance charts and visualizations

### Dependency Management

The project uses modern Python packaging:

- **`pyproject.toml`**: PEP 518/621 compliant project configuration with version pinning
- **`requirements.txt`**: Pinned versions for reproducibility
- **Lazy Imports**: Polars and matplotlib are imported only when needed to avoid blocking
- **Optional Dependencies**: Development tools are in optional dependencies

## 📊 Strategic Recommendations

1. **Deploy with Monitoring**: Implement real-time performance variance tracking for Polars
2. **Production Validation**: Test Polars stability in your specific production environment
3. **Fallback Strategy**: Maintain Pandas as a reliable backup for critical operations
4. **Hardware Consideration**: Modern server hardware will show lower variance
5. **SLA Planning**: Account for performance variance in SLA definitions

## 🧪 Testing

The project includes comprehensive unit tests:

```bash
# Run all tests
pytest test_benchmark.py -v

# Run specific test class
pytest test_benchmark.py::TestDataQuality -v
```

Test coverage includes:
- Data quality validation functions
- SystemInfo class functionality
- BenchmarkResults class
- Configuration validation

## 🐛 Troubleshooting

### Polars Import Issues

If Polars fails to import or hangs:

1. **Install compatible version**:
   ```bash
   pip install "polars[rtcompat]"
   ```

2. **Check CPU compatibility**: The benchmark automatically sets `POLARS_SKIP_CPU_CHECK=1` for older CPUs

3. **Verify installation**:
   ```bash
   python -c "import polars; print('Polars OK')"
   ```

### Performance Issues

- **Slow benchmarks**: Normal for first run (5-10 minutes). Subsequent runs may be faster due to caching
- **High variance**: Expected on older hardware. Results will be more consistent on modern servers
- **Memory errors**: Ensure sufficient RAM (8GB+ recommended)

## 📄 License

Copyright © 2025 **Andrés Lage** ([tshapedconsultant](https://github.com/tshapedconsultant)). Licensed under the **GNU General Public License v3.0 (GPL-3.0)** - see the [LICENSE](LICENSE) file for details. Unlike MIT, GPL-3.0 requires derivative works to be distributed under the same license with source available.

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass (`pytest test_benchmark.py`)
6. Commit your changes (`git commit -m 'Add amazing feature'`)
7. Push to the branch (`git push origin feature/amazing-feature`)
8. Open a Pull Request

### Code Style

- Follow PEP 8 style guidelines
- Use type hints where appropriate
- Add docstrings to all functions and classes
- Keep functions focused and modular

## 📞 Support

For questions, issues, or contributions:

- **Open an issue** on GitHub for bug reports or feature requests
- **Check existing issues** to see if your question has been answered
- **Review the documentation** in this README

## 🙏 Acknowledgments

- Built with [Pandas](https://pandas.pydata.org/) and [Polars](https://www.pola.rs/)
- Uses [python-docx](https://python-docx.readthedocs.io/) for report generation
- Statistical methodology based on industry best practices for performance benchmarking

## 📚 Additional Resources

- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Polars Documentation](https://pola-rs.github.io/polars/)
- [Performance Benchmarking Best Practices](https://en.wikipedia.org/wiki/Benchmark_(computing))

---

**Note**: This benchmark focuses on core data transformation performance. For comprehensive data cleaning benchmarks, consider separate evaluation criteria tailored to your specific cleaning requirements.

## 👤 Author

**T-Shaped Consultant**

- GitHub: [@tshapedconsultant](https://github.com/tshapedconsultant)
- Repository: [Pandas-VS-Polars-Benchmark](https://github.com/tshapedconsultant/Pandas-VS-Polars-Benchmark)

**Last Updated**: November 2025
