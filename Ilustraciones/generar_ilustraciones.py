"""Figuras originales del libro. Ejecutar con Python, NumPy, SciPy y Matplotlib.

Genera PDF vectorial, PNG de 300 ppp y un manifiesto para insertar las figuras.
Los ejemplos numéricos son simulados o reproducen los ejemplos del texto.
"""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch
from scipy.stats import norm, f, binom, rankdata

ROOT = Path(__file__).resolve().parent
BLUE, ORANGE, TEAL, GRAY = '#1e467d', '#aa5318', '#22766d', '#555555'
plt.rcParams.update({'font.family':'DejaVu Sans', 'font.size':10.5,
 'axes.titlesize':11, 'axes.labelsize':10, 'xtick.labelsize':9,
 'ytick.labelsize':9, 'legend.fontsize':9, 'axes.spines.top':False,
 'axes.spines.right':False, 'axes.titleweight':'bold',
 'axes.labelcolor':'#252525', 'text.color':'#252525',
 'pdf.fonttype':42, 'ps.fonttype':42, 'savefig.facecolor':'white'})
MANIFEST=[]

def panels(rows=1, cols=1, height=3.0):
 return plt.subplots(rows,cols,figsize=(6.5,height),layout='constrained',squeeze=False)

def save(fig, name, chapter, before, caption):
 fig.savefig(ROOT/(name+'.pdf'),bbox_inches='tight',pad_inches=.08)
 fig.savefig(ROOT/(name+'.png'),dpi=300,bbox_inches='tight',pad_inches=.08)
 plt.close(fig)
 MANIFEST.append(dict(name=name,chapter=chapter,before=before,caption=caption,
                      label='fig:'+name,origin='Elaboración propia; datos simulados cuando corresponde.'))

def title(ax, text): ax.set_title(text,loc='left',pad=10)
def grid(ax): ax.grid(axis='y',alpha=.18); ax.set_axisbelow(True)
def blank(ax): ax.set(xlim=(0,1),ylim=(0,1)); ax.axis('off')
def box(ax,x,y,w,h,text,color=BLUE,fontsize=10):
 ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.012,rounding_size=0.015',
                 fc='white',ec=color,lw=1.3))
 ax.text(x+w/2,y+h/2,text,ha='center',va='center',fontsize=fontsize,color=color)
def arrow(ax,start,end,color=GRAY):
 ax.annotate('',xy=end,xytext=start,arrowprops=dict(arrowstyle='->',color=color,lw=1.4))

