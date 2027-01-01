/* Only Good Finance: the money sums. Used by the app demo and by the website's simulator.
   No page code in here, so it can be tested on its own. */
(function (root) {
  'use strict';
  const DAY = 864e5;
  const iso = d => { const x = new Date(d); return x.getFullYear() + '-' + String(x.getMonth() + 1).padStart(2, '0') + '-' + String(x.getDate()).padStart(2, '0'); };
  const day = s => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d); };
  const addDays = (s, n) => { const d = day(s); d.setDate(d.getDate() + n); return iso(d); };
  const addMonths = (s, n, want) => { const d = day(s), dom = want || d.getDate(); const t = new Date(d.getFullYear(), d.getMonth() + n, 1); const last = new Date(t.getFullYear(), t.getMonth() + 1, 0).getDate(); t.setDate(Math.min(dom, last)); return iso(t); };
  const between = (a, b) => Math.round((day(b) - day(a)) / DAY);
  const ym = s => s.slice(0, 7);
  const r2 = n => Math.round((n + Number.EPSILON) * 100) / 100;
  const sum = (a, f) => r2(a.reduce((t, x) => t + (f ? f(x) : x), 0));
  let n = 0;
  const id = p => p + Date.now().toString(36) + (n++).toString(36);

  /* categories. cost = counts as a business cost; stock = grows when sales grow */
  const CATS = {
    sales: { name: 'Shop sales', dir: 'in' }, online: { name: 'Delivery apps', dir: 'in' }, orders: { name: 'Invoices', dir: 'in' }, otherin: { name: 'Other income', dir: 'in' },
    stock: { name: 'Stock and ingredients', dir: 'out', stock: 1 }, staff: { name: 'Staff', dir: 'out' }, rent: { name: 'Rent', dir: 'out' }, marketing: { name: 'Marketing', dir: 'out' },
    utilities: { name: 'Utilities', dir: 'out' }, tools: { name: 'Software', dir: 'out' }, loan: { name: 'Loan payments', dir: 'out' }, repairs: { name: 'Repairs and equipment', dir: 'out' }, fees: { name: 'Licences and insurance', dir: 'out' }, otherout: { name: 'Other costs', dir: 'out' },
    pay: { name: 'Pay', dir: 'in', personal: 1 }, home: { name:'House and phone', dir: 'out', personal: 1 }, food: { name: 'Food', dir: 'out', personal: 1 }, car: { name: 'Car and petrol', dir: 'out', personal: 1 }, family: { name: 'Family', dir: 'out', personal: 1 }, fun: { name: 'Fun', dir: 'out', personal: 1 }
  };

  const effect = (t, w) => t.type === 'move' ? (t.to === w ? t.amt : 0) - (t.from === w ? t.amt : 0) : t.wallet !== w ? 0 : t.type === 'in' ? t.amt : -t.amt;
  const balance = (s, w, upTo) => r2(s.wallets.find(x => x.id === w).open + s.tx.reduce((t, x) => !upTo || x.date <= upTo ? t + effect(x, w) : t, 0));
  const group = (s, kind) => s.wallets.filter(w => w.kind === kind);
  const cash = (s, kind, upTo) => sum(group(s, kind || 'business').filter(w => !w.aside), w => balance(s, w.id, upTo));
  const kindOf = (s, w) => (s.wallets.find(x => x.id === w) || {}).kind;
  const flows = (s, from, to, kind) => { const o = { in: 0, out: 0, byCat: {} }; const k = kind || 'business'; s.tx.forEach(t => { if (t.type === 'move' || t.date < from || t.date > to || kindOf(s, t.wallet) !== k) return; o[t.type] += t.amt; o.byCat[t.cat] = (o.byCat[t.cat] || 0) + t.amt; }); o.in = r2(o.in); o.out = r2(o.out); o.net = r2(o.in - o.out); Object.keys(o.byCat).forEach(c => o.byCat[c] = r2(o.byCat[c])); return o; };

  const invTotal = i => sum(i.items, x => x.q * x.p), invPaid = i => sum(i.payments, x => x.amt), invLeft = i => r2(invTotal(i) - invPaid(i));
  const invStatus = (i, today) => invLeft(i) <= 0 ? 'paid' : i.due < today ? 'late' : invPaid(i) > 0 ? 'part' : 'waiting';

  const STEP = { month: 1, quarter: 3, year: 12 };
  const nextDate = (b, from) => b.every === 'once' ? null : addMonths(from || b.next, STEP[b.every], b.dom);
  /* every time a bill falls due up to a date, late ones included */
  const due = (s, to, kind) => { const out = []; s.bills.forEach(b => { if (b.done || kindOf(s, b.wallet) !== (kind || 'business')) return; let d = b.next, g = 0; while (d && d <= to && g++ < 60) { out.push({ bill: b, date: d, amt: b.amt }); d = nextDate(b, d); } }); return out.sort((a, b) => a.date < b.date ? -1 : 1); };

  /* what you can spend now = cash in hand less bills that land in the next 30 days */
  const free = (s, today) => { const c = cash(s), list = due(s, addDays(today, 30)), bills = sum(list, x => x.amt); return { cash: c, bills, list, free: r2(c - bills) }; };

  /* an average month, from the last 90 days. draw = money moved to the owner or put aside. Yearly and one-off items are left out and added back where they land */
  const typical = (s, today) => { const f = addDays(today, -89); let i = 0, o = 0, st = 0, dr = 0; const live = w => { const x = s.wallets.find(y => y.id === w); return !!x && x.kind === 'business' && !x.aside; }; s.tx.forEach(t => { if (t.type === 'move' && t.date >= f && t.date <= today) dr += (live(t.from) && !live(t.to) ? t.amt : 0) - (live(t.to) && !live(t.from) ? t.amt : 0); if (t.type === 'move' || t.once || t.date < f || t.date > today || kindOf(s, t.wallet) !== 'business') return; if (t.type === 'in') i += t.amt; else { o += t.amt; if (CATS[t.cat] && CATS[t.cat].stock) st += t.amt; } }); const k = 30.4 / 90; return { in: r2(i * k), out: r2(o * k), draw: r2(dr * k), stock: i ? Math.min(.9, st / i) : 0 }; };

  const baseline = (s, today) => { const t = typical(s, today), extra = Array(13).fill(0); due(s, addMonths(today, 12)).forEach(x => { if (x.bill.every === 'year' || x.bill.every === 'once') { const m = Math.min(12, Math.max(1, Math.ceil(between(today, x.date) / 30.4))); extra[m] += x.amt; } }); return { cash: cash(s), in: t.in, out: r2(t.out + t.draw), costs: t.out, draw: t.draw, stock: t.stock, extra }; };

  const LEVERS = () => ({
    hire: { on: false, count: 1, pay: 2200, extra: 15, start: 2, sales: 2500 },
    buy: { on: false, price: 18000, months: 12, start: 1, sales: 2000 },
    ads: { on: false, amt: 1500, back: 2.5, start: 1 },
    sales: { on: false, pct: -15, start: 1 },
    keep: 1
  });
  /* month by month for a year. Extra sales use up extra stock, at the same share as today */
  const simulate = (b, l) => {
    const M = 12, base = [b.cash], plan = [b.cash], margin = 1 - b.stock, steps = [];
    const change = m => { let d = 0;
      if (l.hire.on && m >= l.hire.start) d += l.hire.count * (l.hire.sales * margin - l.hire.pay * (1 + l.hire.extra / 100));
      if (l.buy.on && m >= l.buy.start) { const k = m - l.buy.start; d += l.buy.sales * margin; if (l.buy.months <= 1) d -= k === 0 ? l.buy.price : 0; else if (k < l.buy.months) d -= l.buy.price / l.buy.months; }
      if (l.ads.on && m >= l.ads.start) d += -l.ads.amt + (m > l.ads.start ? l.ads.amt * l.ads.back * margin : 0);
      if (l.sales.on && m >= l.sales.start) d += b.in * l.sales.pct / 100 * margin;
      return d; };
    for (let m = 1; m <= M; m++) { const x = b.in - b.out - (b.extra ? b.extra[m] : 0), c = change(m); base.push(base[m - 1] + x); plan.push(plan[m - 1] + x + c); steps.push(c); }
    const keep = (b.costs || b.out) * l.keep; let low = 1; for (let m = 2; m <= M; m++) if (plan[m] < plan[low]) low = m;
    const any = l.hire.on || l.buy.on || l.ads.on || l.sales.on;
    const gap = plan[low] - keep, state = plan[low] < 0 ? 'no' : gap < 0 ? 'tight' : 'yes';
    let out = null; for (let m = 1; m <= M; m++) if (plan[m] < 0) { out = m; break; }
    /* extra sales a month, from month 1, that would keep the cushion whole all year */
    let need = 0; for (let m = 1; m <= M; m++) need = Math.max(need, (keep - plan[m]) / m / margin);
    return { base: base.map(Math.round), plan: plan.map(Math.round), low, lowAmt: Math.round(plan[low]), keep: Math.round(keep), state, any, runsOut: out, need: Math.ceil(need / 50) * 50, end: Math.round(plan[M]), diff: Math.round(plan[M] - base[M]), last: Math.round(steps[M - 1]) };
  };
  /* earliest month a switched-on plan can start and still keep the cushion */
  const earliest = (b, l, key) => { for (let m = 1; m <= 12; m++) { const c = JSON.parse(JSON.stringify(l)); c[key].start = m; if (simulate(b, c).state === 'yes') return m; } return null; };
  const cushion = b => b.costs || b.out ? b.cash / (b.costs || b.out) : 0;

  /* ---------- the made-up café ---------- */
  function demo(todayStr) {
    const today = todayStr || iso(new Date()); let seed = 929; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647, vary = (v, p) => Math.round(v * (1 + (rnd() * 2 - 1) * p) * 20) / 20;
    const s = { v: 3, made: today, biz: { name: 'Half Past Nine', owner: 'Aina' }, set: { theme: 'light', lang: 'en', keep: 1 },
      wallets: [{ id: 'main', name: 'Business account', kind: 'business', look: 'blue', open: 0 }, { id: 'till', name: 'Cash in the till', kind: 'business', look: 'lime', open: 0 }, { id: 'tax', name: 'Put aside for tax', kind: 'business', look: 'ink', open: 0, aside: true }, { id: 'me', name: 'Personal account', kind: 'personal', look: 'sky', open: 0 }],
      tx: [], invoices: [], bills: [], budgets: [], targets: { sales: 68000, by: addMonths(today, 6) }, goals: [], debts: [], plans: [], files: {} };
    const tx = (date, type, wallet, cat, who, amt, more) => { if (date <= today) s.tx.push(Object.assign({ id: id('t'), date, type, wallet, cat, who, amt: r2(amt) }, more || {})); };
    const start = addDays(today, -364);
    /* weekly takings, rising slowly with a dip and a busy spell */
    for (let d = 3; d <= 364; d += 7) { const date = addDays(start, d), g = 0.8 + 0.2 * d / 364 + 0.05 * Math.sin(d / 29);
      tx(date, 'in', 'main', 'sales', 'Card and QR sales', vary(10350 * g, .08)); tx(date, 'in', 'till', 'sales', 'Cash sales', vary(1240 * g, .14)); tx(addDays(date, 1), 'in', 'main', 'online', 'Delivery app payout', vary(1980 * g, .12));
      tx(addDays(date, 2), 'out', 'main', 'stock', 'Milk, bread and produce', vary(1690 * g, .1)); if (d % 14 === 3) tx(addDays(date, 1), 'out', 'main', 'stock', 'Coffee beans', vary(2580 * g, .07));
      if (d % 14 === 10) tx(addDays(date, 3), 'out', 'till', 'otherout', 'Small shop runs', vary(210, .3));
      if (d % 28 === 17) { const a = vary(4400 * g, .04); if (addDays(date, 3) <= today) s.tx.push({ id: id('t'), date: addDays(date, 3), type: 'move', from: 'till', to: 'main', who: 'Cash banked in', amt: a }); } }
    /* bills */
    const B = (name, cat, amt, every, inDays, more) => { const next = addDays(today, inDays), b = Object.assign({ id: id('b'), name, cat, amt, every, next, dom: day(next).getDate(), wallet: 'main' }, more || {}); s.bills.push(b); let k = 1; if (every !== 'once') while (true) { const p = addMonths(next, -STEP[every] * k++, b.dom); if (p < start) break; if (p <= today) tx(p, 'out', b.wallet, cat, name, cat === 'utilities' ? vary(amt, .08) : amt, Object.assign({ bill: b.id }, every === 'year' ? { once: 1 } : {})); } return b; };
    B('Shop rent', 'rent', 6500, 'month', 6); B('Staff pay', 'staff', 17200, 'month', 11); B('EPF and SOCSO', 'staff', 2580, 'month', 18); B('Creative team, Core Pass', 'marketing', 3200, 'month', 9); B('Electricity and water', 'utilities', 1840, 'month', 14); B('Internet and phones', 'utilities', 289, 'month', 3); B('Till and booking software', 'tools', 248, 'month', 21); B('Coffee machine loan', 'loan', 1450, 'month', 24); B('Shop insurance', 'fees', 2900, 'year', 47); B('Business licence', 'fees', 860, 'year', 96); B('Accountant', 'otherout', 1350, 'quarter', 33);
    for (let m = 0; m < 12; m++) { tx(addDays(today, -30 * m - 8), 'out', 'main', 'marketing', 'Social media ads', vary(520, .2)); }
    [[-212, 1680, 'Grinder repair'], [-133, 940, 'Air-con service'], [-41, 1250, 'New chairs']].forEach(x => tx(addDays(today, x[0]), 'out', 'main', 'repairs', x[2], x[1], { once: 1 }));
    /* invoices */
    let no = 1041; const I = (client, ago, terms, items, paid) => { const issued = addDays(today, -ago), i = { id: id('i'), no: 'HPN-' + no++, client, issued, due: addDays(issued, terms), items: items.map(x => ({ d: x[0], q: x[1], p: x[2] })), payments: [] }; (paid || []).forEach(p => { const date = addDays(today, -p[0]); i.payments.push({ date, amt: p[1], wallet: 'main' }); tx(date, 'in', 'main', 'orders', client, p[1], { inv: i.id }); }); s.invoices.push(i); };
    const C = ['Meridian Studio', 'Lorong Books', 'Tanjung Clinic', 'Kiara Yoga']; for (let m = 11; m >= 2; m--) { const c = C[m % 4], q = 20 + (m * 7) % 18; I(c, m * 30 + 12, 14, [['Coffee and pastry set', q, 46], ['Delivery', 1, 80]], [[m * 30 + 1, q * 46 + 80]]); }
    I('Meridian Studio', 48, 30, [['Office coffee, monthly', 1, 2400], ['Pastry box', 12, 65]], [[20, 3180]]); I('Kiara Yoga', 40, 14, [['Opening day drinks', 60, 14], ['Two baristas, half day', 2, 280]], [[22, 700]]); I('Lorong Books', 35, 14, [['Book launch catering', 55, 42]]); I('Tanjung Clinic', 16, 30, [['Staff breakfast', 40, 26], ['Coffee bar for a day', 1, 1450]]); I('Meridian Studio', 9, 30, [['Office coffee, monthly', 1, 2400], ['Pastry box', 16, 65]]); I('Puncak Events', 4, 21, [['Wedding coffee cart', 1, 3600], ['Extra hour', 2, 320]], [[3, 1500]]);
    /* owner's pay and personal money */
    for (let m = 11; m >= 0; m--) { const d = addDays(today, -30 * m - 5); s.tx.push({ id: id('t'), date: d, type: 'move', from: 'main', to: 'me', who: 'Owner pay', amt: 5500 }); s.tx.push({ id: id('t'), date: addDays(d, 1), type: 'move', from: 'main', to: 'tax', who: 'Put aside for tax', amt: 900 }); tx(addDays(d, 2), 'out', 'me', 'food', 'Groceries', vary(780, .12)); tx(addDays(d, 4), 'out', 'me', 'family', 'Parents', 500); if (m) { tx(addDays(d, 9), 'out', 'me', 'food', 'Eating out', vary(340, .25)); tx(addDays(d, 12), 'out', 'me', 'fun', 'Weekend out', vary(260, .4)); tx(addDays(d, 15), 'out', 'me', 'car', 'Petrol and toll', vary(310, .15)); } }
    B('House rent', 'home', 1600, 'month', 4, { wallet: 'me' }); B('Car loan', 'car', 780, 'month', 12, { wallet: 'me' }); B('Phone plan', 'home', 98, 'month', 16, { wallet: 'me' });
    s.payday = addDays(today, 25);
    /* opening balances, so today's totals are sensible */
    Object.entries({ main: 57840.35, till: 2265.5, tax: 10800, me: 14860.8 }).forEach(([w, want]) => { const x = s.wallets.find(y => y.id === w); x.open = r2(want - balance(s, w)); });
    s.budgets = [{ cat: 'marketing', amt: 4000 }, { cat: 'stock', amt: 13500 }, { cat: 'staff', amt: 20000 }, { cat: 'utilities', amt: 2200 }, { cat: 'repairs', amt: 1500 }];
    s.goals = [{ id: id('g'), name: 'Second coffee machine', kind: 'business', target: 18000, saved: 7400, by: addMonths(today, 7) }, { id: id('g'), name: 'House deposit', kind: 'personal', target: 45000, saved: 16200, by: addMonths(today, 26) }, { id: id('g'), name: 'Rainy day', kind: 'personal', target: 12000, saved: 8300, by: addMonths(today, 9) }];
    s.debts = [{ id: id('d'), name: 'Coffee machine loan', kind: 'business', total: 34800, left: 18850, pay: 1450 }, { id: id('d'), name: 'Car loan', kind: 'personal', total: 46800, left: 21060, pay: 780 }, { id: id('d'), name: 'Money owed to my sister', kind: 'personal', total: 3000, left: 1200, pay: 300 }];
    s.tx.sort((a, b) => a.date < b.date ? 1 : a.date > b.date ? -1 : 0); return s;
  }
  root.OGF = { CATS, iso, day, addDays, addMonths, between, ym, r2, sum, id, balance, cash, group, kindOf, flows, invTotal, invPaid, invLeft, invStatus, nextDate, due, free, typical, baseline, LEVERS, simulate, earliest, cushion, demo, STEP };
})(typeof window !== 'undefined' ? window : globalThis);
