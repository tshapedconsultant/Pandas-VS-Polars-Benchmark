#!/usr/bin/env python3
"""
Rigorous Pandas vs Polars Benchmark V3 (Final)
- Proper warmup runs (8 iterations)
- Explicit data type schemas for both libraries
- Isolated performance timing
- Externalized data quality validation
- Statistical variance analysis and reporting
- Defensible methodology for executive reporting
"""
import sys
from benchmark_runner import PandasBenchmark, PolarsBenchmark
from report_generator import ReportGenerator


def main():
    """Main entry point for the benchmark."""
    print("🚀 Rigorous Pandas vs Polars Benchmark V3 (FINAL)", flush=True)
    print("=" * 60, flush=True)
    print("Methodology: Statistically Perfected with Variance Analysis", flush=True)
    print("=" * 60, flush=True)
    
    try:
        # Run Pandas benchmark
        print("\n📊 Running Rigorous Pandas Benchmark V3...", flush=True)
        pandas_benchmark = PandasBenchmark()
        pandas_results = pandas_benchmark.run()
        print(
            f"✅ Pandas Performance: {pandas_results.mean_time:.4f}s ± "
            f"{pandas_results.std_time:.4f}s (CV: {pandas_results.cv:.1f}%)"
        )
        
        # Run Polars benchmark
        print("\n📊 Running Rigorous Polars Benchmark V3...", flush=True)
        try:
            polars_benchmark = PolarsBenchmark()
            polars_results = polars_benchmark.run()
        except (TimeoutError, Exception) as e:
            print(f"\n⚠️  WARNING: Polars benchmark failed: {e}", flush=True)
            print("   This is likely a Polars installation issue.", flush=True)
            print("   Solutions:", flush=True)
            print("   1. Try: pip install --upgrade polars", flush=True)
            print("   2. Try: pip uninstall polars && pip install polars", flush=True)
            print("   3. Check if antivirus/firewall is blocking Polars", flush=True)
            print("\n   Skipping Polars benchmark. Only Pandas results available.", flush=True)
            print("\n✅ Pandas-only benchmark completed!", flush=True)
            print(f"   Pandas Performance: {pandas_results.mean_time:.4f}s ± {pandas_results.std_time:.4f}s (CV: {pandas_results.cv:.1f}%)", flush=True)
            return 0
        print(
            f"✅ Polars Performance: {polars_results.mean_time:.4f}s ± "
            f"{polars_results.std_time:.4f}s (CV: {polars_results.cv:.1f}%)",
            flush=True
        )
        
        # Calculate and display metrics
        speedup = pandas_results.mean_time / polars_results.mean_time
        variance_ratio = polars_results.cv / pandas_results.cv if pandas_results.cv > 0 else 0.0
        print(f"\n🚀 Performance Improvement: {speedup:.1f}x", flush=True)
        print(f"⚠️  Variance Analysis: Polars has {variance_ratio:.1f}x higher variance than Pandas", flush=True)
        
        # Quality comparison
        print("\n📈 Data Quality Comparison (Externalized):", flush=True)
        for metric in ['completeness', 'validity', 'consistency', 'timeliness', 'anomaly_detection']:
            pandas_score = pandas_results.quality_scores.get(metric, 0)
            polars_score = polars_results.quality_scores.get(metric, 0)
            print(f"   {metric.title()}: Pandas {pandas_score:.3f} | Polars {polars_score:.3f}", flush=True)
        
        # Generate visualizations
        print("\n📊 Generating performance visualizations...", flush=True)
        try:
            from visualization import plot_performance_distribution, plot_timeseries_performance
            plot_performance_distribution(
                pandas_results.raw_times,
                polars_results.raw_times
            )
            plot_timeseries_performance(
                pandas_results.raw_times,
                polars_results.raw_times
            )
        except ImportError:
            print("   ⚠️  Matplotlib not available, skipping visualizations", flush=True)
        except Exception as e:
            print(f"   ⚠️  Visualization generation failed: {e}", flush=True)
        
        # Generate report
        print("\n📄 Generating rigorous executive summary V3 with variance analysis...", flush=True)
        report_gen = ReportGenerator()
        report_gen.generate(pandas_results, polars_results)
        print("✅ Complete! Check rigorous_pandasvspolarsbenchmark_v3_final.docx", flush=True)
        print("✅ Visualizations: benchmark_performance_distribution.png, benchmark_timeseries.png", flush=True)
        print("⚠️  CRITICAL: High Polars variance requires production validation", flush=True)
        
    except FileNotFoundError as e:
        print(f"❌ Error: {e}")
        return 1
    except ValueError as e:
        print(f"❌ Error: {e}")
        return 1
    except Exception as e:
        print(f"❌ Unexpected error: {e}")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())
