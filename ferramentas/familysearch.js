// Consultas pequenas e de leitura no FamilySearch, uma por vez.
// Uso: numa página de www.familysearch.org, com a pessoa já logada e no "modo navegador"
// (veja AGENTS.md e metodos/10-notas-tecnicas.md). Os termos do site podem restringir
// acesso automatizado: o risco é da conta da pessoa.
// Não lê cookie nem token, não altera a árvore e não baixa imagens.
(() => {
  const PAUSA = { registros: 5000, texto: 15000, arvore: 5000 };
  const LIMITE = 30; // consultas por carregamento de página
  const estado = { feitas: 0, parou: null, ocupado: false, ultima: 0, saida: [] };
  const espera = ms => new Promise(ok => setTimeout(ok, ms));
  const norm = s => (s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();

  async function pedir(caminho, tipo) {
    if (estado.parou) throw new Error('Parado: ' + estado.parou);
    if (estado.ocupado) throw new Error('Já há uma consulta em andamento');
    if (estado.feitas >= LIMITE) throw new Error('Limite desta página. Guarde os resultados e faça uma pausa');
    estado.ocupado = true;
    try {
      await espera(Math.max(0, estado.ultima + PAUSA[tipo] - Date.now()));
      const r = await fetch(caminho, { credentials: 'include', headers: { Accept: 'application/json' } });
      estado.ultima = Date.now();
      estado.feitas++;
      if ([401, 403, 429, 503].includes(r.status)) {
        estado.parou = r.status + ' às ' + new Date().toLocaleTimeString();
        throw new Error('O site respondeu ' + r.status + '. Pare e anote na ficha');
      }
      if (r.status === 204) return { entries: [] };
      if (!r.ok) throw new Error('Erro ' + r.status);
      return await r.json();
    } finally {
      estado.ocupado = false;
    }
  }

  const campos = o => Object.entries(o).map(([k, v]) => `q.${k}=${encodeURIComponent(v)}`).join('&');

  function resumir(entrada) {
    const g = entrada.content?.gedcomx || {};
    const pessoas = g.persons || [];
    const nome = p => p?.names?.[0]?.nameForms?.[0]?.fullText || '?';
    const p = pessoas[0] || {};
    const achar = ref => pessoas.find(x => x.id === (ref?.resourceId || ref?.resource?.replace(/^#/, '')));
    const pais = (g.relationships || [])
      .filter(r => /ParentChild/.test(r.type) && achar(r.person2)?.id === p.id)
      .map(r => nome(achar(r.person1)));
    const fatos = (p.facts || [])
      .map(f => [f.type?.split('/').pop(), f.date?.original, f.place?.original].filter(Boolean).join(' '));
    return { id: entrada.id, nome: nome(p), pais, fatos: fatos.slice(0, 4) };
  }

  window.GEN = {
    estado,
    // GEN.registros({ surname:'Fontebella', spouseSurname:'Selvachiara' })
    registros: async (q, max = 15) =>
      ((await pedir(`/service/search/hr/v2/personas?${campos(q)}&count=20`, 'registros')).entries || [])
        .slice(0, max).map(resumir),
    // GEN.arvore({ givenName:'Pietro', surname:'Fontebella' })
    arvore: async (q, max = 15) =>
      ((await pedir(`/service/search/tree/v2/personas?${campos(q)}&count=20`, 'arvore')).entries || [])
        .slice(0, max).map(resumir),
    // GEN.par('Fontebella', 'Selvachiara', { filtro:'&c.recordPlace2=on&f.recordPlace1=5,Italy' })
    // Só devolve páginas em que os dois nomes estão a até "distancia" letras um do outro.
    par: async (a, b, { filtro = '', distancia = 400, inicio = 0 } = {}) => {
      const j = await pedir('/service/search/fulltext/search?count=20&m.defaultFacets=on&m.queryRequireDefault=on' +
        `&offset=${inicio}&q.text=${encodeURIComponent(a + ' ' + b)}${filtro}`, 'texto');
      const entradas = j.entries || [];
      const achados = [];
      for (const e of entradas) {
        const bruto = e.content?.textDocument?.text || JSON.stringify(e.content || {});
        const t = norm(bruto), x = norm(a), y = norm(b);
        for (let i = t.indexOf(x); i >= 0; i = t.indexOf(x, i + 1)) {
          const de = Math.max(0, i - distancia);
          const k = t.slice(de, i + distancia).indexOf(y);
          if (k >= 0) {
            const ini = Math.max(0, Math.min(i, de + k) - 80);
            achados.push({ id: e.id, trecho: t.slice(ini, ini + 300) });
            break;
          }
        }
      }
      return { paginas: entradas.length, achados }; // zero só vale depois do teste de controle
    },
    // Para passar do limite de tempo: GEN.fundo(() => GEN.par('A','B')) e depois leia GEN.estado.saida
    fundo: f => { f().then(r => estado.saida.push(r), e => estado.saida.push('erro: ' + e.message)); return 'rodando'; }
  };
  return 'GEN pronto';
})();
