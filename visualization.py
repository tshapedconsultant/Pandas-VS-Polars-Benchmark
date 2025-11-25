"""Visualization utilities for benchmark results."""
from typing import List, Tuple
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path


def plot_performance_distribution(
    pandas_times: List[float],
    polars_times: List[float],
    output_file: str = "benchmark_performance_distribution.png"
) -> None:
    """
    Generate visualization showing performance distribution and CV comparison.
    
    Args:
        pandas_times: List of Pandas execution times
        polars_times: List of Polars execution times
        output_file: Output filename for the plot
    """
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Pandas vs Polars Performance Benchmark Analysis', fontsize=16, fontweight='bold')
    
    # Calculate statistics
    pandas_mean = np.mean(pandas_times)
    pandas_std = np.std(pandas_times)
    pandas_cv = (pandas_std / pandas_mean) * 100
    
    polars_mean = np.mean(polars_times)
    polars_std = np.std(polars_times)
    polars_cv = (polars_std / polars_mean) * 100
    
    speedup = pandas_mean / polars_mean
    
    # Plot 1: Distribution comparison
    ax1 = axes[0, 0]
    ax1.hist(pandas_times, bins=15, alpha=0.7, label=f'Pandas (CV: {pandas_cv:.1f}%)', color='#1f77b4')
    ax1.hist(polars_times, bins=15, alpha=0.7, label=f'Polars (CV: {polars_cv:.1f}%)', color='#ff7f0e')
    ax1.axvline(pandas_mean, color='#1f77b4', linestyle='--', linewidth=2, label=f'Pandas Mean: {pandas_mean:.4f}s')
    ax1.axvline(polars_mean, color='#ff7f0e', linestyle='--', linewidth=2, label=f'Polars Mean: {polars_mean:.4f}s')
    ax1.set_xlabel('Execution Time (seconds)', fontsize=11)
    ax1.set_ylabel('Frequency', fontsize=11)
    ax1.set_title('Performance Distribution (20 Runs)', fontsize=12, fontweight='bold')
    ax1.legend(fontsize=9)
    ax1.grid(True, alpha=0.3)
    
    # Plot 2: Box plot comparison
    ax2 = axes[0, 1]
    box_data = [pandas_times, polars_times]
    bp = ax2.boxplot(box_data, labels=['Pandas', 'Polars'], patch_artist=True)
    bp['boxes'][0].set_facecolor('#1f77b4')
    bp['boxes'][1].set_facecolor('#ff7f0e')
    ax2.set_ylabel('Execution Time (seconds)', fontsize=11)
    ax2.set_title('Performance Variability (Box Plot)', fontsize=12, fontweight='bold')
    ax2.grid(True, alpha=0.3, axis='y')
    
    # Plot 3: CV comparison
    ax3 = axes[1, 0]
    libraries = ['Pandas', 'Polars']
    cv_values = [pandas_cv, polars_cv]
    colors = ['#1f77b4', '#ff7f0e']
    bars = ax3.bar(libraries, cv_values, color=colors, alpha=0.7, edgecolor='black', linewidth=1.5)
    ax3.set_ylabel('Coefficient of Variation (%)', fontsize=11)
    ax3.set_title('Reliability Assessment (Lower is Better)', fontsize=12, fontweight='bold')
    ax3.grid(True, alpha=0.3, axis='y')
    
    # Add value labels on bars
    for bar, cv in zip(bars, cv_values):
        height = bar.get_height()
        ax3.text(bar.get_x() + bar.get_width()/2., height,
                f'{cv:.1f}%',
                ha='center', va='bottom', fontsize=11, fontweight='bold')
    
    # Add threshold line
    ax3.axhline(y=5, color='green', linestyle='--', linewidth=1, alpha=0.5, label='Excellent (5%)')
    ax3.axhline(y=10, color='orange', linestyle='--', linewidth=1, alpha=0.5, label='Good (10%)')
    ax3.legend(fontsize=9)
    
    # Plot 4: Speedup and summary
    ax4 = axes[1, 1]
    ax4.axis('off')
    
    summary_text = f"""
    BENCHMARK SUMMARY
    
    Performance Improvement: {speedup:.1f}x faster
    
    Pandas Results:
    • Mean Time: {pandas_mean:.4f}s
    • Std Dev: {pandas_std:.4f}s
    • CV: {pandas_cv:.1f}%
    • Status: {'Excellent' if pandas_cv < 5 else 'Good' if pandas_cv < 10 else 'Needs Monitoring'}
    
    Polars Results:
    • Mean Time: {polars_mean:.4f}s
    • Std Dev: {polars_std:.4f}s
    • CV: {polars_cv:.1f}%
    • Status: {'Excellent' if polars_cv < 5 else 'Good' if polars_cv < 10 else 'Needs Monitoring'}
    
    Variance Ratio: {polars_cv/pandas_cv:.1f}x higher in Polars
    
    Recommendation:
    {'Deploy with monitoring' if polars_cv > 10 else 'Production ready'}
    """
    
    ax4.text(0.1, 0.5, summary_text, fontsize=10, family='monospace',
            verticalalignment='center', bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    plt.tight_layout()
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"✅ Saved performance visualization: {output_file}")
    plt.close()


def plot_timeseries_performance(
    pandas_times: List[float],
    polars_times: List[float],
    output_file: str = "benchmark_timeseries.png"
) -> None:
    """
    Generate timeseries plot showing performance across runs.
    
    Args:
        pandas_times: List of Pandas execution times
        polars_times: List of Polars execution times
        output_file: Output filename for the plot
    """
    fig, ax = plt.subplots(figsize=(12, 6))
    
    runs = list(range(1, len(pandas_times) + 1))
    
    ax.plot(runs, pandas_times, 'o-', label='Pandas', color='#1f77b4', linewidth=2, markersize=6)
    ax.plot(runs, polars_times, 's-', label='Polars', color='#ff7f0e', linewidth=2, markersize=6)
    
    # Add mean lines
    pandas_mean = np.mean(pandas_times)
    polars_mean = np.mean(polars_times)
    ax.axhline(pandas_mean, color='#1f77b4', linestyle='--', alpha=0.7, label=f'Pandas Mean: {pandas_mean:.4f}s')
    ax.axhline(polars_mean, color='#ff7f0e', linestyle='--', alpha=0.7, label=f'Polars Mean: {polars_mean:.4f}s')
    
    ax.set_xlabel('Run Number', fontsize=12)
    ax.set_ylabel('Execution Time (seconds)', fontsize=12)
    ax.set_title('Performance Across 20 Runs (Timeseries)', fontsize=14, fontweight='bold')
    ax.legend(fontsize=10)
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"✅ Saved timeseries visualization: {output_file}")
    plt.close()

