import subprocess
import tempfile
import os
import time
import random
import heapq

EXAMPLES_DIR = "/home/hatch/workspace/makefun/kits-20261211/mst-blitz/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa-kit/examples"

def naive_prim_mst(n, edges):
    # Build adjacency list
    adj = [[] for _ in range(n)]
    for u, v, w in edges:
        if u != v:
            adj[u].append((w, v))
            adj[v].append((w, u))

    if n == 1:
        return 0

    visited = [False] * n
    min_heap = [(0, 0)] # (weight, node)
    total_weight = 0
    edges_count = 0

    while min_heap and edges_count < n:
        w, u = heapq.heappop(min_heap)
        if visited[u]:
            continue
        visited[u] = True
        total_weight += w
        edges_count += 1
        for nw, nv in adj[u]:
            if not visited[nv]:
                heapq.heappush(min_heap, (nw, nv))

    # Check if all vertices visited
    if sum(visited) < n:
        return -1
    return total_weight

def run_main_with_io(input_str):
    with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.in') as fin:
        fin.write(input_str)
        fin_name = fin.name
    with tempfile.NamedTemporaryFile(mode='r', delete=False, suffix='.out') as fout:
        fout_name = fout.name

    try:
        start_t = time.perf_counter()
        res = subprocess.run(['python3', 'main.py', fin_name, fout_name], capture_output=True, text=True, timeout=10)
        elapsed = time.perf_counter() - start_t

        if res.returncode != 0:
            raise RuntimeError(f"main.py failed with code {res.returncode}: {res.stderr}")

        with open(fout_name, 'r') as f:
            output_str = f.read().strip()
        return output_str, elapsed
    finally:
        os.unlink(fin_name)
        os.unlink(fout_name)

def test_public_examples():
    print("=== Testing Public Examples ===")
    input_dir = os.path.join(EXAMPLES_DIR, "input")
    ref_dir = os.path.join(EXAMPLES_DIR, "reference")
    
    in_files = sorted(os.listdir(input_dir))
    passed = 0
    total = 0

    for fname in in_files:
        if not fname.endswith('.in'):
            continue
        total += 1
        base = fname[:-3]
        in_path = os.path.join(input_dir, fname)
        ref_path = os.path.join(ref_dir, base + '.out')

        with open(in_path, 'r') as f:
            in_data = f.read()
        with open(ref_path, 'r') as f:
            ref_data = f.read().strip()

        out_data, elapsed = run_main_with_io(in_data)
        
        status = "PASS" if out_data == ref_data else "FAIL"
        if status == "PASS":
            passed += 1
        print(f"[{status}] {fname} -> output: {out_data}, expected: {ref_data} (time: {elapsed:.4f}s)")
        assert out_data == ref_data, f"Mismatch on {fname}: got {out_data}, expected {ref_data}"

    print(f"Public examples passed: {passed}/{total}\n")

def test_random_graphs():
    print("=== Testing Random Graphs vs Naive Prim ===")
    test_cases = [
        # (n, m, description)
        (10, 20, "Small graph with loops and parallel edges"),
        (50, 200, "Medium graph with zero weights"),
        (100, 500, "Graph with huge weights near 2^62"),
        (30, 10, "Disconnected graph"),
        (1, 0, "Single vertex"),
    ]

    for idx, (n, m, desc) in enumerate(test_cases):
        edges = []
        for _ in range(m):
            u = random.randint(0, n - 1)
            v = random.randint(0, n - 1)
            if idx == 2:
                w = random.randint(2**60, 2**62 - 1)
            elif idx == 1:
                w = random.choice([0, random.randint(1, 100)])
            else:
                w = random.randint(0, 1000)
            edges.append((u, v, w))
        
        # Add some self loops and duplicate edges
        if n > 1 and m > 0:
            edges.append((edges[0][0], edges[0][1], edges[0][1])) # self loop
            edges.append(edges[0]) # duplicate

        input_lines = [f"{n} {len(edges)}"]
        for u, v, w in edges:
            input_lines.append(f"{u} {v} {w}")
        input_str = "\n".join(input_lines) + "\n"

        expected = naive_prim_mst(n, edges)
        actual_str, elapsed = run_main_with_io(input_str)
        actual = int(actual_str)

        assert actual == expected, f"Random test {idx} ({desc}) failed: got {actual}, expected {expected}"
        print(f"[PASS] Random test {idx} ({desc}): n={n}, m={len(edges)}, ans={actual} (time: {elapsed:.4f}s)")

    print("All random tests passed!\n")

def test_large_graph():
    print("=== Testing Large Graph (n=50000, m=100000) ===")
    n = 50000
    m = 100000
    lines = [f"{n} {m}"]
    # Build a spanning tree first to ensure connectedness
    for i in range(1, n):
        parent_node = random.randint(0, i - 1)
        w = random.randint(0, 2**62 - 1)
        lines.append(f"{parent_node} {i} {w}")
    # Add remaining random edges
    for _ in range(n - 1, m):
        u = random.randint(0, n - 1)
        v = random.randint(0, n - 1)
        w = random.randint(0, 2**62 - 1)
        lines.append(f"{u} {v} {w}")

    input_str = "\n".join(lines) + "\n"
    
    start_t = time.perf_counter()
    actual_str, elapsed = run_main_with_io(input_str)
    total_time = time.perf_counter() - start_t

    print(f"[PASS] Large graph processed successfully! Answer length: {len(actual_str)} digits. Time: {elapsed:.4f}s (subprocess total: {total_time:.4f}s)")

if __name__ == '__main__':
    random.seed(42)
    test_public_examples()
    test_random_graphs()
    test_large_graph()
