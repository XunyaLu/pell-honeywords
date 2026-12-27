from pathlib import Path
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from decimal import Decimal, ROUND_HALF_UP
import numpy as np
from verify import read, verify

TARGET = Path(__file__).resolve().parents[1] / 'generated'

def readable_color(rgba):
    import numpy as np
    rgb=np.array(rgba[:3])
    lin=np.where(rgb<=.04045,rgb/12.92,((rgb+.055)/1.055)**2.4)
    lum=float(lin@np.array([.2126,.7152,.0722]))
    return 'white' if 1.05/(lum+.05)>(lum+.05)/.05 else '#111111'

def heatmap(r, values, target, methods, columns):
    import numpy as np
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.colors import Normalize
    plt.rcParams.update({'font.family':'sans-serif', 'font.sans-serif':['Arial','Liberation Sans','DejaVu Sans'],'font.size':7.2,
        'axes.labelsize':7.5, 'axes.titlesize':7.4,
        'xtick.labelsize':6.5,'ytick.labelsize':6.5,
        'axes.linewidth':.6,'pdf.fonttype':42,'ps.fonttype':42,
        'savefig.facecolor':'white'})
    data=np.asarray(values)/100.0
    dense=True
    fig=plt.figure(figsize=(3.52,2.60 if dense else 1.95))
    ax=fig.add_axes([.265,.17 if dense else .21,.635,.74 if dense else .67])
    cax=fig.add_axes([.918,.17 if dense else .21,.020,.74 if dense else .67])
    cmap=plt.get_cmap('Blues' if r==1 else 'Oranges')
    norm=Normalize(0,1)
    mesh=ax.pcolormesh(np.arange(len(columns)+1),np.arange(len(methods)+1),
        np.ma.masked_invalid(data),cmap=cmap,norm=norm,
        edgecolors='white',linewidth=.35,rasterized=False)
    ax.set(xlim=(0,len(columns)),ylim=(len(methods),0))
    ax.set_xticks(np.arange(len(columns))+.5,columns,fontsize=6.0 if dense else 7.0)
    ax.set_yticks(np.arange(len(methods))+.5,methods,fontsize=6.8)
    ax.tick_params(length=0,pad=3)
    for y,row in enumerate(data):
        for x,v in enumerate(row):
            ax.text(x+.5,y+.5,f'{values[y][x]:.1f}' if np.isfinite(v) else 'N/A',
                ha='center',va='center',fontsize=6.45 if values[y][x]>=99.95 else 7.0,fontweight='bold',
                color=readable_color(cmap(norm(v))) if np.isfinite(v) else '#555555')
    for spine in ax.spines.values(): spine.set_visible(False)
    ax.set_xlabel('Attacker',labelpad=3)
    cb=fig.colorbar(mesh,cax=cax,ticks=[0,.5,1])
    cb.ax.set_yticklabels(['0','50','100'])
    cb.ax.tick_params(labelsize=6,length=2,pad=2)
    fig.text(.58,.96,f'Top-{r}',ha='center',va='center',fontsize=8.5,fontweight='bold')
    fig.savefig(target, dpi=350, facecolor='white')
    plt.close(fig)


PANELS = [
    ("Issued-PTH", "#2166ac"), ("Issued-PTH-Cap", "#7b3294"),
    ("Matched-List", "#25a265"), ("PCFG-Def", "#b88710"),
    ("Combo-Def", "#0c98a8"), ("List-Def-Shift", "#8c564b"),
    ("Markov-Def", "#666666"), ("PTH-hex", "#e7761f"), ("Tweak", "#d73027")
]
ALPHAS = tuple(range(1, 11))



def thresholds(series):
    plt.rcParams.update({
        "font.family":"sans-serif", "font.sans-serif":["Arial", "Liberation Sans", "DejaVu Sans"],
        "font.size":8, "text.color":"#19212a", "axes.edgecolor":"#333941",
        "axes.linewidth":.62, "axes.titlesize":8.8, "axes.titleweight":"bold",
        "xtick.labelsize":7.3, "ytick.labelsize":7.5, "xtick.color":"#26303a",
        "ytick.color":"#26303a", "mathtext.fontset":"stixsans",
        "pdf.fonttype":42, "ps.fonttype":42, "savefig.facecolor":"white"
    })
    fig, axes = plt.subplots(3, 3, figsize=(7.12, 4.85), sharex=True, sharey=True)
    fig.subplots_adjust(left=.084, right=.986, bottom=.147, top=.943, hspace=.64, wspace=.18)
    fpp = dict(marker="o", ms=3.5, lw=1.6, markeredgewidth=.35, markeredgecolor="white",
               solid_capstyle="round")
    fnp = dict(marker="s", ms=3.0, lw=1.6, linestyle="-", solid_capstyle="round",
               markerfacecolor="white", markeredgewidth=.95, markeredgecolor="auto")
    for i, (ax, (name, color, rows)) in enumerate(zip(axes.flat, series, strict=True)):
        ax.set_axisbelow(True)
        ax.set_xlim(.68,10.32)
        ax.set_ylim(-5,105)
        ax.set_xticks(ALPHAS)
        ax.set_yticks([0,25,50,75,100])
        ax.grid(axis="y", color="#d9e1e7", linewidth=.52)
        ax.tick_params(length=2.4, width=.6, pad=2.2, labelbottom=True)
        ax.spines[["right","top"]].set_visible(False)
        ax.set_title(f"({chr(97+i)}) {name}", loc="left", pad=4.3)
        ax.plot(ALPHAS, [float(r["FPP_pct"]) for r in rows], color=color, **fpp)
        ax.plot(ALPHAS, [float(r["FNP_max_pct"]) for r in rows], color=color, **fnp)
    fig.supylabel("Probability (%)", x=.007, y=.545, fontsize=9)
    fig.supxlabel(r"Alarm threshold $\alpha$", y=.061, fontsize=9)
    handles = [Line2D([], [], color=PANELS[0][1], label="FPP", **fpp),
               Line2D([], [], color=PANELS[0][1], label="FNP", **fnp)]
    fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(.52,.002),
               frameon=False, ncol=2, handlelength=2.9, columnspacing=2.5,
               handletextpad=.6, fontsize=8.3, borderaxespad=.2)
    for ext in (".pdf", ".png"):
        fig.savefig(TARGET / ("fig4_alarm_threshold" + ext), dpi=360)
    plt.close(fig)



