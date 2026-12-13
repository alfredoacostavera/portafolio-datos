from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as dates

base = Path(__file__).resolve().parent
d = pd.read_csv(base/'pronostico.csv',index_col=0,parse_dates=True)
fig, ax = plt.subplots(figsize=(10,3.7))
ax.plot(d.real, color='#07665f',lw=2,label="Viajes registrados")
ax.plot(d.bosque,color='#dc6236',ls='--',lw=1.6,label="Pronóstico a un día")
ax.annotate("29 de octubre, 22 viajes", (pd.Timestamp("2012-10-29"),22),
            xytext=(36,13),textcoords="offset points",arrowprops={"arrowstyle":"->"})
ax.set_ylim(-400,9200)
ax.set_title("Demanda diaria de bicicletas en Washington, 2012",loc="left",weight="bold")
ax.spines[['right','top','left']].set_visible(False)
ax.xaxis.set_major_formatter(dates.DateFormatter('%d/%m'))
ax.grid(axis="y",alpha=.2)
ax.legend(frameon=False,ncol=2,loc='upper right')
fig.tight_layout()
fig.savefig(base/"demanda.png",dpi=140)
