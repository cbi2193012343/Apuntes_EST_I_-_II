"""Auditoría de estructura, cobertura, referencias y resultados numéricos.

Ejecutar después de construir y compilar el libro.
"""
from pathlib import Path
from collections import Counter, defaultdict
import sys, re, json, math
import numpy as np
from scipy import stats
from catalogo import BOOK, ROOT, SOURCES, SLUGS

CHECKS=[]
def check(name,ok,detail=''):
 CHECKS.append({'check':name,'ok':bool(ok),'detail':str(detail)})
def near(name,actual,expected,tol=0.0001):
 check(name,abs(actual-expected)<=tol,f'{actual:.10g}; referencia editorial {expected}')

def main():
 import argparse
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--jobname',default='main',help='Nombre de salida usado por pdfLaTeX, sin extensión.')
 args=parser.parse_args()
 rows=json.loads((BOOK/'editorial/asignacion_ejercicios.json').read_text(encoding='utf-8'))
 check('260 identificadores únicos',len(rows)==len({r['id'] for r in rows})==260)
 counts=Counter(r['source'] for r in rows)
 check('18 obras; 14 o 15 ejercicios por obra',len(counts)==18 and set(counts.values())=={14,15},dict(counts))
 for role,level in [('R','guiado'),('P','baja'),('P','media'),('P','alta')]:
  ct=Counter(r['source'] for r in rows if r['role']==role and r['level']==level)
  check('Equilibrio '+level,len(ct)==18 and set(ct.values())<={3,4},dict(ct))
 maintext=(BOOK/'main.tex').read_text(encoding='utf-8')
 for c,slug in enumerate(SLUGS,1):
  cr=[r for r in rows if r['chapter']==c]
  check(f'{c:02}: 5 resueltos y 15 propuestos',Counter(r['role'] for r in cr)=={'R':5,'P':15})
  check(f'{c:02}: 5 por nivel',Counter(r['level'] for r in cr)=={'guiado':5,'baja':5,'media':5,'alta':5})
  chapter_path=f'Capitulos/{slug}/{slug}'
  check(f'{c:02}: capítulo incluido una vez',maintext.count(r'\input{'+chapter_path+'}')==1)
  chapter=(BOOK/(chapter_path+'.tex')).read_text(encoding='utf-8')
  check(f'{c:02}: título único',chapter.count(r'\chapter{')==1)
  parts=['00-herramientas-matematicas',slug] if c==1 else [slug]
  paths=[f'Teoria/{part}' for part in parts]
  paths += [f'Ejercicios Resueltos/{part}-resueltos' for part in parts]
  paths += [f'Ejercicios Propuestos/{part}-propuestos' for part in parts]
  pos=[chapter.find(r'\input{'+x+'}') for x in paths]
  check(f'{c:02}: intercalación',min(pos)>=0 and pos==sorted(pos) and all(chapter.count(r'\input{'+x+'}')==1 for x in paths))
  for folder,suffix,count in [('Ejercicios Resueltos','resueltos',5),('Ejercicios Propuestos','propuestos',15)]:
   text=(BOOK/folder/f'{slug}-{suffix}.tex').read_text(encoding='utf-8')
   check(f'{c:02}: entornos {suffix}',text.count(r'\begin{ejercicio}')>=count)
  theory=(BOOK/'Teoria'/f'{slug}.tex').read_text(encoding='utf-8')
  check(f'{c:02}: teoría desarrollada y citada',len(theory.split())>=350 and r'\cite{' in theory)
 files=[p for p in BOOK.rglob('*.tex') if 'editorial' not in p.parts]
 text='\n'.join(p.read_text(encoding='utf-8') for p in files)
 labels=re.findall('\\\\label\\{([^}]+)\\}',text)
 refs=re.findall(r'\\(?:ref|pageref)\*?\{([^}]+)\}',text)+re.findall(r'\\hyperref\[([^]]+)\]',text)
 check('Etiquetas únicas',len(labels)==len(set(labels)))
 check('Todos los destinos internos existen',set(refs)<=set(labels),sorted(set(refs)-set(labels)))
 citations=set(re.findall('\\\\cite\\{([^}]+)\\}',text))
 bib=set(re.findall('\\\\bibitem(?:\\[[^]]+\\])?\\{([^}]+)\\}',text))
 check('Citas resueltas',citations<=bib,sorted(citations-bib))
 check('Cada propuesto tiene solución',all('sol:'+r['id'] in labels for r in rows if r['role']=='P'))
 check('Sin marcadores de sustitución',not re.search(r'@[UXMA]@|TODO|PENDIENTE|\ufffd',text))
 modules=[p for p in files if p.parent.name in ['Teoria','Ejercicios Resueltos','Ejercicios Propuestos','Solucionario','Glosario']]
 check('Módulos sin documentos anidados',all(not any(x in p.read_text(encoding='utf-8') for x in [r'\documentclass',r'\begin{document}',r'\end{document}']) for p in modules))
 banned=['cabe destacar','es importante mencionar','resulta fundamental','como se verá más adelante','el presente documento','es inmediato','es evidente','obviamente','no sólo']
 found=[x for x in banned if x in text.lower()]
 check('Revisión de muletillas',not found,found)
 source_path1=ROOT/'Investigaciones/0185-2760-resu-50-200-129.md'
 source_path2=ROOT/'Investigaciones/0185-2760-resu-50-200-129 (1).md'
 if source_path1.is_file() and source_path2.is_file():
  source1=source_path1.read_text(encoding='utf-8-sig').split('\n',1)[1]
  source2=source_path2.read_text(encoding='utf-8-sig').split('\n',1)[1]
  check('Duplicado de neurodiversidad verificado',source1==source2)
 check('Todas las preguntas temáticas aparecen',all({r['reading_index'] for r in rows if r['source']==s['id']}=={1,2,3} for s in SOURCES))

 # Cálculos independientes sobre los datos de los problemas; las constantes
 # esperadas corresponden a cifras impresas, no a resultados del constructor.
 near('05-R01 media',np.mean([10,12,14,16,18]),14)
 near('05-R02 mediana',np.median([12,10,48,14,16]),14)
 near('05-R02 media sensible',np.mean([12,10,48,14,16]),20)
 near('05-R04 ponderada',np.average([20,40],weights=[10,30]),35)
 near('05-P14 razón',15/5,3)
 near('06-R01 varianza',np.var([2,4,6],ddof=1),4)
 near('06-R02 población',np.std([2,4,6],ddof=0),1.6330)
 near('06-P13 dispersión',np.std([2,4,6,8],ddof=1),2.5820)
 gastos=np.repeat([4,5,6,7,8,9,10,12,20],[2,3,4,4,4,3,2,1,1])
 near('06 ejemplo integral media',np.mean(gastos),7.75)
 near('06 ejemplo integral varianza',np.var(gastos,ddof=1),10.8043478261)
 near('06 ejemplo integral DMA',np.mean(abs(gastos-np.mean(gastos))),2.1458333333)
 near('06 ejemplo integral asimetría',stats.skew(gastos,bias=False),2.3409000186)
 near('06 ejemplo integral curtosis',stats.kurtosis(gastos,bias=True),6.1369504755)
 near('07-R02 área normal',stats.norm.cdf(1)-stats.norm.cdf(-1),0.68268,1e-5)
 near('07-R03 esperanza',500*stats.norm.sf(2),11.375,0.001)
 near('07-R04 percentil',stats.norm.ppf(.9,loc=50,scale=10),62.8155)
 near('07-R05 dominio',stats.norm.cdf(0,loc=2,scale=5),.34458,1e-5)
 near('08-R04 exactamente uno',stats.binom.pmf(1,3,.2),.384)
 near('08-R04 al menos uno',stats.binom.sf(0,3,.2),.488)
 near('08-R05 sin reemplazo',stats.hypergeom.pmf(2,10,4,2),2/15)
 near('08-P12 hipergeométrica',stats.hypergeom.pmf(1,8,3,2),15/28)
 near('08-P14 complemento',stats.binom.sf(0,5,.1),.40951)
 near('09-R03 error estándar finito',10/math.sqrt(20)*math.sqrt(80/99),2.0101)
 near('09-P11 finita estimada',10*math.sqrt(.75/20),1.9365)
 near('10-R02 cuantil t',stats.t.ppf(.975,8),2.306,1e-5)
 near('10-R03 límite proporción',.6-1.96*math.sqrt(.6*.4/100),.50398,1e-5)
 near('10-R04 planificación',1.96**2*.25/.05**2,384.16)
 near('10-P08 límite proporción',.4-1.96*math.sqrt(.24/200),.3321)
 near('10-P09 planificación media',(1.96*12/3)**2,61.4656)
 near('10-P12 planificación finita',384.16/(1+383.16/1000),277.74,.01)
 near('11-R01 valor p z',2*stats.norm.sf(2),.04550,1e-5)
 near('11-R02 valor p t',2*stats.t.sf(2,24),.05694,1e-5)
 near('11-R04 potencia',stats.norm.sf(1.645,loc=2),.63871,1e-5)
 near('11-P14 multiplicidad',1-.95**20,.6415)
 rr=stats.ttest_ind_from_stats(30,5,25,26,5,25,equal_var=False)
 near('12-R01 Welch',rr.statistic,2.8284)
 near('12-R02 pareada',stats.ttest_1samp([2,4,3,5,6],0).statistic,5.6569)
 near('12-R02 valor p',stats.ttest_1samp([2,4,3,5,6],0).pvalue,.00481,1e-5)
 near('12-R03 combinada',stats.ttest_ind_from_stats(15,2,10,12,3,12,equal_var=True).statistic,2.6968)
 anova=stats.f_oneway([2,3,4],[4,5,6],[6,7,8])
 near('12-R04 ANOVA F',anova.statistic,12)
 near('12-R04 ANOVA p',anova.pvalue,.008)
 w=stats.ttest_ind([10,12,14,16,18],[12,16,20,24,28],equal_var=False)
 near('12-R05 Welch t',w.statistic,-1.8974)
 near('12-R05 Welch p',w.pvalue,.10753,1e-5)
 near('12-R05 Welch gl',w.df,5.8824)
 near('13-R01 F p',2*stats.f.sf(4,9,9),.05100,1e-5)
 near('13-R01 F crítico',stats.f.ppf(.975,9,9),4.025994,1e-6)
 chi=stats.chi2_contingency([[30,10],[20,40]],correction=False)
 near('13-R02 chi',chi.statistic,16.6667)
 near('13-R02 chi p',chi.pvalue,.0000446,1e-7)
 near('13-R03 signos',stats.binomtest(6,6,.5).pvalue,.03125)
 near('13-R03 Wilcoxon',stats.wilcoxon([1,2,3,4,5,6],method='exact').pvalue,.03125)
 near('13-R04 Mann-Whitney',stats.mannwhitneyu([1,2,3],[4,5,6],alternative='two-sided',method='exact').pvalue,.1)
 near('13-R05 Spearman',stats.spearmanr([1,2,3,4,5],[2,1,3,5,4]).statistic,.8)
 lr=stats.linregress([1,2,3],[2,3,5])
 near('13-R05 pendiente',lr.slope,1.5)
 near('13-R05 intercepto',lr.intercept,1/3)
 near('13-R05 predicción corregida',lr.intercept+lr.slope*2,10/3)
 near('13-P06 ajuste',stats.chisquare([10,20,30],[20,20,20]).pvalue,.006738,1e-6)
 near('13-P07 signos',stats.binomtest(7,8,.5).pvalue,.0703125,1e-8)
 near('13-P08 U',stats.mannwhitneyu([1,4],[2,3]).statistic,2)
 kw=stats.kruskal([1,2,3],[4,5,6],[7,8,9])
 near('13-P11 Kruskal-Wallis H',kw.statistic,7.2)
 near('13-P11 Kruskal-Wallis p',kw.pvalue,.02732,1e-5)
 lv=stats.levene([1,2,3,4,5],[0,2,4,6,8],center='median')
 near('13-P13 Levene F',lv.statistic,2.05714,1e-5)
 near('13-P13 Levene p',lv.pvalue,.1894)

 log=(BOOK/(args.jobname+'.log')).read_text(encoding='utf-8',errors='replace')
 warnings=[l for l in log.splitlines() if ('Warning:' in l or 'Overfull' in l or l.startswith('!'))]
 check('LaTeX sin errores ni avisos relevantes',not warnings,'\n'.join(warnings))
 import fitz
 doc=fitz.open(BOOK/(args.jobname+'.pdf'))
 check('PDF con contenido y páginas',len(doc)>100,len(doc))
 visible='\n'.join(page.get_text() for page in doc)
 internal_patterns=[r'\b\d{2}-[RP]\d{2}\b',r'\bI\d{2}\b',r'(?i)codex|openai|prompt|generado autom',r'(?i)lectura del contexto|interpretación del contexto|volver al ejercicio',r'(?i)copia de consulta aportada|colección de investigaciones aportada|identificadores enlazan',r'(?i)\.tex\b|\.md\b|[A-Z]:\\\\Users']
 internal_hits={pat:re.findall(pat,visible)[:10] for pat in internal_patterns if re.search(pat,visible)}
 for pat in [r'\bOCR\b',r'(?i)\bmódulos?\b',r'(?i)este archivo|archivos anteriores|generación del contenido']:
  if re.search(pat,visible): internal_hits[pat]=re.findall(pat,visible)[:10]
 check('Sin nomenclatura interna visible',not internal_hits,internal_hits)
 check('Sin glifos de reemplazo', '\ufffd' not in visible)
 check('Ejercicios con numeración editorial',not re.search(r'\bEjercicio\s+\d+\.\d+\s*\(\d{2}-',visible))
 outside=[]
 for i,page in enumerate(doc):
  for b in page.get_text('blocks'):
   if b[0]<15 or b[2]>page.rect.width-15 or b[1]<10 or b[3]>page.rect.height-10:
    outside.append((i+1,tuple(round(v,1) for v in b[:4]),b[4][:50]))
 check('Contenido dentro de límites físicos de página',not outside,outside)
 report={'checks':CHECKS,'passed':sum(c['ok'] for c in CHECKS),'failed':sum(not c['ok'] for c in CHECKS),'pages':len(doc),'exercises':260,'sources':18}
 (BOOK/'editorial/informe_verificacion.json').write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
 print(json.dumps({k:v for k,v in report.items() if k!='checks'},ensure_ascii=False))
 for c in CHECKS:
  if not c['ok']: print('FALLO',c['check'],c['detail'])
 return 1 if report['failed'] else 0

if __name__=='__main__': sys.exit(main())