def costs():
    stem = TARGET / 'fig5_generation_cost'
    scale_rows = read('fig5a_scaling')
    matches = {r['scheme']: r for r in read('fig5b_comparison')}
    ks = [int(row["k"]) for row in scale_rows]
    if ks != [4, 10, 20, 50]:
        raise ValueError("Unexpected candidate counts in the scaling run")
    methods = ["Issued-PTH", "Issued-PTH-Cap"]
    colors = ["#2166ac", "#7b3294"]
    metrics = ["mean_us", "p50_us", "p95_us"]
    plt.rcParams.update({
        "font.family": "sans-serif", "font.sans-serif": ["Arial", "DejaVu Sans"],
        "font.size": 8, "text.color": "#19212a", "axes.edgecolor": "#333941",
        "axes.linewidth": .62, "axes.titlesize": 8.8, "axes.titleweight": "bold",
        "axes.labelsize": 8.4, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5,
        "mathtext.fontset": "stixsans", "pdf.fonttype": 42, "savefig.facecolor": "white",
    })
    fig, (left, right) = plt.subplots(1, 2, figsize=(7.12, 2.54))
    fig.subplots_adjust(left=.064, right=.99, bottom=.19, top=.874, wspace=.28)
    for ax in (left, right):
        ax.spines[["top", "right"]].set_visible(False)
        ax.grid(axis="y", color="#d9e1e7", linewidth=.52)
        ax.set_axisbelow(True)
        ax.tick_params(length=2.5, pad=2, width=.6)
        ax.set_ylabel("Time per account (ms)")
    left.set_title("(a) Effect of candidate count", loc="left", pad=6)
    left.plot(ks, [float(r["mean_us"])/1000 for r in scale_rows], "o-",
              color=colors[0], lw=1.55, ms=4, label="Mean")
    left.plot(ks, [float(r["p95_us"])/1000 for r in scale_rows], "s--",
              color="#545c67", lw=1.35, ms=3.5, markerfacecolor="white", label="P95")
    left.set(xticks=ks, xlim=(1.5, 52.5), ylim=(0, 4.24), yticks=range(5),
             xlabel=r"Candidate count $k$")
    right.set_title(r"(b) Generation time at $k=20$", loc="left", pad=6)
    x = np.arange(len(metrics))
    for i, name in enumerate(methods):
        ms = [Decimal(matches[name][key])/1000 for key in metrics]
        labels = [str(v.quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)) for v in ms]
        bars = right.bar(x + (i-.5)*.377, [float(v) for v in ms], width=.337,
                         color=colors[i], label=name)
        right.bar_label(bars, labels=labels, padding=2.7, fontsize=7.1, fontweight="bold")
    right.set(xticks=x, xticklabels=["Mean", "P50", "P95"], ylim=(0, 2.32),
              yticks=np.arange(0, 2.1, .5), xlim=(-.55, 2.55))
    for ax in (left, right):
        ax.legend(frameon=False, loc="upper left", fontsize=7.5, handlelength=2,
                  labelspacing=.35, handletextpad=.6)
    stem.parent.mkdir(parents=True, exist_ok=True)
    for ext in [".pdf", ".png"]:
        fig.savefig(stem.with_suffix(ext), dpi=360)
    plt.close(fig)
    print("Mean time reduction: %.2f%%" % (100 * (1 - float(matches[methods[1]]["mean_us"])
                                                  / float(matches[methods[0]]["mean_us"]))))


def main():
    verify()
    TARGET.mkdir(exist_ok=True)
    for i in (1, 2):
        stem = f'fig3{"ab"[i-1]}_top{i}'
        rows = read(stem + '_percent')
        methods = [r['Generator'] for r in rows]
        keys = list(rows[0])[1:]
        columns = [{'Feature-BEST':'FB','Markov':'MK'}.get(k,k) for k in keys]
        # Recover exact pooled percentages from six-decimal exports (3,000 trials).
        values = [[round(float(r[k])*30)/3000*100 for k in keys] for r in rows]
        heatmap(i, values, TARGET / (stem+'.pdf'), methods, columns)
    table = read('fig4_threshold_percent')
    series = []
    for method, color in PANELS:
        records = sorted([r for r in table if r['Generator'] == method],
                         key=lambda r: int(r['alpha']))
        assert tuple(int(r['alpha']) for r in records) == ALPHAS
        series.append((method,color,records))
    plt.rcdefaults()
    thresholds(series)
    plt.rcdefaults()
    costs()
    print('Wrote plots to', TARGET)

if __name__ == '__main__':
    main()
