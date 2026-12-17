# plot.py - graphs and numbers for your runs.
# Use: python3 plot.py ~/drone_runs/run1.csv ~/drone_runs/run5.csv
import csv
import os
import sys
import matplotlib
matplotlib.use('Agg')                      # save to a file, no window needed
import matplotlib.pyplot as plt

BAND = 0.10                                # "settled" = within 10 % of the change

def load(path):
    t, sp, me = [], [], []
    with open(path) as f:
        for row in csv.DictReader(f):
            t.append(float(row['t']))
            sp.append(float(row['setpoint']))
            me.append(float(row['measured']))
    return t, sp, me

def steps(t, sp, me):
    """One result for each setpoint jump: overshoot %, rise time, settling time, steady error."""
    jumps = [i for i in range(1, len(sp)) if sp[i] != sp[i - 1]]
    results = []
    for n, a in enumerate(jumps):
        b = jumps[n + 1] if n + 1 < len(jumps) else len(sp)
        if b - a < 10:
            continue
        before = [me[i] for i in range(a) if t[i] >= t[a] - 0.5] or [me[a - 1]]
        initial = sum(before) / len(before)              # where it was before the jump
        tail = [me[i] for i in range(a, b) if t[i] >= t[b - 1] - 1.0]
        final = sum(tail) / len(tail)                    # where it stayed at the end
        if abs(final - initial) < 1e-6:
            continue
        ts = [x - t[a] for x in t[a:b]]
        frac = [(m - initial) / (final - initial) for m in me[a:b]]   # 0 = before, 1 = end value
        overshoot = max(0.0, (max(frac) - 1.0) * 100.0)
        t10 = next((ts[k] for k in range(len(frac)) if frac[k] >= 0.1), None)
        t90 = next((ts[k] for k in range(len(frac)) if frac[k] >= 0.9), None)
        rise = None if t10 is None or t90 is None else t90 - t10
        settle = next((ts[k] for k in range(len(frac))
                       if all(abs(v - 1.0) <= BAND for v in frac[k:])), None)
        steady = sp[a] - final                           # target minus where it stayed
        results.append((sp[a - 1], sp[a], overshoot, rise, settle, steady))
    return results

def fmt(x, unit='s'):
    return '-' if x is None else f'{x:.2f} {unit}'

fig, ax = plt.subplots(figsize=(11, 5))
for path in sys.argv[1:]:
    t, sp, me = load(path)
    name = os.path.basename(path).replace('.csv', '')
    jumps = [i for i in range(1, len(sp)) if sp[i] != sp[i - 1]]
    t0 = t[jumps[0]] if jumps else t[0]                 # line up all runs at the first jump
    ax.plot([x - t0 for x in t], me, label=name)
    for s in steps(t, sp, me):
        print(f'{name}: {s[0]:g} -> {s[1]:g} | overshoot {s[2]:.0f} % | rise {fmt(s[3])} | '
              f'settling {fmt(s[4])} | steady error {s[5]:.2f}')
ax.step([x - t0 for x in t], sp, 'k--', where='post', label='setpoint')
ax.set_xlabel('time from the first step (s)')
ax.set_ylabel('value (cm or degrees)')
ax.grid(True)
ax.legend()
plt.tight_layout()
plt.savefig('graph.png', dpi=150)
print('saved graph.png')
