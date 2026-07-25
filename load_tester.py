"""
Load Testing Framework for Investment Advisory AI Agent
========================================================

This script simulates concurrent users accessing the investment advisor
and measures performance metrics.
"""

import concurrent.futures
import time
import statistics
import sys
from typing import Dict, List, Tuple
from datetime import datetime
import random
import json

# Import the allocation calculation function
from investment_advisor import calculate_allocation


class LoadTestMetrics:
    """Collects and analyzes load testing metrics"""

    def __init__(self):
        self.response_times: List[float] = []
        self.errors: List[str] = []
        self.start_time = None
        self.end_time = None
        self.requests_completed = 0
        self.requests_failed = 0

    def add_response_time(self, time_seconds: float):
        """Record a successful response time"""
        self.response_times.append(time_seconds)
        self.requests_completed += 1

    def add_error(self, error: str):
        """Record an error"""
        self.errors.append(error)
        self.requests_failed += 1

    def get_percentile(self, percentile: float) -> float:
        """Calculate percentile of response times"""
        if not self.response_times:
            return 0
        sorted_times = sorted(self.response_times)
        index = int(len(sorted_times) * percentile / 100)
        return sorted_times[min(index, len(sorted_times) - 1)]

    def get_statistics(self) -> Dict:
        """Generate statistics report"""
        if not self.response_times:
            return {
                "total_requests": self.requests_completed + self.requests_failed,
                "successful_requests": self.requests_completed,
                "failed_requests": self.requests_failed,
                "error_rate": 100.0 if self.requests_completed + self.requests_failed > 0 else 0,
                "success_rate": 0,
                "avg_response_time": 0,
                "min_response_time": 0,
                "max_response_time": 0,
                "p50": 0,
                "p95": 0,
                "p99": 0,
                "std_dev": 0,
                "throughput": 0
            }

        total_requests = self.requests_completed + self.requests_failed
        success_rate = (self.requests_completed / total_requests * 100) if total_requests > 0 else 0
        error_rate = 100 - success_rate

        duration = (self.end_time - self.start_time) if (self.start_time and self.end_time) else 1
        throughput = self.requests_completed / duration if duration > 0 else 0

        return {
            "total_requests": total_requests,
            "successful_requests": self.requests_completed,
            "failed_requests": self.requests_failed,
            "error_rate": round(error_rate, 2),
            "success_rate": round(success_rate, 2),
            "avg_response_time": round(statistics.mean(self.response_times), 3),
            "min_response_time": round(min(self.response_times), 3),
            "max_response_time": round(max(self.response_times), 3),
            "p50": round(self.get_percentile(50), 3),
            "p95": round(self.get_percentile(95), 3),
            "p99": round(self.get_percentile(99), 3),
            "std_dev": round(statistics.stdev(self.response_times) if len(self.response_times) > 1 else 0, 3),
            "throughput": round(throughput, 2)
        }


def simulate_user_request() -> Tuple[float, bool]:
    """
    Simulate a user making a request to the app.
    Returns: (response_time_seconds, success_boolean)
    """
    try:
        # Generate random user profile
        age = random.randint(18, 65)
        income = random.randint(30000, 200000)
        savings = random.randint(5000, min(income, 50000))
        risk = random.choice(["Low", "Medium", "High"])
        goal = random.choice(["Short-term", "Medium-term", "Long-term"])

        # Measure calculation time
        start = time.perf_counter()

        allocation = calculate_allocation(age, income, savings, risk, goal)

        end = time.perf_counter()
        response_time = end - start

        # Add simulated network/rendering overhead (typically 300-500ms in Streamlit)
        simulated_overhead = random.uniform(0.3, 0.5)
        total_time = response_time + simulated_overhead

        return total_time, True

    except Exception as e:
        return 0, False