def main():
 # Población y muestra: pertenencia concreta y dos direcciones de razonamiento.
 fig, aa=panels(height=3.3); ax=aa[0,0]; blank(ax)
 box(ax,.02,.22,.42,.6,'',BLUE)
 coords=[(.07+.072*j,.33+.1*i) for i in range(4) for j in range(5)]
 selected={1,7,12,19}
 for k,(x,y) in enumerate(coords):
  ax.plot(x,y,'o',ms=8,mfc=ORANGE if k in selected else '#d8e1ed',mec=BLUE)
 ax.text(.23,.76,'Población: N = 20',ha='center',weight='bold')
 box(ax,.66,.37,.31,.35,'',ORANGE)
 for k,x in enumerate([.70,.77,.84,.91]): ax.plot(x,.49,'o',ms=8,color=ORANGE)
 ax.text(.815,.64,'Muestra: n = 4',ha='center',weight='bold')
 arrow(ax,(.45,.64),(.65,.64)); ax.text(.55,.72,'Selección',ha='center',fontsize=9)
 arrow(ax,(.65,.4),(.45,.4)); ax.text(.55,.31,'Inferencia',ha='center',fontsize=9)
 ax.text(.5,.08,'Cada punto representa una unidad de observación.',ha='center')
 save(fig,'01-poblacion-muestra',1,'Asociación y explicación.',
  r'Población y muestra en un ejemplo simulado. Los cuatro puntos destacados pertenecen al conjunto de veinte unidades. Seleccionar una parte permite describirla; inferir sobre el conjunto requiere justificar cómo se eligió y qué supuestos se utilizan.')

 fig,aa=panels(height=4.0); ax=aa[0,0]; blank(ax); ax.set_xlim(-.025,1.025)
 box(ax,.32,.85,.36,.1,'¿Qué expresa el dato?')
 box(ax,.02,.60,.43,.14,'Una categoría\nVariable cualitativa')
 box(ax,.55,.60,.43,.14,'Una cantidad\nVariable cuantitativa')
 arrow(ax,(.40,.84),(.24,.75)); arrow(ax,(.60,.84),(.76,.75))
 box(ax,.01,.28,.22,.22,'Nominal\nSin orden\nMunicipio',fontsize=9.5)
 box(ax,.26,.28,.22,.22,'Ordinal\nCon orden\nBajo, medio, alto',fontsize=9.5)
 box(ax,.52,.28,.22,.22,'Discreta\nConteos\nPersonas por hogar',fontsize=9.5)
 box(ax,.77,.28,.22,.22,'Continua\nMediciones\nTiempo de traslado',fontsize=9.5)
 for st,en in [((.15,.60),(.12,.51)),((.34,.60),(.37,.51)),((.67,.60),(.63,.51)),((.85,.60),(.88,.51))]: arrow(ax,st,en)
 ax.text(.5,.15,'Otra distinción: ¿qué significa el cero?',ha='center',weight='bold')
 ax.text(.5,.035,'Intervalo: cero convencional (año del calendario).\nRazón: ausencia de cantidad (duración).',ha='center',va='bottom')
 save(fig,'02-tipos-medicion',2,'Del concepto a una regla de registro.',
  r'Clasificar requiere interpretar el significado del dato. Discreta o continua describe los valores posibles; intervalo o razón describe las propiedades de la escala. Son distinciones diferentes: un código numérico de municipio sigue siendo una categoría nominal.')

 fig,aa=panels(1,2,3.0)
 for ax,vals,lab,ttl in [(aa[0,0],[2,5,3],'Frecuencia absoluta','Conteos por nivel'),(aa[0,1],[20,70,100],'Porcentaje acumulado','Hasta cada nivel')]:
  bars=ax.bar(['Bajo','Medio','Alto'],vals,color=BLUE,width=.6)
  ax.set_ylabel(lab); ax.set_ylim(0,max(vals)*1.23); grid(ax); title(ax,ttl)
  ax.bar_label(bars,padding=3,fmt='%g' if max(vals)<10 else '%g%%')
 save(fig,'03-frecuencias',3,'Agrupar cantidades en intervalos.',
  r'Diez respuestas simuladas: 2 bajas, 5 medias y 3 altas. Hasta el nivel medio se acumulan $2+5=7$ respuestas, es decir, $7/10=70\%$. La acumulación tiene sentido porque los niveles están ordenados.')

 fig,aa=panels(1,2,2.8)
 for ax,v,t,y in [(aa[0,0],[12,18],'Comparación de conteos','Casos con acceso'),(aa[0,1],[60,30],'Porcentajes dentro\nde cada grupo','Porcentaje con acceso')]:
  bars=ax.bar(['A (20 casos)','B (60 casos)'],v,color=[BLUE,TEAL],width=.55)
  ax.bar_label(bars,padding=3,fmt='%g' if max(v)<20 else '%g%%'); ax.set_ylim(0,22 if max(v)<20 else 100);ax.set_ylabel(y);title(ax,t);grid(ax)
 save(fig,'03-denominadores',3,'Tasas y periodos.',
  r'Los mismos datos simulados responden a preguntas distintas. El grupo B tiene más casos con acceso, pero A tiene mayor proporción: $12/20=60\%$, frente a $18/60=30\%$. Los tamaños de grupo determinan los denominadores.')

 fig,aa=panels(2,2,5.0)
 ax=aa[0,0]; ax.bar(['Bajo','Medio','Alto'],[2,5,3],color=BLUE); ax.set_ylim(0,6);ax.set_ylabel('Frecuencia');title(ax,'Barras: categorías');grid(ax)
 ax=aa[0,1];ax.plot([2020,2021,2023],[30,35,40],'o-',color=TEAL);ax.set_xticks([2020,2021,2022,2023]);ax.set_ylim(0,50);ax.set_ylabel('Porcentaje');title(ax,'Líneas: paso del tiempo');grid(ax)
 ax=aa[1,0];ax.bar([0,10],[2,1.5],width=[10,20],align='edge',color=['#d8e1ed','#e2b998'],edgecolor=BLUE)
 ax.text(5,1,'20 casos',ha='center',fontsize=9);ax.text(20,.75,'30 casos',ha='center',fontsize=9)
 ax.set(xlim=(0,30),ylim=(0,2.5),xticks=[0,10,30],xlabel='Tiempo (minutos)',ylabel='Casos por minuto');title(ax,'Histograma: el área cuenta')
 ax=aa[1,1];x=np.array([10,15,20,25,30,35]);y=np.array([13,17,14,24,27,25]);ax.scatter(x,y,color=BLUE)
 ax.set(xlabel='Tiempo de traslado (min)',ylabel='Gasto de traslado (pesos)');title(ax,'Dispersión: pares de datos');grid(ax)
 save(fig,'04-elegir-grafica',4,'END',
  r'Ejemplos simulados de cuatro gráficas. En la serie temporal no hay observación en 2022: el segmento solo une los años registrados. En el histograma, la segunda clase tiene el doble de amplitud; sus áreas son $10(2)=20$ y $20(1.5)=30$. Cada punto de la dispersión corresponde a una misma unidad medida en dos variables.')

 fig,aa=panels(2,1,3.5)
 for ax,vals,ttl in [(aa[0,0],[10,12,14,16,18],'Tiempos: 10, 12, 14, 16, 18'),(aa[1,0],[10,12,14,16,48],'Se sustituye 18 por 48')]:
  ax.scatter(vals,np.zeros(5),color=BLUE,s=45,zorder=3)
  ax.axvline(np.mean(vals),color=ORANGE,label=f'Media = {np.mean(vals):g}',lw=2)
  ax.axvline(np.median(vals),color=TEAL,ls='--',label=f'Mediana = {np.median(vals):g}',lw=2)
  ax.set(xlim=(5,52),ylim=(-.2,.4),yticks=[],xlabel='Tiempo de traslado (minutos)');title(ax,ttl);ax.legend(loc='upper right',ncols=2)
 save(fig,'05-media-mediana',5,'Frecuencias y pesos.',
  r'La escala horizontal es la misma en ambas filas. Al cambiar un solo tiempo, la media pasa de 14 a 20 minutos, mientras la mediana permanece en 14. El valor extremo modifica el total repartido sin cambiar la posición central de esta lista.')

 fig,aa=panels(1,2,3.1)
 ax=aa[0,0];title(ax,'Igual media,\ndistinta dispersión')
 ax.scatter([10,10,10],[.87,1,1.13],s=45,color=BLUE);ax.scatter([0,10,20],[0,0,0],s=45,color=TEAL)
 ax.axvline(10,color=GRAY,ls='--');ax.set(xlim=(-2,22),ylim=(-.4,1.7),yticks=[0,1],yticklabels=['0, 10, 20','10, 10, 10'],xlabel='Valor observado')
 ax.text(10,1.42,'Media = 10',ha='center',fontsize=9)
 ax=aa[0,1];title(ax,'Desviaciones respecto\na la media')
 ax.axhline(0,color=GRAY,lw=.8);bars=ax.bar(['2','4','6'],[-2,0,2],color=[BLUE,GRAY,TEAL]);ax.set(ylim=(-3.5,3.5),xlabel='Valor observado',ylabel=r'Desviación $x_i-\bar{x}$')
 for k,v in enumerate([-2,0,2]): ax.text(k,v+(.2 if v>=0 else -.5),f'{v:+g}' if v else '0',ha='center')
 ax.text(1,2.8,r'$s^2=(4+0+4)/2=4$',ha='center',fontsize=10)
 save(fig,'06-dispersion',6,'Posición y mitad central.',
  r'A la izquierda, cada punto es una observación; los tres valores iguales se separan verticalmente solo para distinguirlos. A la derecha, los datos $2,4,6$ tienen media 4: sus desviaciones suman cero, pero sus cuadrados suman 8. La desviación estándar muestral es $s=2$.')

 fig,aa=panels(height=2.7);ax=aa[0,0]
 ax.bxp([dict(med=8,q1=4,q3=12,whislo=2,whishi=14,fliers=[])],positions=[.45],orientation='horizontal',widths=.25,patch_artist=True,boxprops=dict(facecolor='#d8e1ed',edgecolor=BLUE),medianprops=dict(color=ORANGE,lw=2))
 ax.scatter([2,4,6,8,10,12,14],[-.05]*7,color=BLUE,s=25)
 for pos,text in [(4,r'$Q_1=4$'),(8,'Mediana = 8'),(12,r'$Q_3=12$')]: ax.text(pos,.72,text,ha='center')
 ax.annotate('',xy=(12,1),xytext=(4,1),arrowprops=dict(arrowstyle='<->',color=BLUE));ax.text(8,1.08,'RIC = 12 - 4 = 8',ha='center')
 ax.set(xlim=(0,16),ylim=(-.3,1.4),yticks=[],xticks=range(0,17,2),xlabel='Valor observado')
 save(fig,'06-caja-cuartiles',6,'Comparar dispersiones relativas.',
  r'Caja y datos originales para $2,4,6,8,10,12,14$. Se excluye la mediana global al obtener las medianas de las mitades: $Q_1=4$ y $Q_3=12$. La caja representa el tramo central; los bigotes llegan a los extremos observados admitidos por la regla de $1.5RIC$.')

 fig,aa=panels(height=3.1);ax=aa[0,0];x=np.linspace(10,90,600);y=norm.pdf(x,50,10)
 ax.plot(x,y,color=BLUE);mask=(x>=40)&(x<=60);ax.fill_between(x,y,where=mask,color='#aec8e3')
 ax.text(50,.014,'Área = 0.6827\n68.27 %',ha='center');ax.set(xlabel='Valor x',ylabel='Densidad',xticks=[20,30,40,50,60,70,80],ylim=(0,.046))
 top=ax.secondary_xaxis('top',functions=(lambda x:(x-50)/10,lambda z:50+10*z));top.set_xlabel(r'Puntuación estándar: $z=(x-50)/10$');top.set_xticks([-3,-2,-1,0,1,2,3])
 save(fig,'07-normal-estandarizacion',7,'Encontrar un corte.',
  r'Modelo normal con $\mu=50$ y $\sigma=10$. El intervalo de 40 a 60 corresponde a $-1\le z\le1$. La probabilidad se representa mediante el área sombreada; la altura de la curva en un punto es una densidad, no la probabilidad de ese punto.')

 fig,aa=panels(height=3.2);ax=aa[0,0];blank(ax)
 ax.add_patch(Rectangle((.03,.1),.94,.8,fill=False,ec=GRAY))
 ax.add_patch(Circle((.4,.5),.27,fc=BLUE,alpha=.16,ec=BLUE));ax.add_patch(Circle((.63,.5),.27,fc=ORANGE,alpha=.16,ec=ORANGE))
 ax.text(.27,.5,'Solo A\n12',ha='center',va='center');ax.text(.515,.5,'Ambos\n8',ha='center',va='center');ax.text(.77,.5,'Solo B\n7',ha='center',va='center')
 ax.text(.11,.2,'Ninguno: 23',fontsize=10);ax.text(.08,.84,'50 unidades equiprobables',fontsize=10)
 ax.text(.5,.02,'Unión: 12 + 8 + 7 = 27 unidades',ha='center')
 save(fig,'08-eventos',8,'Contar combinaciones.',
  r'En la lista de 50 unidades, $A$ incluye 20 y $B$ incluye 15; ocho pertenecen a ambos. Al condicionar por $B$, el denominador pasa a 15 y $\Prob(A\mid B)=8/15$. Las regiones son esquemáticas: sus áreas dibujadas no representan las frecuencias.')

 fig,aa=panels(height=3.7);ax=aa[0,0];blank(ax)
 points=[(.07,.5),(.38,.76),(.38,.24),(.70,.89),(.70,.62),(.70,.37),(.70,.1)]
 for start,end,label in [(0,1,'0.4'),(0,2,'0.6'),(1,3,'0.6'),(1,4,'0.4'),(2,5,'0.2'),(2,6,'0.8')]:
  a,b=points[start],points[end];arrow(ax,a,b);ax.text((a[0]+b[0])/2,(a[1]+b[1])/2+.045,label,ha='center',fontsize=10,bbox=dict(fc='white',ec='none',pad=.8))
 for k,lab in [(1,'B'),(2,r'$B^c$'),(3,'A'),(4,r'$A^c$'),(5,'A'),(6,r'$A^c$')]: ax.text(points[k][0],points[k][1],lab,ha='center',va='center',bbox=dict(fc='white',ec='none',pad=3))
 for y,lab in [(.89,'0.4 × 0.6 = 0.24'),(.62,'0.4 × 0.4 = 0.16'),(.37,'0.6 × 0.2 = 0.12'),(.1,'0.6 × 0.8 = 0.48')]: ax.text(.79,y,lab,ha='left',va='center',fontsize=9)
 ax.set_xlim(0,1.15)
 save(fig,'08-arbol-bayes',8,'Repeticiones y valor esperado.',
  r'Árbol del ejemplo de probabilidad total. Se multiplican las probabilidades de cada camino. Los dos caminos que terminan en $A$ suman $0.24+0.12=0.36$; entre ellos, la parte que pasa por $B$ es $0.24/0.36=2/3$. Cada bifurcación tiene probabilidades que suman uno.')

 fig,aa=panels(height=2.6);ax=aa[0,0];k=np.arange(4);prob=binom.pmf(k,3,.2);bars=ax.bar(k,prob,color=BLUE,width=.55)
 ax.bar_label(bars,fmt='%.3f',padding=3);ax.set(xlabel='Número de éxitos k en tres ensayos',ylabel='Probabilidad',xticks=k,ylim=(0,.62));grid(ax)
 save(fig,'08-binomial',8,'END',
  r'Distribución binomial con tres ensayos independientes y probabilidad de éxito $p=0.2$. La suma de las cuatro probabilidades es 1. El valor esperado es $0.6$: describe un promedio entre repeticiones, aunque cada conteo observado sea entero.')

 fig,aa=panels(1,2,3.4)
 for ax,kind in [(aa[0,0],'Estratificado'),(aa[0,1],'Por conglomerados')]:
  ax.set(xlim=(-.5,4.5),ylim=(-.8,4),xticks=[],yticks=[]);ax.axis('off');title(ax,kind)
  for j in range(3):
   ax.add_patch(Rectangle((-.2,j-.22),4.4,.62,ec=GRAY,fc='#f5f5f5'))
   for i in range(5):
    sel=(i in [j,(j+2)%5]) if kind=='Estratificado' else j==1
    ax.plot(i,j+.1,'o',ms=8,mfc=ORANGE if sel else 'white',mec=BLUE)
  ax.text(2,3.2,'Se eligen unidades\nde cada estrato.' if kind=='Estratificado' else 'Se elige un grupo completo\nen este diseño de una etapa.',ha='center',va='center',fontsize=10)
  ax.text(2,-.65,'Cada fila es un estrato.' if kind=='Estratificado' else 'Cada fila es un conglomerado.',ha='center',fontsize=9)
 save(fig,'09-disenos-muestreo',9,'Cómo cambia un estadístico entre muestras.',
  r'Dos procedimientos distintos, representados de manera esquemática. En el muestreo estratificado se toma una muestra de cada estrato; en el ejemplo por conglomerados se selecciona uno de los grupos y se observan todas sus unidades. Los puntos rellenos identifican unidades seleccionadas.')

 fig,aa=panels(1,2,3.0);x=np.linspace(4,76,700)
 ax=aa[0,0];ax.plot(x,norm.pdf(x,40,12),color=BLUE);title(ax,'Valores individuales');ax.set(xlabel='Valor observado',ylabel='Densidad',xlim=(4,76));ax.text(40,.013,r'$\mu=40$'+'\n'+r'$\sigma=12$',ha='center')
 ax=aa[0,1]
 for n,col,ls in [(9,ORANGE,'--'),(36,TEAL,'-')]: ax.plot(x,norm.pdf(x,40,12/np.sqrt(n)),color=col,ls=ls,label=f'n = {n}; SE = {12/np.sqrt(n):g}')
 title(ax,'Medias entre muestras');ax.set(xlabel='Media muestral',ylabel='Densidad',xlim=(4,76));ax.legend(loc='upper right');
 save(fig,'09-error-estandar',9,'Límite central y población finita.',
  r'En un modelo normal con media 40 y desviación 12, los individuos siguen teniendo la misma dispersión. Las medias de muestras independientes de tamaño 9 y 36 tienen errores estándar 4 y 2. Los ejes horizontales coinciden; los verticales tienen escalas diferentes para hacer legibles las densidades.')

 fig,aa=panels(height=3.7);ax=aa[0,0];rng=np.random.default_rng(610);means=rng.normal(40,1,20);low=means-1.96;high=means+1.96
 for i,(lo,hi,m) in enumerate(zip(low,high,means),1):
  covers=lo<=40<=hi;ax.plot([lo,hi],[i,i],color=BLUE if covers else ORANGE,ls='-' if covers else '--',lw=1.5);ax.plot(m,i,'o' if covers else 'x',ms=3.5,color=BLUE if covers else ORANGE)
 ax.axvline(40,color=GRAY,ls=':');ax.set(xlabel='Media e intervalo de confianza',ylabel='Muestra simulada',yticks=[1,5,10,15,20],ylim=(0,21));title(ax,'El parámetro es fijo; los intervalos cambian')
 save(fig,'10-intervalos-confianza',10,'Cuando la desviación se estima.',
  r'Veinte medias simuladas de muestras normales independientes con $n=100$, $\mu=40$ y $\sigma=10$. Cada intervalo es $\bar x\pm1.96$. La recta marca el parámetro fijo; los trazos discontinuos identifican intervalos que no lo cubren. La cobertura del 95\% es una propiedad del procedimiento a largo plazo, no una cuota exacta en cada conjunto de veinte muestras.')

 fig,aa=panels(height=3.0);ax=aa[0,0];x=np.linspace(-4,4,1000);y=norm.pdf(x);ax.plot(x,y,color=BLUE)
 ax.fill_between(x,y,where=np.abs(x)>=2,color='#d9a476',hatch='///',edgecolor=ORANGE)
 ax.axvline(2,color=ORANGE,ls='--');ax.axvline(-2,color=ORANGE,ls='--');ax.text(0,.20,'Área de las dos colas\nValor p ≈ 0.0455',ha='center')
 ax.set(xlabel='Estadístico z bajo la hipótesis nula',ylabel='Densidad',xticks=[-4,-2,0,2,4],ylim=(0,.43))
 save(fig,'11-valor-p',11,'Errores y potencia.',
  r'Prueba bilateral con $z=2$. El valor p suma el área a la derecha de 2 y a la izquierda de $-2$ bajo la distribución de referencia. Describe resultados al menos tan extremos bajo $H_0$; no representa la probabilidad de que $H_0$ sea verdadera.')

 fig,aa=panels(1,2,3.0);x=np.linspace(-4,6,1000)
 for ax,mu,col,ttl in [(aa[0,0],0,BLUE,'Si la hipótesis nula\nes cierta'),(aa[0,1],2,TEAL,'Bajo la alternativa\nde media 2')]:
  y=norm.pdf(x,mu);ax.plot(x,y,color=col);ax.fill_between(x,y,where=x>1.645,color=col,alpha=.22,hatch='///');ax.axvline(1.645,color=ORANGE,ls='--')
  ax.set(xlim=(-4,6),ylim=(0,.45),xlabel='Estadístico z',ylabel='Densidad',xticks=[-2,0,2,4]);title(ax,ttl)
  ax.text(mu,.15,('α ≈ 0.05' if mu==0 else 'Potencia ≈ 0.639\nβ ≈ 0.361'),ha='center',fontsize=9)
 save(fig,'11-potencia',11,'Una proporción frente a una referencia.',
  r'Prueba unilateral que rechaza para $z>1.645$. La región de rechazo permanece fija. Su probabilidad es aproximadamente 0.05 bajo la nula y 0.639 bajo la alternativa normal de media 2 y desviación 1. En la segunda gráfica, el área no sombreada es la probabilidad de error de tipo II para esa alternativa.')

 fig,aa=panels(1,2,3.1);ax=aa[0,0]
 before=np.array([10,12,15]);after=np.array([11,15,17]);colors=[BLUE,ORANGE,TEAL]
 for i,(a,b) in enumerate(zip(before,after)): ax.plot([0,1],[a,b],'o-',color=colors[i],label=f'Unidad {i+1}')
 ax.set(xticks=[0,1],xticklabels=['Antes','Después'],xlim=(-.25,1.25),ylim=(8,19),ylabel='Medición');ax.legend();title(ax,'Se conserva cada par')
 ax=aa[0,1];bars=ax.bar(['1','2','3'],after-before,color=colors);ax.bar_label(bars,padding=3);ax.axhline(2,color=GRAY,ls='--');ax.set(ylim=(0,4.5),xlabel='Unidad',ylabel='Después menos antes');ax.text(1,3.9,'Media de diferencias = 2',ha='center',fontsize=9);title(ax,'Se analizan las diferencias')
 save(fig,'12-pares',12,'Más de dos grupos: ANOVA.',
  r'Las líneas unen las dos mediciones de cada unidad, no personas distintas. Las diferencias son $1,3,2$, con media 2. La prueba pareada trabaja con esa nueva lista y con su desviación estándar; el orden de la resta determina el signo.')

 fig,aa=panels(height=3.3);ax=aa[0,0]
 for j,vals in enumerate([[2,3,4],[4,5,6],[6,7,8]]):
  ax.scatter([j-.08,j,j+.08],vals,color=BLUE,s=40);ax.plot([j-.24,j+.24],[np.mean(vals)]*2,color=ORANGE,lw=2.5)
  ax.annotate('',xy=(j+.3,np.mean(vals)),xytext=(j+.3,5),arrowprops=dict(arrowstyle='<->',color=TEAL))
 ax.axhline(5,color=GRAY,ls='--',label='Media general = 5');ax.set(xticks=[0,1,2],xticklabels=['Grupo A','Grupo B','Grupo C'],ylabel='Valor observado',ylim=(1,9));ax.legend(loc='upper left')
 ax.text(1,.08,'Segmentos naranjas: medias de grupo (3, 5 y 7).',transform=ax.transAxes,ha='right',fontsize=9)
 save(fig,'12-anova',12,'Reproducir una salida.',
  r'Datos simulados: A contiene $2,3,4$; B, $4,5,6$; C, $6,7,8$. ANOVA compara la separación de las medias de grupo respecto a la media general con la variación de los datos alrededor de sus propias medias. Las flechas muestran separaciones entre centros, no efectos causales.')

 fig,aa=panels(height=3.1);ax=aa[0,0];x=np.linspace(.001,7,1500);y=f.pdf(x,9,9);lo,hi=f.ppf([.025,.975],9,9)
 ax.plot(x,y,color=BLUE);ax.fill_between(x,y,where=(x<lo)|(x>hi),color='#e2b998',hatch='///',edgecolor=ORANGE)
 ax.axvline(hi,color=ORANGE,ls='--');ax.axvline(4,color=TEAL,lw=1.5);ax.annotate('F observado = 4',xy=(4,f.pdf(4,9,9)),xytext=(3.2,.32),arrowprops=dict(arrowstyle='->',color=TEAL),fontsize=9)
 ax.text(4.7,.14,'Corte superior\n≈ 4.026',fontsize=9);ax.set(xlabel=r'Razón de varianzas $F=s_1^2/s_2^2$',ylabel='Densidad',xlim=(0,7))
 save(fig,'13-razon-varianzas',13,'Enumeración: contar categorías.',
  r'Distribución F con nueve grados de libertad en cada muestra, bajo independencia y normalidad. En una prueba bilateral al 5\%, los cortes son aproximadamente 0.248 y 4.026. Una razón observada de 4 aún queda dentro: comparar solo la razón con 1 no basta para decidir.')

 fig,aa=panels(1,2,3.0)
 for ax,data,ttl in [(aa[0,0],[[30,10],[20,40]],'Conteos observados'),(aa[0,1],[[20,20],[30,30]],'Esperados bajo\nindependencia')]:
  ax.imshow(data,cmap='Blues',vmin=0,vmax=50)
  for i in range(2):
   for j in range(2): ax.text(j,i,str(data[i][j]),ha='center',va='center',color='white' if data[i][j]>=30 else BLUE,fontsize=18)
  ax.set(xticks=[0,1],xticklabels=['Sí','No'],yticks=[0,1],yticklabels=['Grupo A','Grupo B']);title(ax,ttl)
 save(fig,'13-observados-esperados',13,'Signos y pares.',
  r'La tabla esperada conserva los totales marginales: 40 y 60 por fila, 50 y 50 por columna. Por ejemplo, $E_{11}=40(50)/100=20$. Las diferencias celda a celda alimentan el estadístico chi cuadrada. El color solo facilita la comparación; los números son los conteos.')

 fig,aa=panels(height=2.7);ax=aa[0,0]
 for x in range(1,7):
  ax.scatter(x,0,s=85,marker='o' if x<=3 else 's',color=BLUE if x<=3 else ORANGE)
  ax.text(x,.30,f'Rango {x}',ha='center',fontsize=9);ax.text(x,-.28,'A' if x<=3 else 'B',ha='center',weight='bold')
 ax.set(xlim=(.4,6.6),ylim=(-.6,.9),yticks=[],xticks=range(1,7),xlabel='Valores ordenados de las dos muestras')
 ax.text(3.5,.65,'Rangos de A: 1 + 2 + 3 = 6',ha='center')
 save(fig,'13-rangos',13,'Varios grupos: Kruskal--Wallis.',
  r'Ordenación conjunta de A: $1,2,3$ y B: $4,5,6$, sin empates. Para A, la suma de rangos es 6 y $U_1=6-3(4)/2=0$. La separación es completa, pero con solo tres datos por grupo el valor p bilateral exacto es 0.10.')

 fig,aa=panels(height=3.1);ax=aa[0,0];x=np.array([1,2,3]);y=np.array([2,3,5]);xx=np.linspace(.8,3.2,200)
 ax.plot(xx,1/3+1.5*xx,color=BLUE,label='Recta ajustada');ax.scatter(x,y,color=ORANGE,zorder=3,label='Observaciones')
 ax.plot([2,2],[3,10/3],color=TEAL,lw=3);ax.annotate('Residuo en x = 2:\n3 - 3.333 ≈ -0.333',xy=(2,3.15),xytext=(2.25,2),fontsize=9,arrowprops=dict(arrowstyle='->',color=TEAL))
 ax.set(xlabel='Variable x',ylabel='Variable y',xlim=(.7,3.4),ylim=(1,5.8));ax.legend(loc='upper left');grid(ax)
 save(fig,'13-regresion-residuo',13,'END',
  r'Para los tres pares simulados $(1,2),(2,3),(3,5)$, la recta de mínimos cuadrados es $\widehat y=1/3+1.5x$. El residuo se mide verticalmente desde la predicción hasta el dato. En $x=2$ es negativo porque la observación queda debajo de la recta. La pendiente describe asociación, no causalidad.')

 (ROOT/'manifest.json').write_text(json.dumps(MANIFEST,ensure_ascii=False,indent=2),encoding='utf-8')
 print(f'{len(MANIFEST)} figuras: PDF vectorial y PNG de 300 ppp; {len(set(m["chapter"] for m in MANIFEST))} secciones cubiertas.')

if __name__=='__main__': main()
