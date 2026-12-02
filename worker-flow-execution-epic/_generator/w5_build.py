# -*- coding: utf-8 -*-
import os as _os
_GEN = _os.path.dirname(_os.path.abspath(__file__))
_EPIC = _os.path.dirname(_GEN)

import sys
sys.path.insert(0, _GEN)
import tasklib, order
from TITLES_ALL import TITLES
import w5_b5, w5_a7, w5_b6, w5_b7, w5_e4, w6_c1, w6_c2, w5_a11, w5_a13, w5_a14, w5_a6b, w5_s6b, w5_e3b, w5_s8b, w5_s10, w5_s11, w5_s4b, w5_s9, w5_b7b, w5_e4b, w5_a9b, w5_e5b, w5_s8c, w5_a9c, w5_b4c, w5_b4d, w5_b4e, w5_b4f, w5_b4b, w5_a14b


def build(code, mod, vnum, glance_note=None, decisions=None, sec1=None, sec3=None):
    blocks = []
    blocks.append({'k': 'label', 'n': '1', 't': sec1})
    if getattr(mod, 'TABLE', None):
        blocks.append({'k': 'table', **mod.TABLE})
    n = 2
    if decisions:
        blocks.append({'k': 'label', 'n': str(n),
                       't': ('The decisions this task needs', 'As decisões que esta task precisa')})
        blocks.append({'k': 'prose', 't': mod.PROSE})
        blocks.extend(decisions)
        n += 1
    blocks.append({'k': 'label', 'n': str(n), 't': sec3})
    for p in mod.PARTS:
        blocks.append({'k': 'part', **p})

    T = {
        'code': code,
        'vnum': vnum,
        'title': mod.TITLE,
        'goal': mod.GOAL,
        'glance': mod.GLANCE,
        'lede': mod.LEDE,
        'blocks': blocks,
        'verif': mod.VERIF,
        'done': mod.DONE,
        'files': mod.FILES,
    }
    T.update(order.nav(code, TITLES))
    return tasklib.write(T)


