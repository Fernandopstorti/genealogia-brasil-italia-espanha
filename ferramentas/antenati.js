// Leitura de livros do Antenati, uma imagem por vez.
// Uso: numa página de antenati.cultura.gov.it, no "modo navegador" (veja AGENTS.md).
// Carregue de novo depois de navegar. Abra só as imagens que vai ler: não é para baixar livros.
//   const L = await ANT.livro('an_ua<N>')    lista as imagens do livro, em ordem (começa em 0)
//   ANT.abrir(L.ids.slice(0, 3))             carrega em segundo plano; veja ANT.estado
//   ANT.mostrar(L.ids[0], 0, 0, 50, 50)      mostra um pedaço, em % da imagem
//   ANT.lado(L.ids.slice(0, 3), 0, 0, 22, 100)  margens lado a lado, para achar o ato
//   ANT.fechar()                             tira a imagem da tela
(() => {
  const PAUSA = 10000, POR_VEZ = 10, TENTATIVAS = 4;
  const imagens = {};
  const estado = { fim: true, parou: null, registro: [] };
  const espera = ms => new Promise(ok => setTimeout(ok, ms));

  function tela() {
    let c = document.getElementById('ant-tela');
    if (!c) {
      c = document.createElement('canvas');
      c.id = 'ant-tela';
      c.style.cssText = 'position:fixed;left:0;top:0;z-index:2147483647;background:#fff';
      document.body.appendChild(c);
    }
    return c;
  }

  async function carregar(fila) {
    while (fila.length && !estado.parou) {
      const [id, n] = fila.shift();
      if (imagens[id]) continue;
      try {
        const r = await fetch(`https://iiif-antenati.cultura.gov.it/iiif/2/${id}/full/2178,/0/default.jpg`, { cache: 'reload' });
        if ([403, 429, 503].includes(r.status)) { estado.parou = r.status + ' em ' + id; break; }
        const b = await r.blob();
        estado.registro.push([id, r.status, b.size]);
        // resposta vazia é instabilidade do servidor: volta ao fim da fila
        if (r.ok && b.size) imagens[id] = await createImageBitmap(b);
        else if (n + 1 < TENTATIVAS) fila.push([id, n + 1]);
      } catch (e) {
        estado.registro.push([id, 'erro ' + e.message]);
        if (n + 1 < TENTATIVAS) fila.push([id, n + 1]);
      }
      await espera(PAUSA);
    }
    estado.fim = true;
  }

  window.ANT = {
    estado, imagens,
    livro: async codigo => {
      const r = await fetch(`/ark:/12657/${codigo}/`);
      if (!r.ok) throw new Error('O site respondeu ' + r.status);
      const m = (await r.text()).match(/https:\/\/dam-antenati[^"'\s]*manifest/);
      if (!m) throw new Error('Não achei a lista de imagens nesta página');
      const j = await (await fetch(m[0])).json();
      const ids = j.sequences[0].canvases.map(c => c.images[0].resource.service['@id'].split('/').pop());
      return { titulo: j.label, total: ids.length, ids };
    },
    abrir: ids => {
      if (!estado.fim) return 'Ainda carregando';
      if (estado.parou) return 'Parado: ' + estado.parou;
      if (ids.length > POR_VEZ) return `No máximo ${POR_VEZ} por vez`;
      estado.fim = false;
      carregar(ids.map(id => [id, 0]));
      return 'Carregando ' + ids.length;
    },
    // filtro para letra apagada: 'grayscale(1) contrast(1.8)'
    mostrar: (id, x, y, l, a, filtro = 'none') => {
      const b = imagens[id];
      if (!b) return 'Ainda não carregada';
      const c = tela(), sw = b.width * l / 100, sh = b.height * a / 100;
      c.width = innerWidth;
      c.height = Math.min(innerHeight, innerWidth * sh / sw);
      const g = c.getContext('2d');
      g.filter = filtro;
      g.drawImage(b, b.width * x / 100, b.height * y / 100, sw, sh, 0, 0, innerWidth, innerWidth * sh / sw);
      return 'ok';
    },
    lado: (ids, x, y, l, a) => {
      const c = tela(), w = innerWidth / ids.length;
      c.width = innerWidth;
      c.height = innerHeight;
      const g = c.getContext('2d');
      ids.forEach((id, k) => {
        const b = imagens[id];
        if (!b) return;
        const sw = b.width * l / 100, sh = b.height * a / 100;
        g.drawImage(b, b.width * x / 100, b.height * y / 100, sw, sh, k * w, 0, w - 4, w * sh / sw);
      });
      return 'ok';
    },
    fechar: () => { document.getElementById('ant-tela')?.remove(); }
  };
  return 'ANT pronto';
})();