def run_load_test(
    num_concurrent_users: int,
    requests_per_user: int,
    test_duration_seconds: int = None,
    ramp_up_seconds: int = 0,
    test_name: str = "Load Test"
) -> Dict:
    """
    Run a load test scenario

    Args:
        num_concurrent_users: Number of concurrent users
        requests_per_user: Requests each user makes
        test_duration_seconds: Total test duration (if None, use requests_per_user)
        ramp_up_seconds: Time to ramp up to full load
        test_name: Name of the test

    Returns:
        Dictionary with test results
    """

    metrics = LoadTestMetrics()
    metrics.start_time = time.time()

    print(f"\n{'='*70}")
    print(f"🧪 Starting: {test_name}")
    print(f"{'='*70}")
    print(f"Concurrent Users: {num_concurrent_users}")
    print(f"Requests per User: {requests_per_user}")
    print(f"Ramp-up Time: {ramp_up_seconds}s")
    print(f"Start Time: {datetime.now().strftime('%H:%M:%S')}")
    print(f"{'-'*70}")

    # Calculate how many requests per ramp-up interval
    total_requests = num_concurrent_users * requests_per_user

    with concurrent.futures.ThreadPoolExecutor(max_workers=num_concurrent_users) as executor:
        futures = []

        # Submit all requests
        for user_id in range(num_concurrent_users):
            for req_num in range(requests_per_user):
                # Calculate delay for ramp-up effect
                if ramp_up_seconds > 0:
                    delay = (user_id / num_concurrent_users) * ramp_up_seconds
                else:
                    delay = 0

                future = executor.submit(simulate_user_request)
                futures.append((future, user_id, req_num, delay))

        # Process results
        completed = 0
        for future, user_id, req_num, delay in futures:
            try:
                response_time, success = future.result(timeout=10)

                if success:
                    metrics.add_response_time(response_time)
                    print(f"✓ User {user_id:3d} | Req {req_num:3d} | "
                          f"Response: {response_time*1000:6.1f}ms", end="\r")
                else:
                    metrics.add_error("Calculation failed")

            except concurrent.futures.TimeoutError:
                metrics.add_error("Request timeout")
            except Exception as e:
                metrics.add_error(str(e))

            completed += 1
            if completed % 50 == 0:
                print(f"Progress: {completed}/{total_requests} requests completed", end="\r")

    metrics.end_time = time.time()
    duration = metrics.end_time - metrics.start_time

    stats = metrics.get_statistics()

    print(f"\n{'-'*70}")
    print(f"✅ Test Completed: {test_name}")
    print(f"Duration: {duration:.1f} seconds")
    print(f"End Time: {datetime.now().strftime('%H:%M:%S')}")
    print(f"\n📊 RESULTS:")
    print(f"  Total Requests:        {stats['total_requests']}")
    print(f"  Successful:            {stats['successful_requests']} ({stats['success_rate']:.2f}%)")
    print(f"  Failed:                {stats['failed_requests']} ({stats['error_rate']:.2f}%)")
    print(f"  Throughput:            {stats['throughput']:.2f} req/sec")
    print(f"\n⏱️  RESPONSE TIMES:")
    print(f"  Average:               {stats['avg_response_time']:.3f}s ({stats['avg_response_time']*1000:.1f}ms)")
    print(f"  Min:                   {stats['min_response_time']:.3f}s ({stats['min_response_time']*1000:.1f}ms)")
    print(f"  Max:                   {stats['max_response_time']:.3f}s ({stats['max_response_time']*1000:.1f}ms)")
    print(f"  P50 (Median):          {stats['p50']:.3f}s ({stats['p50']*1000:.1f}ms)")
    print(f"  P95:                   {stats['p95']:.3f}s ({stats['p95']*1000:.1f}ms)")
    print(f"  P99:                   {stats['p99']:.3f}s ({stats['p99']*1000:.1f}ms)")
    print(f"  Std Dev:               {stats['std_dev']:.3f}s ({stats['std_dev']*1000:.1f}ms)")
    print(f"{'='*70}\n")

    return {
        "test_name": test_name,
        "timestamp": datetime.now().isoformat(),
        "duration": duration,
        "num_users": num_concurrent_users,
        "requests_per_user": requests_per_user,
        "stats": stats
    }


def run_all_scenarios() -> List[Dict]:
    """Run all load testing scenarios"""

    print("\n" + "="*70)
    print("🚀 INVESTMENT ADVISORY AI AGENT - LOAD TESTING SUITE")
    print("="*70)
    print(f"Start Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    results = []

    # Scenario 1: Normal Load
    print("\n\n📍 SCENARIO 1: Normal Load (50 concurrent users)")
    result1 = run_load_test(
        num_concurrent_users=50,
        requests_per_user=30,
        test_name="Normal Load (50 users, 30 req each)"
    )
    results.append(result1)
    time.sleep(2)  # Cool down between tests

    # Scenario 2: Peak Load
    print("\n📍 SCENARIO 2: Peak Load (200 concurrent users)")
    result2 = run_load_test(
        num_concurrent_users=200,
        requests_per_user=15,
        ramp_up_seconds=5,
        test_name="Peak Load (200 users, 15 req each)"
    )
    results.append(result2)
    time.sleep(2)  # Cool down between tests

    # Scenario 3: Stress Test
    print("\n📍 SCENARIO 3: Stress Test (500 concurrent users)")
    result3 = run_load_test(
        num_concurrent_users=500,
        requests_per_user=5,
        ramp_up_seconds=3,
        test_name="Stress Test (500 users, 5 req each)"
    )
    results.append(result3)

    return results


def save_results(results: List[Dict], filename: str = "load_test_results.json"):
    """Save test results to JSON file"""
    with open(filename, 'w') as f:
        json.dump(results, f, indent=2)
    print(f"✅ Results saved to: {filename}")


def print_comparison(results: List[Dict]):
    """Print comparison across all scenarios"""
    print("\n\n" + "="*70)
    print("📊 LOAD TEST COMPARISON")
    print("="*70)
    print(f"{'Scenario':<40} {'Avg Response':<15} {'P95':<15} {'Success %':<15}")
    print("-"*70)

    for result in results:
        stats = result['stats']
        print(f"{result['test_name']:<40} "
              f"{stats['avg_response_time']*1000:>6.1f}ms       "
              f"{stats['p95']*1000:>6.1f}ms       "
              f"{stats['success_rate']:>6.2f}%")

    print("="*70)


if __name__ == "__main__":
    try:
        # Run all scenarios
        results = run_all_scenarios()

        # Save results
        save_results(results, "/home/labuser/Capstone_2507/load_test_results.json")

        # Print comparison
        print_comparison(results)

        print(f"\n✅ Load testing completed successfully!")
        print(f"End Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

    except KeyboardInterrupt:
        print("\n\n⚠️  Load testing interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n\n❌ Error during load testing: {e}")
        sys.exit(1)
