import os
import sys

def main():
    in_path = None
    out_path = None
    try:
        if os.path.isdir('/input'):
            entries = os.listdir('/input')
            for e in entries:
                if e.endswith('.in'):
                    in_path = os.path.join('/input', e)
                    base = e[:-3]
                    out_path = os.path.join('/output', base + '.out')
                    break
    except Exception:
        pass

    if in_path is None:
        if len(sys.argv) >= 3:
            in_path = sys.argv[1]
            out_path = sys.argv[2]
        else:
            in_path = 0
            out_path = 1

    if in_path == 0:
        data = sys.stdin.buffer.read()
    else:
        with open(in_path, 'rb') as f:
            data = f.read()

    if not data:
        return

    nums = list(map(int, data.split()))
    if not nums:
        return

    n = nums[0]
    m = nums[1]

    if out_path == 1:
        out_write = sys.stdout.write
    else:
        f_out = open(out_path, 'w')
        out_write = f_out.write

    if n == 1:
        out_write('0\n')
        if out_path != 1:
            f_out.close()
        return

    edges = [(w << 32) | (u << 16) | v for i in range(2, len(nums), 3) if (u := nums[i]) != (v := nums[i+1]) and (w := nums[i+2]) >= 0]
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    total_weight = 0
    edges_used = 0
    target_edges = n - 1

    for e in edges:
        w = e >> 32
        u = (e >> 16) & 65535
        v = e & 65535

        rx = u
        while rx != parent[rx]:
            parent[rx] = parent[parent[rx]]
            rx = parent[rx]

        ry = v
        while ry != parent[ry]:
            parent[ry] = parent[parent[ry]]
            ry = parent[ry]

        if rx != ry:
            if size[rx] < size[ry]:
                rx, ry = ry, rx
            parent[ry] = rx
            size[rx] += size[ry]
            
            total_weight += w
            edges_used += 1
            if edges_used == target_edges:
                break

    if edges_used < target_edges:
        ans = -1
    else:
        ans = total_weight

    out_write(str(ans) + '\n')
    if out_path != 1:
        f_out.close()

if __name__ == '__main__':
    main()
