# 🚀 JourneyBench

**Find your PC's REAL bottleneck using Amdahl's Law.**

<p align="center">
  <a href="https://youtube.com/shorts/2zunGYbtBi0?si=nWdDuYbbGOyRmYp1">
    <img src="https://img.shields.io/badge/YouTube-Watch_the_Demo-red?style=for-the-badge&logo=youtube&logoColor=white" alt="YouTube Video" />
  </a>
  <img src="https://img.shields.io/badge/Python-3.6+-blue?style=for-the-badge&logo=python&logoColor=white" alt="Python Version" />
  <img src="https://img.shields.io/badge/OS-Windows%20%7C%20Linux%20%7C%20macOS-brightgreen?style=for-the-badge" alt="OS Support" />
  <img src="https://img.shields.io/badge/License-MIT-orange?style=for-the-badge" alt="License" />
</p>

---

Most benchmarking utilities measure raw hardware performance in absolute isolation—they stress your CPU, GPU, or memory bus to their theoretical maximums. However, in real-world application architectures, execution speed is dictated not by your fastest component, but by how fluidly your hardware layers **interoperate**.

**JourneyBench** is a zero-dependency, ultra-lightweight, cross-platform hardware benchmarking script. It stresses your multi-core CPU, RAM cache, and local storage I/O, evaluates micro-latency cross-talk (Synchronization Overhead), and uses **Amdahl's Law** to mathematically penalize your system based on its heaviest hardware constraint.

---

## 📋 Table of Contents

- [📺 See It In Action](#-see-it-in-action)
- [⚡ Quick Start (Run Instantly)](#-quick-start-run-instantly)
- [🧠 How It Works Under the Hood](#-how-it-works-under-the-hood)
- [🖥️ Example Terminal Output](#example-terminal-output)
- [🏆 The Community Challenge](#-the-community-challenge)
- [📄 License](#-license)

---

## 📺 See It In Action

Want to see how this architecture breakdown applies to a real computer? I made a fast-paced 60-second execution breakdown detailing the script's calculations and testing my own setup:

👉 **[Watch the YouTube Short & Architecture Breakdown Here](https://youtube.com/shorts/2zunGYbtBi0?si=nWdDuYbbGOyRmYp1)**

---

## ⚡ Quick Start (Run Instantly)

You do not need to clone this repository, install external package managers, or set up environments. JourneyBench runs as a native Python one-liner directly over secure streams.

> ⚠️ This command downloads and executes the latest JourneyBench version directly from the official source.

### 🪟 Windows (Open CMD)

```bash
python -c "import urllib.request; exec(urllib.request.urlopen('https://gist.githubusercontent.com/dawn-journey-into-code/55c2de03d834d409d95caa1e77437385/raw/959f8e18a69ca78ac062dd1926f2d240bff62b32/gistfile1.txt').read())"
```

### 🐧 🍏 Linux / macOS (Open Terminal)

```bash
python3 -c "import urllib.request; exec(urllib.request.urlopen('https://gist.githubusercontent.com/dawn-journey-into-code/55c2de03d834d409d95caa1e77437385/raw/959f8e18a69ca78ac062dd1926f2d240bff62b32/gistfile1.txt').read())"
```

---

## 🧠 How It Works Under the Hood

JourneyBench utilizes strict algorithmic micro-benchmarks to evaluate raw throughput constraints:

### 1. Parallel CPU Load Scaling

Inspects structural architecture using `os.cpu_count()` and scales mathematical load across all logical processor cores to score parallel performance capacity.

### 2. Volatile RAM Cache Caching

Allocates memory matrix byte-arrays and executes dense memory slice operations (`data[:]`) to simulate lightning-fast RAM read/write cycles.

### 3. Storage Bound I/O Bandwidth

Pipes randomized uncompressible cryptographic binary strings (`os.urandom`) into a local temporary sector block, evaluating continuous read/write hard disk constraints before cleanly tearing down.

### 4. Microarchitectural Sync Latency

Loops an atomic thread execution block to determine motherboard latency overhead and OS thread-scheduling delays.

### 5. Amdahl's Balancing Formula

Compares your lowest component performance against the machine's arithmetic average. The larger the disparity, the higher the applied penalty percentage—simulating how threads block in a real runtime ecosystem.

---

## Example Terminal Output

When executed successfully, JourneyBench drops a beautifully structured diagnostics block straight to your terminal window:

```text
=======================================================
   JourneyBench - System Performance Test
=======================================================

Running hardware diagnostics... Please wait...

Your Hardware Results:
[+] CPU (6 Cores) Score: 1,378.20
[+] RAM (Memory) Score: 745.00
[+] Disk (Storage) Score: 1,117.26
[-] Sync Overhead (Latency): 0.0150

-------------------------------------------------------
⚠️ AMDAHL'S LAW WARNING: Your system bottleneck is the RAM (Memory)!
This component limits your PC and reduces your score by 31.0%
-------------------------------------------------------

🏆 FINAL WEIGHTED PC SCORE: 148,670.50

=======================================================
```

---

## 🏆 The Community Challenge

My development build running an Intel Core i5 processor scored a final weighted rating of **148,670.50**, revealing a strict memory bottleneck.

Can your development machine yield a more balanced hardware score?

1. Run the script.
2. Capture your terminal metrics summary.
3. Drop your score and specs right into the comments section of the official **YouTube Short Video**.

---

## 📄 License

This architecture project is open-source software licensed under the MIT License.

*Developed with 🛠️ by **DAWN** | Journey Into Code*
