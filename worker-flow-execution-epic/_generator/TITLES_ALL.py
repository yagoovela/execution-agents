# -*- coding: utf-8 -*-
TITLES = {'A1': ('One dispatch registry', 'Um registro de dispatch'), 'A2': ('Promote the finished modules and providers', 'Promover os módulos e provedores prontos'), 'A3': ('Reach the stranded worker modules', 'Alcançar os módulos encalhados no worker'), 'A4': ('Migrate <code>reportBuilder</code>', 'Migrar o <code>reportBuilder</code>'), 'A5': ('Migrate <code>imageGenerator</code>', 'Migrar o <code>imageGenerator</code>'), 'A6': ('Give the front-driven types server-side execution', 'Dar execução no servidor aos tipos só-front'), 'A7': ('Migrate <code>nodesBox</code> (Object Caller)', 'Migrar o <code>nodesBox</code> (Object Caller)'), 'A8': ('Move input extraction and OCR off the request path', 'Tirar extração de entrada e OCR do caminho da requisição'), 'A9': ('Outbound delivery as activities', 'Entrega de saída como activities'), 'B1': ('One reference per execution, not per node', 'Uma referência por execução, não por node'), 'B2': ('Decide code sharing, then extract the scheduler', 'Decidir compartilhamento de código, e extrair o scheduler'), 'B3': ('The consumer resolves its own input', 'O consumidor resolve a própria entrada'), 'B3B': ('Edge projection in the worker', 'Projeção das arestas no worker'), 'B4': ('Move the DAG loop into a Temporal workflow', 'Mover o laço do DAG para um workflow do Temporal'), 'B5': ('Turn on parallel dispatch', 'Ligar o dispatch paralelo'), 'B6': ('Control flow and sub-flows in the workflow', 'Controle de fluxo e sub-fluxos no workflow'), 'B7': ('Batch processing as a durable workflow', 'Processamento em lote como workflow durável'), 'C1': ('Retire the inline paths and the cross-node writes', 'Aposentar os caminhos inline e as escritas cross-node'), 'C2': ('Retire the legacy surfaces, and settle the prefetch question', 'Aposentar as superfícies legadas, e resolver a questão do prefetch'), 'C3': ('Fix the defects before they get ported', 'Corrigir os defeitos antes de serem portados'), 'D1': ('Developer documentation', 'Documentação para desenvolvedor'), 'D2': ('One machine-readable contract', 'Um contrato legível por máquina'), 'E1': ('Run observability when the worker owns the loop', 'Observabilidade de run quando o worker é dono do laço'), 'E2': ('Align cancellation with Temporal', 'Alinhar cancelamento com o Temporal'), 'E3': ('Make run notifications distributed', 'Tornar as notificações de run distribuídas'), 'S1': ('Depth ceiling and cycle detection for sub-flows', 'Teto de profundidade e detecção de ciclo em sub-fluxos'), 'S2': ('Size the database connections before adding workers', 'Dimensionar as conexões de banco antes de somar workers'), 'S3': ('A ceiling on what one run can spend', 'Um teto para o que um run pode gastar'), 'S4': ('Execution budget: per node, per run, per chain', 'Orçamento de execução: por node, por run, por cadeia'), 'S5': ('Authorise the claim check', 'Autorizar o claim check'), 'S6': ('An egress policy for user-controlled URLs', 'Uma política de egresso para URLs controladas pelo usuário'), 'S7': ('Authenticate and rate-limit the entry points', 'Autenticar e limitar as portas de entrada'), 'S8': ('One fire per schedule, one run per cron', 'Um disparo por agendamento, um run por cron'), 'A11': ('Give every node type an execution class', 'Dar uma classe de execução a todo tipo de node'), 'A13': ("The Data Output as the workflow's sink", 'O Data Output como destino final do workflow'), 'A14': ('Small Memory and chat under the workflow engine', 'Small Memory e chat no motor de workflow'), 'A6B': ('Decide <code>webTrends</code>', 'Decidir o <code>webTrends</code>'), 'S6B': ('Close the SSRF gaps the S6 check found', 'Fechar as brechas de SSRF que a verificação da S6 achou')}

