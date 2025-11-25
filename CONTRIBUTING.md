# Contributing to Pandas vs Polars Benchmark

Thank you for your interest in contributing! This document provides guidelines and instructions for contributing to this project.

## 🎯 How to Contribute

### Reporting Bugs

If you find a bug, please open an issue with:

1. **Clear title and description**
2. **Steps to reproduce** the issue
3. **Expected behavior** vs actual behavior
4. **System information** (OS, Python version, etc.)
5. **Error messages** or logs (if applicable)

### Suggesting Enhancements

We welcome suggestions for improvements! Please include:

1. **Clear description** of the enhancement
2. **Use case** or problem it solves
3. **Proposed solution** (if you have one)
4. **Alternatives considered** (if any)

### Code Contributions

1. **Fork the repository**
2. **Create a feature branch** from `main`
3. **Make your changes** following our coding standards
4. **Add tests** for new functionality
5. **Update documentation** as needed
6. **Ensure all tests pass**
7. **Submit a pull request**

## 📝 Coding Standards

### Python Style

- Follow **PEP 8** style guidelines
- Use **type hints** for function parameters and return types
- Maximum line length: **100 characters**
- Use **4 spaces** for indentation (no tabs)

### Code Organization

- **Modular design**: Keep functions focused and single-purpose
- **Encapsulation**: Use classes to group related functionality
- **Documentation**: Add docstrings to all public functions and classes
- **Comments**: Explain "why", not "what" (code should be self-documenting)

### Example

```python
def calculate_performance_metric(
    times: List[float],
    metric_type: str = "mean"
) -> float:
    """
    Calculate performance metric from timing data.
    
    Args:
        times: List of execution times in seconds
        metric_type: Type of metric ('mean', 'median', 'min')
    
    Returns:
        Calculated metric value
    
    Raises:
        ValueError: If times list is empty or metric_type is invalid
    """
    if not times:
        raise ValueError("Times list cannot be empty")
    # Implementation...
```

## 🧪 Testing

### Running Tests

```bash
# Run all tests
pytest test_benchmark.py -v

# Run specific test class
pytest test_benchmark.py::TestDataQuality -v

# Run with coverage
pytest test_benchmark.py --cov=. --cov-report=html
```

### Writing Tests

- **Test coverage**: Aim for >80% coverage
- **Test names**: Use descriptive names (e.g., `test_calculate_weighted_completeness_with_empty_weights`)
- **Test structure**: Follow Arrange-Act-Assert pattern
- **Edge cases**: Test boundary conditions and error cases

### Example Test

```python
def test_calculate_weighted_completeness_pandas():
    """Test completeness calculation for Pandas."""
    df = pd.DataFrame({
        'Transaction ID': ['TX1', 'TX2', None],
        'Supplier ID': ['SUP1', 'SUP2', 'SUP3']
    })
    weights = {'Transaction ID': 0.5, 'Supplier ID': 0.5}
    result = calculate_weighted_completeness(df, weights)
    assert 0.0 <= result <= 1.0
    assert result > 0.0  # Should have some completeness
```

## 📚 Documentation

### Code Documentation

- **Module docstrings**: Describe the module's purpose
- **Function docstrings**: Use Google or NumPy style
- **Class docstrings**: Explain the class purpose and usage
- **Inline comments**: Explain complex logic or non-obvious decisions

### README Updates

When adding features, update:
- **Quick Start** section if installation changes
- **Project Structure** if new files are added
- **Technical Details** if architecture changes
- **Examples** if new functionality is added

## 🔍 Code Review Process

1. **Automated checks**: CI will run tests and linting
2. **Review feedback**: Address all reviewer comments
3. **Discussion**: Engage in constructive dialogue
4. **Iteration**: Make requested changes promptly

## 🚀 Pull Request Guidelines

### PR Title

Use clear, descriptive titles:
- ✅ `Add support for custom CSV schemas`
- ❌ `Updates`

### PR Description

Include:
- **What** changes were made
- **Why** the changes were needed
- **How** to test the changes
- **Screenshots** or examples (if applicable)

### Before Submitting

- [ ] All tests pass
- [ ] Code follows style guidelines
- [ ] Documentation is updated
- [ ] No debug code or print statements
- [ ] Commit messages are clear

## 🏗️ Project Structure

Understanding the architecture helps with contributions:

```
benchmark_config.py      # Configuration constants
benchmark_runner.py      # Benchmark execution (classes)
data_quality.py          # Data quality validation
report_generator.py     # Report generation
rigorous_benchmark_v3_final.py  # Main entry point
test_benchmark.py        # Unit tests
```

## 🐛 Debugging Tips

### Common Issues

1. **Import errors**: Check Python path and virtual environment
2. **Polars initialization**: May take 10-30 seconds (normal)
3. **Memory issues**: Ensure sufficient RAM (8GB+)
4. **CPU compatibility**: Use `polars[rtcompat]` for older CPUs

### Debug Mode

For debugging, you can add temporary print statements, but remember to remove them before submitting:

```python
# Temporary debug (remove before PR)
if __debug__:
    print(f"Debug: {variable}")
```

## 📋 Checklist for Contributors

- [ ] Code follows PEP 8 style
- [ ] Type hints added where appropriate
- [ ] Docstrings added to all functions/classes
- [ ] Tests added for new functionality
- [ ] All existing tests pass
- [ ] README updated (if needed)
- [ ] No debug code or print statements
- [ ] Commit messages are descriptive
- [ ] PR description is complete

## 💡 Ideas for Contributions

- Additional benchmark scenarios
- Performance optimizations
- Enhanced error handling
- More comprehensive tests
- Documentation improvements
- CI/CD pipeline setup
- Docker containerization
- Additional output formats (JSON, HTML)

## 📞 Questions?

If you have questions about contributing:

1. Check existing issues and discussions
2. Review the code and documentation
3. Open a discussion issue for clarification

Thank you for contributing! 🎉

