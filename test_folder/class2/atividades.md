# Atividades de Fixação — Leitura de Encoder

## Objetivos Identificados

- Configurar o periférico **PCNT** para decodificação de sinais em quadratura.
- Compreender o funcionamento do **glitch filter** para mitigação de bouncing mecânico.
- Interpretar a interação entre **interrupções de hardware (ISR)** e tarefas do **FreeRTOS**.
- Utilizar **Filas (Queues)** para comunicação segura entre contextos concorrentes.
- Analisar decisões de implementação envolvendo hardware dedicado versus processamento por CPU.

---

## Tipos de Atividade Selecionados

1. Análise de código
2. Diagnóstico de comportamento do sistema
3. Solução de problema técnico (debug)
4. Engenharia reversa de implementação
5. Análise de configuração e efeitos operacionais

---

## Atividades Avaliativas

---

TIPO: MULTICHOICE  
NOME: Q.1 - Função do PCNT na arquitetura do projeto  
ID: U1_Q1  
ENUNCIADO:
Durante o projeto, optou-se pelo uso do periférico PCNT em vez de implementar a leitura do encoder via polling ou interrupções GPIO tradicionais. Considerando o funcionamento descrito no código e na contextualização, qual é a principal justificativa técnica dessa escolha?

[OPÇÃO] O PCNT executa a decodificação de quadratura diretamente em hardware, reduzindo o uso da CPU.
[NOTA: 100%]
FEEDBACK: Correto. O periférico PCNT realiza contagem incremental/decremental em hardware, permitindo que a CPU permaneça livre para outras tarefas e evitando sobrecarga causada por polling ou múltiplas interrupções.

[OPÇÃO] O PCNT aumenta a frequência de clock do encoder, melhorando a resolução da leitura.
[NOTA: 0%]
FEEDBACK: Incorreto. O PCNT não altera características físicas do encoder nem sua frequência; ele apenas processa os sinais recebidos.

[OPÇÃO] O PCNT substitui completamente o uso do FreeRTOS para comunicação entre tarefas.
[NOTA: 0%]
FEEDBACK: Incorreto. O PCNT apenas realiza a contagem em hardware. A comunicação entre interrupções e tarefas continua sendo feita via mecanismos do FreeRTOS, como filas.

---

TIPO: MULTICHOICE  
NOME: Q.2 - Papel do Glitch Filter  
ID: U1_Q2  
ENUNCIADO:
Observe a configuração abaixo:

```c
pcnt_glitch_filter_config_t filter_config = {
    .max_glitch_ns = 1000,
};
pcnt_unit_set_glitch_filter(pcnt_unit, &filter_config);
```

Qual comportamento é esperado caso essa configuração seja removida em um encoder mecânico real?

[OPÇÃO] O contador poderá registrar pulsos extras devido ao bouncing dos contatos mecânicos.
[NOTA: 100%]
FEEDBACK: Correto. Encoders mecânicos geram oscilações rápidas (bouncing). Sem o filtro, pulsos curtos são interpretados como eventos válidos, causando contagens incorretas.

[OPÇÃO] O encoder deixará de funcionar porque o PCNT exige obrigatoriamente o filtro habilitado.
[NOTA: 0%]
FEEDBACK: Incorreto. O filtro é opcional; o sistema continuará funcionando, porém com menor confiabilidade na leitura.

[OPÇÃO] O sistema passará a consumir menos CPU porque menos verificações são realizadas.
[NOTA: 0%]
FEEDBACK: Incorreto. O filtro opera em hardware e não representa carga significativa de CPU. Sua remoção não reduz processamento relevante.

---

TIPO: MULTICHOICE
NOME: Q.3 - Comunicação ISR → Task via Queue
ID: U1_Q3
ENUNCIADO:
Na callback do PCNT é utilizada a função:

```c
xQueueSendFromISR(queue, &(edata->watch_point_value), &high_task_wakeup);
```

Por que essa função específica é utilizada em vez de xQueueSend()?

[OPÇÃO] Porque xQueueSendFromISR() é segura para execução dentro de interrupções.
[NOTA: 100%]
FEEDBACK: Correto. Funções padrão de fila podem bloquear ou acessar recursos não seguros em ISR. A versão FromISR foi projetada para execução em contexto de interrupção.

[OPÇÃO] Porque xQueueSend() só pode enviar dados do tipo ponteiro.
[NOTA: 0%]
FEEDBACK: Incorreto. Ambas podem enviar qualquer tipo de dado configurado na fila. A diferença está no contexto seguro de execução.

[OPÇÃO] Porque xQueueSendFromISR() executa mais rápido independentemente do contexto.
[NOTA: 0%]
FEEDBACK: Incorreto. O objetivo não é desempenho absoluto, mas segurança e previsibilidade em interrupções.

---

TIPO: MULTICHOICE
NOME: Q.4 - Lógica de Watch Points e Eventos
ID: U1_Q4
ENUNCIADO:
Considere o trecho:

```c
int watch_points[] = {-100, -50, 0, 50, 100};
```

Qual é o efeito prático desses valores dentro da arquitetura do sistema?

[OPÇÃO] Eles definem valores específicos do contador que disparam eventos enviados pela interrupção para a fila.
[NOTA: 100%]
FEEDBACK: Correto. Watch points funcionam como gatilhos de hardware: quando o contador atinge esses valores, a ISR é executada e envia o dado para a fila.

[OPÇÃO] Eles limitam fisicamente o giro do encoder.
[NOTA: 0%]
FEEDBACK: Incorreto. O encoder continua girando livremente; os watch points apenas monitoram valores do contador interno.

[OPÇÃO] Eles determinam a frequência de leitura do encoder pela CPU.
[NOTA: 0%]
FEEDBACK: Incorreto. A frequência de leitura não depende dos watch points, mas da lógica da tarefa principal e das interrupções geradas.

---

TIPO: MULTICHOICE
NOME: Q.5 - Comportamento do Loop Principal
ID: U1_Q5
ENUNCIADO:
Analise o trecho do loop principal:

```c
if (xQueueReceive(queue, &event_count, pdMS_TO_TICKS(1000))) {
    ESP_LOGI(TAG, "Watch point event, count: %d", event_count);
} else {
    pcnt_unit_get_count(pcnt_unit, &pulse_count);
}
```

Qual é o objetivo arquitetural dessa lógica?

[OPÇÃO] Priorizar eventos gerados por hardware e, na ausência deles, consultar o estado atual do contador.
[NOTA: 100%]
FEEDBACK: Correto. A tarefa bloqueia aguardando eventos importantes. Caso não ocorram, realiza leitura direta do hardware, garantindo atualização periódica do sistema.

[OPÇÃO] Garantir que o contador seja lido apenas quando a fila estiver cheia.
[NOTA: 0%]
FEEDBACK: Incorreto. A leitura ocorre quando não há eventos dentro do tempo limite, não dependendo do estado de ocupação da fila.

[OPÇÃO] Reiniciar automaticamente o contador após cada timeout.
[NOTA: 0%]
FEEDBACK: Incorreto. Nenhuma operação de reset é executada nesse trecho; apenas leitura do valor atual.