TITLES.update({
 'A1B': ('Reconcile <code>basedOnType</code>', 'Reconciliar o <code>basedOnType</code>'),
 'A1C': ('Decide <code>voiceNode</code>', 'Decidir o <code>voiceNode</code>'),
 'A10': ('Route <code>clickup</code> through the worker', 'Rotear o <code>clickup</code> pelo worker'),
 'E5': ('Stop Redis evicting correctness state', 'Impedir o Redis de despejar estado de corretude'),
 'E4': ('Move user schedules onto Temporal Schedules', 'Mover os agendamentos do usuário para o Temporal Schedules'),
 'E3B': ('Deliver each worker event once, however many back replicas run', 'Entregar cada evento do worker uma vez, com quantas réplicas do back houver'),
 'S8B': ('Finish the schedule rollout and lock the last cron', 'Terminar o rollout dos agendamentos e travar o último cron'),
 'S10': ('Keep the MCP OAuth state where every back replica can read it', 'Guardar o estado do OAuth do MCP onde toda réplica do back consiga ler'),
 'S11': ("Size the database and the boot for the back's replica ceiling", 'Dimensionar o banco e o boot para o teto de réplicas do back'),
 'B7B': ('Batch rows keep chat memory, a retried prepare writes once, and workflow runs keep their log steps', 'Linhas de lote mantêm a memória do chat, um prepare repetido grava uma vez, e runs de workflow mantêm os passos no log'),
 'E4B': ('Scheduled runs on Temporal Schedules finish through the back', 'Runs agendados no Temporal Schedules terminam pelo back'),
 'A9B': ('An async API run survives a back deploy, or ends with one outcome', 'Um run de API assíncrono sobrevive a um deploy do back, ou termina com um só resultado'),
 'E5B': ('Alert before the prod Redis fills, gets slow or runs out of CPU', 'Alertar antes de o Redis de prod encher, ficar lento ou ficar sem CPU'),
 'S8C': ('Run the schedule reconcile once per back task', 'Rodar o reconcile dos agendamentos uma vez por task do back'),
 'A9C': ('A worker that stops mid-activity does not fail the run', 'Um worker que para no meio de uma activity não derruba o run'),
 'B4C': ('Placeholder substitution on the workflow path', 'Substituição de placeholders no caminho do workflow'),
 'B4D': ('Source order parity on the workflow path', 'Paridade da ordem das fontes no caminho do workflow'),
 'B4E': ("Delete every run seed after its run's retention", 'Apagar todo seed de run depois da retenção da run'),
 'B4F': ('Keep each run to exactly one run seed', 'Manter cada run com exatamente um seed'),
 'B4B': ('Keep node data out of Temporal history (slim run seed)', 'Tirar os dados dos nós do histórico do Temporal (seed enxuto)'),
 'A14B': ('Store Small Memory entries as rows', 'Guardar as entradas da Small Memory como linhas'),
 'S4B': ('One chain budget across back replicas', 'Um orçamento de cadeia entre as réplicas do back'),
 'S9': ('Refuse a third-party credential the executing user cannot reach', 'Recusar uma credencial de terceiro que o usuário da execução não alcança'),
})

# A page title shorter than its spec title is accepted only when it is listed here, with
# the spec title it shortens, word for word. When the spec title changes, this entry no
# longer matches and reconcile_facts.py fails, so the short title is looked at again.
SHORT_TITLES = {
 'A5': 'Migrate `imageGenerator` over a shareable image provider layer',
 'A10': 'Route the ClickUp provider through the worker',
 'B2': 'Decide code sharing, then extract the scheduler and the substitution service',
 'B4': 'Move the DAG loop into a Temporal workflow, sequential first',
 'D2': 'One machine-readable contract, and guidance an agent can trust',
 'E2': 'Align cancellation with Temporal instead of porting the poller',
 'E3': 'Make run notifications distributed, and unify the two paths',
 'E5': 'Stop Redis being allowed to evict correctness state',
 'S3': 'A ceiling on what one run can spend, and on how much of the fleet one tenant can hold',
}

# A task that has a STATUS.md row but no page of its own, and the page that covers it.
# Keys are the STATUS.md code without its dot (B3.1 -> B31). A split task (A5b) must be
# named on the page that covers it; a ClickUp subtask (B3.1) needs only the parent page.
NO_PAGE = {
 'A5B': 'A5',
 'B31': 'B3',
 'B32': 'B3',
 'B33': 'B3',
 'B3B1': 'B3B',
 'A112': 'A11',
}

# A spec whose D<n> labels are its own decisions, not the epic's (PLAN.md section 7), and why.
# The page freshness check does not ask the covering page to cite them.
LOCAL_DECISIONS = {
 'A112': 'A11.2 numbers its own decisions D1 to D21; they are not the epic decisions of the same number',
 'A14': 'A14 numbers its own decisions A14-D1 to A14-D15 since its re-specification of 2026-11-23; it cites no epic decision',
 'B4D': 'B4d numbers its own decisions B4d-D1 and B4d-D2; it cites no epic decision',
}

# A task that has a page but no spec file, and why.
NO_SPEC = {
 'B4E': 'Workflow has no spec file: B4e was absorbed by B4b on 2026-11-27, and its STATUS.md row and DELIVERY-PLAN.md row are its record',
 'B4F': 'Workflow has no spec file: the STATUS.md row and the DELIVERY-PLAN.md row are its record',
}
