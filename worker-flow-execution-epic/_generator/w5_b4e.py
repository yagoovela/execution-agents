# -*- coding: utf-8 -*-
TITLE = ("Delete every run seed after its run's retention",
         'Apagar todo seed de run depois da retenção da run')

GOAL = ('Shipped inside B4b on 2026-12-03: <b>absorbed by B4b</b> on 2026-11-27, which adds <code>run_seeds.closed_at</code>, written when the run finishes, and purges from it.',
        'Entregue dentro da B4b em 03/12/2026: <b>absorvida pela B4b</b> em 27/11/2026, que cria <code>run_seeds.closed_at</code>, gravada quando a run termina, e faz o purge a partir dela.')

GLANCE = [
 ('crit', ('Gap','Lacuna'), ('Seeds that are never deleted','Seeds que nunca são apagados'),
  ('On dev, 201 of 359 seeds would never be deleted by B4b&#x27;s first purge. On <code>main</code> nothing deletes <code>run_seeds</code>.',
   'No dev, 201 de 359 seeds nunca seriam apagados pelo primeiro purge da B4b. No <code>main</code> nada apaga <code>run_seeds</code>.')),
 ('dep', ('Absorbed by','Absorvida por'), ('B4b','B4b'),
  ('Its rules move into B4b&#x27;s plan. Ships on the release branch with B4b.',
   'As regras passam para o plano da B4b. Sobe no branch de release junto com a B4b.')),
 ('wave', ('Wave','Onda'), ('Wave 5','Onda 5'),
  ('Added on 2026-11-27 while planning B4d, absorbed the same day.',
   'Adicionada em 27/11/2026 durante o planejamento da B4d, absorvida no mesmo dia.')),
 ('ship', ('Shape','Formato'), ('No work of its own','Sem trabalho próprio'),
  ('The card has no work of its own; B4b carried it to production.',
   'O card não tem trabalho próprio; a B4b o levou à produção.')),
]

LEDE = (
 '<p>B4b&#x27;s seed purge first deleted a seed only when its <code>space_run_logs</code> row was closed, and that row exists only for spaces with logging on and for runs that are not manual or chatbot: on dev, 201 of 359 seeds would never be deleted. B4e widened the rule. It was absorbed by B4b the same day.</p>',
 '<p>O purge de seeds da B4b apagava um seed só quando a linha dele em <code>space_run_logs</code> estava fechada, e essa linha só existe em espaços com log ligado e em runs que não são manuais nem de chatbot: no dev, 201 de 359 seeds nunca seriam apagados. A B4e ampliou a regra. Foi absorvida pela B4b no mesmo dia.</p>')

TABLE = dict(
 head=[('Seed','Seed'),('First B4b purge','Primeiro purge da B4b'),('With the B4e rules','Com as regras da B4e')],
 rows=[
  [('Run with a closed <code>space_run_logs</code> row','Run com linha fechada em <code>space_run_logs</code>'),
   {'t':('Deleted','Apagado'),'pill':'ok'},{'t':('Deleted','Apagado'),'pill':'ok'}],
  [('Run closed in <code>flows_logs</code> or through its parent run','Run fechada em <code>flows_logs</code> ou pela run pai'),
   {'t':('Never deleted','Nunca apagado'),'pill':'weak'},{'t':('Deleted','Apagado'),'pill':'ok'}],
  [('No close marker','Sem marcador de fechamento'),
   {'t':('Never deleted','Nunca apagado'),'pill':'weak'},{'t':('Deleted 7 days after it was created','Apagado 7 dias depois de criado'),'pill':'ok'}],
 ])

PARTS = [
{'n':'1','title':('The purge reads every close marker','O purge lê todo marcador de fechamento'),
 'loc':('B4b seed purge','purge de seeds da B4b'),
 'purpose':('The purge takes the close from <code>space_run_logs</code>, <code>flows_logs</code> or the parent run.',
            'O purge passa a ler o fechamento de <code>space_run_logs</code>, <code>flows_logs</code> ou da run pai.'),
 'body':('<p>B4b adds <code>run_seeds.closed_at</code>, written when the run finishes, and purges from it.</p>',
         '<p>A B4b cria <code>run_seeds.closed_at</code>, gravada quando a run termina, e faz o purge a partir dela.</p>'),
 'ba':(('A seed without a closed <code>space_run_logs</code> row is never deleted.','Um seed sem linha fechada em <code>space_run_logs</code> nunca é apagado.'),
       ('Every seed is deleted after its run&#x27;s retention.','Todo seed é apagado depois da retenção da run.'))},

{'n':'2','title':('A fallback for seeds with no close marker','Uma saída para seeds sem marcador de fechamento'),
 'loc':('B4b seed purge','purge de seeds da B4b'),
 'purpose':('A seed with no close marker is deleted 7 days after it was created.',
            'Um seed sem marcador de fechamento é apagado 7 dias depois de criado.'),
 'body':('<p>This rule moved into B4b&#x27;s plan with the others.</p>',
         '<p>Esta regra passou para o plano da B4b junto com as outras.</p>'),
 'ba':(('A seed with no close marker stays forever.','Um seed sem marcador de fechamento fica para sempre.'),
       ('It is deleted 7 days after it was created.','Ele é apagado 7 dias depois de criado.'))},
]

VERIF = [
 (False, ('Verified under B4b','Verificada na B4b'),
  ('The rules are verified with B4b&#x27;s purge, on the release branch.',
   'As regras são verificadas com o purge da B4b, no branch de release.')),
]

DONE = ('Shipped inside B4b on 2026-12-03 (absorbed on 2026-11-27).',
        'Entregue dentro da B4b em 03/12/2026 (absorvida em 27/11/2026).')

FILES = [('see B4b (run_seeds.closed_at and the seed purge)', False)]
