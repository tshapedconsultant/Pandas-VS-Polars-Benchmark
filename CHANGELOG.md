# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [3.0.0] - 2025-11-25

### Added
- **Performance Visualizations**: Matplotlib-based charts showing distribution, box plots, CV comparison, and timeseries analysis
- **Enhanced ETL Workload**: Realistic multi-step operations (group-by, aggregate, filter, sort) instead of simple read operations
- **Modern Dependency Management**: `pyproject.toml` with PEP 518/621 compliance and version pinning
- **Visualization Module**: `visualization.py` with two chart types (distribution and timeseries)
- Modular architecture with separate modules for configuration, execution, validation, and reporting
- Comprehensive unit tests with pytest
- Type hints throughout the codebase
- Lazy Polars import to avoid blocking during module initialization
- Automatic CPU compatibility mode for older hardware
- Enhanced error handling with graceful fallbacks
- Executive summary DOCX report generation
- Statistical variance analysis with Coefficient of Variation (CV)
- Externalized data quality validation (not included in timing)
- Explicit schema definitions for both Pandas and Polars
- 8 warmup runs for steady-state performance measurement
- 20 performance runs for statistical rigor

### Changed
- Refactored from monolithic script to modular design
- Improved encapsulation with class-based architecture
- Better separation of concerns (config, execution, validation, reporting)
- Enhanced documentation and README

### Fixed
- Polars datetime calculation bug in timeliness score (proper column aliasing for converted timestamps)
- Division by zero protection in variance calculations
- Bare except clauses replaced with specific exception handling
- File validation before benchmark execution
- SystemInfo object handling in report generation
- Type annotation compatibility issues
- Redundant POLARS_SCHEMA callable check (simplified to direct call)
- Schema mismatch in Polars timestamp operations

### Security
- Added input validation for file paths
- Improved error handling to prevent information leakage

## [2.0.0] - Previous Version

### Added
- Initial benchmark implementation
- Basic performance comparison
- Data quality validation

## [1.0.0] - Initial Release

### Added
- Basic Pandas vs Polars comparison
- Simple performance metrics

---

## Version History

- **v3.0.0**: Complete refactoring with modular architecture, comprehensive testing, and production-ready code
- **v2.0.0**: Enhanced benchmark with better methodology
- **v1.0.0**: Initial release

## Upgrade Notes

### From v2.x to v3.0.0

- **Breaking Changes**: 
  - Module structure changed - imports need to be updated
  - Configuration moved to `benchmark_config.py`
  - Execution logic moved to `benchmark_runner.py`
  
- **Migration**:
  - Update imports if using as a library
  - Install new dependencies: `pip install -r requirements.txt`
  - For older CPUs, ensure `polars[rtcompat]` is installed

### From v1.x to v3.0.0

- Complete rewrite with new architecture
- Review README for new usage instructions
- Update any custom scripts that import the benchmark

---

## Future Roadmap

### Planned for v3.1.0
- [ ] Additional benchmark scenarios
- [ ] JSON output format option
- [ ] HTML report generation
- [ ] Docker containerization
- [ ] CI/CD pipeline setup

### Under Consideration
- [ ] Real-time monitoring integration
- [ ] Cloud deployment guides
- [ ] Performance regression testing
- [ ] Extended dataset support

