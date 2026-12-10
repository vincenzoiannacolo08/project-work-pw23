'use strict';
// Nessuna dipendenza esterna: la pagina funziona anche offline.
(() => {
  const source = document.getElementById('dati-pw23');
  if (!source) return;
  const data = JSON.parse(source.textContent);
  const opt = data.risultato;
  const cfg = opt.ipotesi_economiche;
  const nomi = data.nomi;
  const $ = id => document.getElementById(id);
  const euro = v => new Intl.NumberFormat('it-IT',{style:'currency',currency:'EUR'}).format(Number(v));
  const dec = (n,d=2) => Number(n).toLocaleString('it-IT',{minimumFractionDigits:d,maximumFractionDigits:d});
  const km = n => `${dec(n,3)} km`;
  const txt = (id, value) => { $(id).textContent = value; };
  const el = (tag,text,cls) => { const n=document.createElement(tag); if(text!==undefined)n.textContent=text; if(cls)n.className=cls;return n; };

  const saving = Number(opt.confronto.risparmio_euro);
  $('kpi').replaceChildren(
    ...[['Clienti serviti','5','Comuni limitrofi'],['Merce complessiva',`${dec(opt.totale_kg,0)} kg`,'Quantità ipotizzata'],['Percorso unico',km(opt.uno.distanza_km),'Minimo chilometrico'],['Risparmio stimato',euro(saving),'Scenario più conveniente']].map(([label,val,sub])=>{
      const k=el('div',undefined,'kpi'); k.append(el('span',label),el('strong',val),el('small',sub)); return k;
    })
  );
  $('confronto').replaceChildren(...[
    ['Scenario A · Un veicolo',opt.uno.costo_euro,opt.uno.distanza_km,opt.uno.tempo_guida_min,'uno'],
    ['Scenario B · Due veicoli',opt.due.costo_euro,opt.due.distanza_complessiva_km,opt.due.tempo_guida_somma_min,'due']
  ].map(([label,costo,dist,tempo,id])=>{
    const n=el('article',undefined,'scenario'+(opt.confronto.piu_economico===id?' winner':''));
    n.append(el('h3',label),el('strong',euro(costo)),el('p',`${km(dist)} · ${dec(tempo,2)} min di guida${id==='due'?' cumulati':''}`));
    return n;
  }));

  const definitions = [
    ['Capacità veicolo grande',cfg.veicolo_grande.capacita_kg+' kg'],
    ['Capacità di ciascun veicolo piccolo',cfg.veicolo_piccolo.capacita_kg+' kg'],
    ['Noleggio veicolo grande',euro(cfg.veicolo_grande.noleggio_euro_giorno)+'/giorno'],
    ['Noleggio veicolo piccolo',euro(cfg.veicolo_piccolo.noleggio_euro_giorno)+'/giorno'],
    ['Costo al km (grande / piccolo)',`${euro(cfg.veicolo_grande.costo_euro_km)} / ${euro(cfg.veicolo_piccolo.costo_euro_km)}`],
    ['Costo orario autista',euro(cfg.costo_autista_euro_ora)+'/h'],
    ['Carico iniziale per veicolo',`${cfg.minuti_carico_iniziale_per_veicolo} minuti`],
    ['Scarico per cliente',`${cfg.minuti_scarico_per_cliente} minuti`]
  ];
  $('ipotesi').replaceChildren(...definitions.map(([a,b])=>{
    const n=el('div',undefined,'def');n.append(el('span',a),el('b',b));return n;
  }));
  const pretty = seq=>seq.map(x=>nomi[x] || x).join(' → ');
  txt('itinerario-uno',pretty(opt.uno.percorso));
  const p2=$('itinerario-due');
  for(let i=0;i<opt.due.percorsi.length;i++){
    const item=el('p'); const strong=el('b',`Veicolo ${i+1}, ${opt.due.carichi_kg[i]} kg: `);
    item.append(strong, document.createTextNode(pretty(opt.due.percorsi[i])));p2.append(item);
  }

  // Disegni schematici, volutamente non una rappresentazione delle strade percorse.
  const POS={D:[205,200],C1:[318,258],C2:[278,102],C3:[342,36],C4:[370,182],C5:[45,90]};
  const svgNS='http://www.w3.org/2000/svg';
  const svg=(tag,attr={},text)=>{
    const node=document.createElementNS(svgNS,tag);
    Object.entries(attr).forEach(([k,v])=>node.setAttribute(k,String(v)));
    if(text!==undefined)node.textContent=text;return node;
  };
  function percorsoSvg(routes){
    const root=svg('svg',{viewBox:'0 0 440 310',role:'img','aria-label':'Grafo schematico dei giri; le linee non seguono le strade'});
    root.append(svg('title',{},'Grafo schematico: deposito e cinque clienti'));
    const defs=svg('defs');
    [['arrowA','#087f75'],['arrowB','#b97620']].forEach(([id,color])=>{
      const marker=svg('marker',{id,viewBox:'0 0 10 10',refX:'8',refY:'5',markerWidth:'6',markerHeight:'6',orient:'auto-start-reverse'});
      marker.append(svg('path',{d:'M 0 0 L 10 5 L 0 10 z',fill:color}));defs.append(marker);
    });root.append(defs);
    routes.forEach((route,idx)=>{
      const color=idx===0?'#087f75':'#b97620';
      for(let j=0;j<route.length-1;j++){
        const [x1,y1]=POS[route[j]];const [x2,y2]=POS[route[j+1]];
        // Leggera curva per rendere visibili i tragitti opposti.
        const dx=x2-x1,dy=y2-y1,dist=Math.hypot(dx,dy)||1;
        const mx=(x1+x2)/2+(-dy/dist)*12,my=(y1+y2)/2+(dx/dist)*12;
        root.append(svg('path',{d:`M ${x1} ${y1} Q ${mx} ${my} ${x2} ${y2}`,stroke:color,'stroke-width':idx===0?3:2.8,fill:'none','marker-end':`url(#${idx===0?'arrowA':'arrowB'})`,opacity:'.87'}));
      }
    });
    for(const [id,[x,y]] of Object.entries(POS)){
      root.append(svg('circle',{cx:x,cy:y,r:id==='D'?20:15,fill:id==='D'?'#102334':'white',stroke:id==='D'?'#102334':'#71828b','stroke-width':2}));
      root.append(svg('text',{x,y:y+5,'text-anchor':'middle','font-weight':'750','font-size':'12',fill:id==='D'?'white':'#102334'},id));
    }
    return root;
  }
  $('grafo-uno').append(percorsoSvg([opt.uno.percorso]));
  $('grafo-due').append(percorsoSvg(opt.due.percorsi));

  function renderMatrix(id,rows,unit){
    const table=el('table');const head=el('thead');const hr=el('tr');
    ['Da / A','D','C1','C2','C3','C4','C5'].forEach(n=>hr.append(el('th',n)));head.append(hr);table.append(head);
    const body=el('tbody');
    rows.forEach(row=>{
      const tr=el('tr');tr.append(el('th',row.da_a));
      ['D','C1','C2','C3','C4','C5'].forEach(k=>tr.append(el('td',dec(row[k],unit==='km'?3:2))));body.append(tr);
    });table.append(body);$(id).append(table);
  }
  renderMatrix('matrice-km',data.distanze,'km');
  renderMatrix('matrice-tempi',data.tempi,'min');
  const ptTable=el('table');const ptHead=el('tr');
  ['Codice','Località','Latitudine','Longitudine','Precisione geocodifica'].forEach(c=>ptHead.append(el('th',c)));
  const th=el('thead');th.append(ptHead);ptTable.append(th);const tbody=el('tbody');
  data.punti.forEach(p=>{
    const row=el('tr');
    [p.id,p.nome,Number(p.latitudine).toFixed(6),Number(p.longitudine).toFixed(6)].forEach(v=>row.append(el('td',v)));
    row.append(el('td',p.qualita==='numero_civico_trovato'?'Civico riconosciuto':'Via/piazza, non civico',p.qualita==='numero_civico_trovato'?'ok':'warn'));
    tbody.append(row);
  });ptTable.append(tbody);$('tabella-punti').append(ptTable);

  function drawChart(value){
    const root=svg('svg',{viewBox:'0 0 850 370',role:'img','aria-label':'Costo totale in euro rispetto al prezzo di noleggio del veicolo grande'});
    root.append(svg('title',{},'Andamento dei costi al variare del noleggio del veicolo grande'));
    const W=850,H=370,padL=68,padR=24,padT=22,padB=55;
    const fixed=Number(opt.due.costo_euro);const base=Number(opt.uno.costo_euro)-Number(cfg.veicolo_grande.noleggio_euro_giorno);
    const values=[50+base,130+base,fixed];const lo=Math.floor((Math.min(...values)-12)/10)*10,hi=Math.ceil((Math.max(...values)+12)/10)*10;
    const xp=x=>padL+(x-50)/80*(W-padL-padR),yp=y=>H-padB-(y-lo)/(hi-lo)*(H-padB-padT);
    for(let i=0;i<=5;i++){
      const v=lo+(hi-lo)*i/5;const y=yp(v);
      root.append(svg('line',{x1:padL,y1:y,x2:W-padR,y2:y,stroke:'#dce5e9','stroke-width':1}));
      root.append(svg('text',{x:padL-11,y:y+4,'text-anchor':'end','font-size':12,fill:'#596a7a'},`${dec(v,0)} €`));
    }
    for(const x of [50,70,90,110,130]){
      root.append(svg('text',{x:xp(x),y:H-padB+22,'text-anchor':'middle','font-size':12,fill:'#596a7a'},`${x} €`));
    }
    root.append(svg('path',{d:`M ${xp(50)} ${yp(50+base)} L ${xp(130)} ${yp(130+base)}`,fill:'none',stroke:'#087f75','stroke-width':4}));
    root.append(svg('path',{d:`M ${xp(50)} ${yp(fixed)} L ${xp(130)} ${yp(fixed)}`,fill:'none',stroke:'#b97620','stroke-width':4}));
    const breakEven=Number(opt.confronto.noleggio_grande_pareggio_euro_giorno);
    root.append(svg('line',{x1:xp(breakEven),y1:padT,x2:xp(breakEven),y2:H-padB,stroke:'#82939b','stroke-dasharray':'4 5','stroke-width':1.5}));
    root.append(svg('circle',{cx:xp(value),cy:yp(value+base),r:6,fill:'#087f75',stroke:'white','stroke-width':2}));
    root.append(svg('circle',{cx:xp(value),cy:yp(fixed),r:6,fill:'#b97620',stroke:'white','stroke-width':2}));
    root.append(svg('text',{x:padL,y:14,'font-size':13,fill:'#087f75','font-weight':700},'● Un veicolo'));
    root.append(svg('text',{x:padL+160,y:14,'font-size':13,fill:'#b97620','font-weight':700},'● Due veicoli'));
    root.append(svg('text',{x:W/2,y:H-10,'text-anchor':'middle','font-size':13,fill:'#596a7a'},'Noleggio giornaliero veicolo grande (€/giorno)'));
    $('grafico-costi').replaceChildren(root);
  }
  function update(){
    const val=Number($('noleggio').value); txt('valore-noleggio',euro(val));
    const base=Number(opt.uno.costo_euro)-Number(cfg.veicolo_grande.noleggio_euro_giorno);
    const one=val+base,two=Number(opt.due.costo_euro);
    let content='';
    if(Math.abs(one-two)<0.005)content=`Pareggio: entrambi gli scenari costano ${euro(two)}.`;
    else content=`Con noleggio a ${euro(val)}, ${one<two?'conviene un veicolo grande':'convengono due veicoli piccoli'}: ${euro(one)} contro ${euro(two)} (differenza ${euro(Math.abs(one-two))}).`;
    txt('risultato-sensibilita',content+` Soglia teorica di pareggio: ${euro(opt.confronto.noleggio_grande_pareggio_euro_giorno)}.`);
    drawChart(val);
  }
  $('noleggio').value=cfg.veicolo_grande.noleggio_euro_giorno;
  $('noleggio').addEventListener('input',update);
  update();
  txt('data-generazione','13 novembre 2026 · dati OSRM archiviati');
})();