SPECS = [
 ('B5', w5_b5, '4', w5_b5.DECISIONS if hasattr(w5_b5, 'DECISIONS') else None,
  ('Why the gate is the correctness condition', 'Por que o gate é a condição de corretude'),
  ('What the task does, in five parts', 'O que a task faz, em cinco partes')),
 ('A11', w5_a11, '3', None,
  ('The six classes, and which types fall in each', 'As seis classes, e quais tipos caem em cada uma'),
  ('What the task does, in nine parts', 'O que a task faz, em nove partes')),
 ('A13', w5_a13, '3', None,
  ('Who reads the Data Output, and what a workflow run gives them', 'Quem lê o Data Output, e o que um run de workflow entrega'),
  ('What the task does, in three parts', 'O que a task faz, em três partes')),
 ('A7', w5_a7, '4', w5_a7.DECISIONS,
  ('The changes the review asks for', 'As mudanças que a revisão pede'),
  ('What the task does, in six parts', 'O que a task faz, em seis partes')),
 ('A14', w5_a14, '4', [w5_a14.DEC_DERIVE],
  ('What the back&#x27;s loop holds today, and where each piece goes', 'O que o laço do back guarda hoje, e para onde vai cada peça'),
  ('What the task does, in three parts', 'O que a task faz, em três partes')),
 ('S6B', w5_s6b, '4', None,
  ('The four gaps, and what each becomes', 'As quatro brechas, e no que cada uma vira'),
  ('What the task does, in three parts', 'O que a task faz, em três partes')),
 ('E3B', w5_e3b, '4', None,
  ('What the browser receives, by replica count', 'O que o navegador recebe, por número de réplicas'),
  ('What the task does, in two parts', 'O que a task faz, em duas partes')),
 ('S8B', w5_s8b, '4', None,
  ('What runs once today, and what does not', 'O que roda uma vez hoje, e o que não roda'),
  ('What the task does, in three parts', 'O que a task faz, em três partes')),
 ('S10', w5_s10, '4', None,
  ('Where the OAuth state lives', 'Onde o estado do OAuth fica'),
  ('What the task does, in two parts', 'O que a task faz, em duas partes')),
 ('S11', w5_s11, '4', None,
  ('The three checks, and what each becomes', 'As três conferências, e no que cada uma vira'),
  ('What the task does, in three parts', 'O que a task faz, em três partes')),
 ('S4B', w5_s4b, '4', None,
  ('How the chain is counted, by replica count', 'Como a cadeia é contada, por número de réplicas'),
  ('What the task does, in two parts', 'O que a task faz, em duas partes')),
 ('S9', w5_s9, '4', None,
  ('The four paths, and what each becomes', 'Os quatro caminhos, e no que cada um vira'),
  ('What the task does, in three parts', 'O que a task faz, em três partes')),
 ('A6B', w5_a6b, '4', [w5_a6b.DEC_FATE],
  ('Why <code>webTrends</code> is still undecided', 'Por que o <code>webTrends</code> ainda está sem decisão'),
  ('What the task does, in three parts', 'O que a task faz, em três partes')),
 ('B6', w5_b6, '4', w5_b6.DECISIONS,
  ('Why these four are not activities', 'Por que estes quatro não são activities'),
  ('What the task does, in five parts', 'O que a task faz, em cinco partes')),
 ('B7', w5_b7, '4', [w5_b7.DEC_RESUME],
  ('Three consequences a workflow fixes for free', 'Três consequências que um workflow corrige de graça'),
  ('What the task does, in five parts', 'O que a task faz, em cinco partes')),
 ('B7B', w5_b7b, '4', None,
  ('The three gaps, and what each becomes', 'As três lacunas, e no que cada uma vira'),
  ('What the task does, in three parts', 'O que a task faz, em três partes')),
 ('E4B', w5_e4b, '4', None,
  ('What a scheduled run does today, and after', 'O que um run agendado faz hoje, e depois'),
  ('What the task does, in three parts', 'O que a task faz, em três partes')),
 ('A9B', w5_a9b, '4', w5_a9b.DECISIONS,
  ('What a back deploy does to a run in flight, before and after', 'O que um deploy do back faz com um run em andamento, antes e depois'),
  ('What the task does, in five parts', 'O que a task faz, em cinco partes')),
 ('E5B', w5_e5b, '4', None,
  ('The four alarms, and what each watches', 'Os quatro alarmes, e o que cada um vigia'),
  ('What the task does, in four parts', 'O que a task faz, em quatro partes')),
 ('S8C', w5_s8c, '4', None,
  ('What the database seed starts at boot, before and after', 'O que o seed do banco sobe no boot, antes e depois'),
  ('What the task does, in two parts', 'O que a task faz, em duas partes')),
 ('A9C', w5_a9c, '4', None,
  ('What a worker deploy does to an activity in flight, before and after', 'O que um deploy do worker faz com uma activity em andamento, antes e depois'),
  ('What the task does, in four parts', 'O que a task faz, em quatro partes')),
 ('B4C', w5_b4c, '4', None,
  ('What a placeholder becomes, by engine', 'No que um placeholder vira, por motor'),
  ('What the task does, in three parts', 'O que a task faz, em três partes')),
 ('B4D', w5_b4d, '4', None,
  ('Which order each path gives a Data Output, by engine', 'Que ordem cada caminho dá a um Data Output, por motor'),
  ('What the task does, in three parts', 'O que a task faz, em três partes')),
 ('B4E', w5_b4e, '4', None,
  ('Which seeds the purge deletes, before and after', 'Quais seeds o purge apaga, antes e depois'),
  ('What the task did, in two parts', 'O que a task fazia, em duas partes')),
 ('B4F', w5_b4f, '4', None,
  ('What each seed writer does, before and after', 'O que cada gravador de seed faz, antes e depois'),
  ('What the task does, in two parts', 'O que a task faz, em duas partes')),
 ('B4B', w5_b4b, '4', None,
  ('Where node data goes, before and after', 'Para onde vão os dados dos nós, antes e depois'),
  ('What the task does, in four parts', 'O que a task faz, em quatro partes')),
 ('A14B', w5_a14b, '4', None,
  ('What each memory operation costs, before and after', 'Quanto custa cada operação da memória, antes e depois'),
  ('What the task does, in four parts', 'O que a task faz, em quatro partes')),
 ('E4', w5_e4, '4', [w5_e4.DEC_BACKFILL],
  ('What Bull repeatables give today, and what Temporal Schedules add', 'O que os repeatables do Bull dão hoje, e o que o Temporal Schedules acrescenta'),
  ('What the task does, in four parts', 'O que a task faz, em quatro partes')),
 ('C1', w6_c1, '3', None,
  ('What gets deleted, and who owns each deletion', 'O que é apagado, e de quem é cada deleção'),
  ('What the task does, in seven parts', 'O que a task faz, em sete partes')),
 ('C2', w6_c2, '4', w6_c2.DECISIONS,
  ('The four pieces, and what each removal buys', 'As quatro peças, e o que cada remoção traz'),
  ('What the task does, in six parts', 'O que a task faz, em seis partes')),
]

W5_B5_DECISIONS = w5_b5.DECISIONS

if __name__ == '__main__':
    for code, mod, vnum, decs, sec1, sec3 in SPECS:
        print(build(code, mod, vnum, decisions=decs, sec1=sec1, sec3=sec3))
