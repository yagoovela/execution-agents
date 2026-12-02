# -*- coding: utf-8 -*-
TITLE = ('Keep each run to exactly one run seed',
         'Manter cada run com exatamente um seed')

GOAL = ('Each run keeps <b>exactly one <code>run_seeds</code> row</b>: both seed writers return the seed the run already has, and a unique index on <code>run_id</code> refuses a second one.',
        'Cada run fica com <b>exatamente uma linha em <code>run_seeds</code></b>: os dois gravadores de seed devolvem o seed que a run já tem, e um índice único em <code>run_id</code> recusa um segundo.')

GLANCE = [
 ('crit', ('Risk','Risco'), ('Plan risk 4','Plano de risco 4'),
  ('The migration adds a unique index to <code>run_seeds</code>. Production must show 0 duplicate <code>run_id</code> again before the release boots.',
   'A migration cria um índice único em <code>run_seeds</code>. Produção precisa mostrar 0 <code>run_id</code> duplicado de novo antes do release subir.')),
 ('dep', ('Ships with','Sobe com'), ('The Wave 5 release','O release da Onda 5'),
  ('Worker #182 first, then back #2139. Its own PRs to <code>main</code> (worker #197, back #2153, back #2154) were closed on 2026-12-01.',
   'Primeiro o worker #182, depois o back #2139. Os PRs próprios para o <code>main</code> (worker #197, back #2153, back #2154) foram fechados em 01/12/2026.')),
 ('wave', ('Wave','Onda'), ('Wave 5','Onda 5'),
  ('Added on 2026-11-27 while planning B4d.',
   'Adicionada em 27/11/2026 durante o planejamento da B4d.')),
 ('ship', ('Shape','Formato'), ('Back and worker seed writers, one migration','Gravadores de seed no back e no worker, uma migration'),
  ('Migration <code>1796400000000</code> adds <code>UQ_run_seeds_run_id</code> on <code>run_seeds (run_id)</code>.',
   'A migration <code>1796400000000</code> cria o <code>UQ_run_seeds_run_id</code> em <code>run_seeds (run_id)</code>.')),
]

LEDE = (
 '<p>A run must have one row in <code>run_seeds</code>. B4f makes both seed writers, in the back and in the worker, return the run&#x27;s existing seed under a per-run advisory lock (back namespace 8720185, worker 8720186), and adds a unique index on <code>run_seeds (run_id)</code>.</p>',
 '<p>Uma run precisa ter uma linha em <code>run_seeds</code>. A B4f faz os dois gravadores de seed, no back e no worker, devolverem o seed que a run já tem, sob uma trava consultiva por run (namespace 8720185 no back, 8720186 no worker), e cria um índice único em <code>run_seeds (run_id)</code>.</p>')

TABLE = dict(
 head=[('Writer','Gravador'),('Before','Antes'),('After','Depois')],
 rows=[
  [('Back seed writer','Gravador de seed do back'),
   {'t':('Can write a second seed for the same run','Pode gravar um segundo seed para a mesma run'),'pill':'weak'},{'t':('Returns the existing seed, under the advisory lock','Devolve o seed existente, sob a trava consultiva'),'pill':'ok'}],
  [('Worker seed writer','Gravador de seed do worker'),
   {'t':('Can write a second seed for the same run','Pode gravar um segundo seed para a mesma run'),'pill':'weak'},{'t':('Returns the existing seed, under the advisory lock','Devolve o seed existente, sob a trava consultiva'),'pill':'ok'}],
  [('Database','Banco'),
   {'t':('No unique index on <code>run_id</code>','Sem índice único em <code>run_id</code>'),'pill':'weak'},{'t':('<code>UQ_run_seeds_run_id</code> refuses a second row','<code>UQ_run_seeds_run_id</code> recusa uma segunda linha'),'pill':'ok'}],
 ])

PARTS = [
{'n':'1','title':('Both writers return the existing seed','Os dois gravadores devolvem o seed existente'),
 'loc':('back and worker run seed writers','gravadores de seed do back e do worker'),
 'purpose':('Each writer takes a per-run advisory lock and returns the run&#x27;s seed when it already exists.',
            'Cada gravador pega uma trava consultiva por run e devolve o seed da run quando ele já existe.'),
 'body':('<p>The back uses lock namespace 8720185 and the worker 8720186.</p>',
         '<p>O back usa o namespace de trava 8720185 e o worker, 8720186.</p>'),
 'ba':(('A run can end with more than one seed.','Uma run pode terminar com mais de um seed.'),
       ('A run keeps one seed, whichever writer runs first.','Uma run fica com um seed, seja qual for o gravador que roda primeiro.'))},

{'n':'2','title':('A unique index on run_id','Um índice único em run_id'),
 'loc':('back migration 1796400000000','migration do back 1796400000000'),
 'purpose':('The migration adds <code>UQ_run_seeds_run_id</code> on <code>run_seeds (run_id)</code>, and the Wave 5 release carries it.',
            'A migration cria o <code>UQ_run_seeds_run_id</code> em <code>run_seeds (run_id)</code>, e o release da Onda 5 a leva.'),
 'body':('<p>Prod pre-check on 2026-11-30: 0 seeds, 0 duplicates, 24 kB. It must show 0 duplicates again before the release boots, and staging has not run it.</p>',
         '<p>Pré-check em prod em 30/11/2026: 0 seeds, 0 duplicados, 24 kB. Precisa dar 0 duplicados de novo antes do release subir, e staging ainda não rodou.</p>'),
 'ba':(('The database accepts a second seed for a run.','O banco aceita um segundo seed para uma run.'),
       ('The database refuses a second seed for a run.','O banco recusa um segundo seed para uma run.'))},
]

VERIF = [
 (False, ('Frozen scenario tests','Testes de cenário congelados'),
  ('Tests written first from the card&#x27;s scenarios and frozen, on a real Postgres with 20 concurrent writers. <code>/simplify</code>, <code>/code-review</code> and <code>/security-review</code> found nothing.',
   'Testes escritos antes a partir dos cenários do card e congelados, em Postgres real com 20 gravadores simultâneos. <code>/simplify</code>, <code>/code-review</code> e <code>/security-review</code> sem achados.')),
 (False, ('Dev','Dev'),
  ('On <code>develop</code> since 2026-11-30 (back <code>9c9bbfd</code>, worker <code>5c3d6d2</code>): the migration applied, and an API run, a scheduled run and a 2-row batch run each kept one seed.',
   'No <code>develop</code> desde 30/11/2026 (back <code>9c9bbfd</code>, worker <code>5c3d6d2</code>): a migration rodou, e uma run de API, uma agendada e um batch de 2 linhas ficaram com um seed cada.')),
 (True, ('Production pre-check','Pré-check em produção'),
  ('0 duplicate <code>run_id</code> again before the release boots.',
   '0 <code>run_id</code> duplicado de novo antes do release subir.')),
]

DONE = ('Each run keeps exactly one <code>run_seeds</code> row: both seed writers return the existing seed, and the unique index on <code>run_id</code> is in production.',
        'Cada run fica com exatamente uma linha em <code>run_seeds</code>: os dois gravadores de seed devolvem o seed existente, e o índice único em <code>run_id</code> está em produção.')

FILES = [('back run seed writer and migration 1796400000000 (UQ_run_seeds_run_id)', False),
         ('worker run seed writer', False)]
