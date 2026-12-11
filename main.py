import os

os.umask(0o022)


def main():
    in_dir = os.environ.get("INPUT_DIR", "/input")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    name = sorted(os.listdir(in_dir))[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        total = 0
    elif m < n - 1:
        total = -1
    else:
        edges = [
            (w << 32) | (u << 16) | v
            for w, u, v in zip(nums[4::3], nums[2::3], nums[3::3])
            if u != v
        ]
        edges.sort()
        p = [-1] * n
        total = 0
        taken = 0
        need = n - 1
        for e in edges:
            w = e >> 32
            uv = e & 4294967295
            u = uv >> 16
            v = uv & 65535
            a = u
            while p[a] >= 0:
                g = p[p[a]]
                if g >= 0:
                    p[a] = g
                a = p[a]
            b = v
            while p[b] >= 0:
                g = p[p[b]]
                if g >= 0:
                    p[b] = g
                b = p[b]
            if a != b:
                if p[a] > p[b]:
                    a, b = b, a
                p[a] += p[b]
                p[b] = a
                total += w
                taken += 1
                if taken == need:
                    break
        if taken != need:
            total = -1
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(str(total) + "\n")


main()
