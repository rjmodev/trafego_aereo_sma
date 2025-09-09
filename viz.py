"""
Visualização opcional usando matplotlib. Se matplotlib não estiver disponível,
salva as métricas e trajetórias em CSV para posterior análise.
"""

import csv
import os


def try_plot_trajectories(histories: dict, out_path: str = 'trajectories.png'):
    try:
        import matplotlib.pyplot as plt
        from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
        fig = plt.figure()
        ax = fig.add_subplot(111, projection='3d')
        handles, labels = ax.get_legend_handles_labels()
        for aid, hist in histories.items():
            if not hist:
                continue
            xs = [p[0] for p in hist]
            ys = [p[1] for p in hist]
            zs = [p[2] for p in hist]
            ax.plot(xs, ys, zs, label=aid)
            ax.scatter([xs[0]], [ys[0]], [zs[0]], marker='o')
            ax.scatter([xs[-1]], [ys[-1]], [zs[-1]], marker='x')
        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        ax.set_zlabel('Z')
        if handles:
            ax.legend()
        plt.title('Trajetórias dos Agentes')
        plt.savefig(out_path)
        plt.close()
        print(f"Saved plot to {out_path}")
        return True
    except Exception as e:
        print("matplotlib unavailable or plotting failed:", e)
        return False


def save_histories_csv(histories: dict, csv_path: str = 'histories.csv'):
    rows = []
    for aid, hist in histories.items():
        for step, p in enumerate(hist):
            rows.append((aid, p[0], p[1], p[2], step))
    os.makedirs(os.path.dirname(csv_path) or '.', exist_ok=True)
    with open(csv_path, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['agent','x','y','z','step'])
        writer.writerows(rows)
    print(f"Saved histories CSV to {csv_path}")


def save_metrics_csv(metrics: dict, csv_path: str = 'metrics.csv'):
    os.makedirs(os.path.dirname(csv_path) or '.', exist_ok=True)
    with open(csv_path, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['metric','value'])
        for k, v in metrics.items():
            writer.writerow([k, v])
    print(f"Saved metrics CSV to {csv_path}")
