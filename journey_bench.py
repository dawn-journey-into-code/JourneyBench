import time
import os

def benchmark_cpu(duration=1.0):
    cores = os.cpu_count() or 1
    operations = 0
    start = time.time()
    
    while time.time() - start < duration:
        _ = [x * 2 for x in range(10000)]
        operations += 1
        
    base_score = operations / 10.0
    total_score = base_score * cores
    return total_score, cores

def benchmark_ram(duration=1.0):
    data = bytearray(1024 * 1024 * 10) 
    start = time.time()
    cycles = 0
    while time.time() - start < duration:
        _ = data[:] 
        cycles += 1
    return cycles * 2.5 

def benchmark_disk():
    filename = "test_hardware_benchmark.tmp"
    data = os.urandom(1024 * 1024 * 50) 
    start = time.time()
    with open(filename, "wb") as f:
        f.write(data)
    with open(filename, "rb") as f:
        _ = f.read()
    actual_time = time.time() - start
    os.remove(filename) 
    return 100 / actual_time

def benchmark_sync():
    start = time.time()
    for _ in range(1000000):
        pass 
    sync_time = time.time() - start
    return max(sync_time, 0.0001)

def run_full_benchmark():
    print("\n" + "="*55)
    print("   JourneyBench - System Performance Test   ")
    print("="*55 + "\n")
    print("Running hardware diagnostics... Please wait...\n")
    
    cpu_score, cores = benchmark_cpu()
    
    scores = {
        f"CPU ({cores} Cores)": cpu_score,
        "RAM (Memory)": benchmark_ram(),
        "Disk (Storage)": benchmark_disk()
    }
    sync_overhead = benchmark_sync()
    
    total_hardware_score = sum(scores.values())
    raw_score = total_hardware_score / sync_overhead
    
    weakest_component = min(scores, key=scores.get)
    weakest_score = scores[weakest_component]
    average_score = total_hardware_score / len(scores)
    
    bottleneck_factor = min(weakest_score / average_score, 1.0) 
    penalty_percentage = (1.0 - bottleneck_factor) * 100
    
    final_machine_score = raw_score * bottleneck_factor
    
    print("Your Hardware Results:")
    for component, score in scores.items():
        print(f"[+] {component} Score: {score:,.2f}")
    
    print(f"[-] Sync Overhead (Latency): {sync_overhead:.4f}")
    print("-" * 55)
    
    print(f"⚠️ AMDAHL'S LAW WARNING: Your system bottleneck is the {weakest_component}!")
    print(f"This component limits your PC and reduces your score by {penalty_percentage:.1f}%")
    print("-" * 55)
    
    print(f"🏆 FINAL WEIGHTED PC SCORE: {final_machine_score:,.2f}")
    print("="*55 + "\n")
    print("Drop your final score and PC specs in the comments below! 👇\n")

if __name__ == "__main__":
    run_full_benchmark()
