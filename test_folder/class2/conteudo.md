**Projeto: Leitura de Encoder**

**Os objetivos desse projeto são:**

- **Configurar** o periférico PCNT para decodificação de quadratura, estabelecendo filtros de ruído mecânico e ações de contagem baseadas em borda e nível lógico.
- **Interpretar** o fluxo de dados entre interrupções de hardware e tarefas principais por meio da implementação de Filas (*Queues*) do FreeRTOS.

**Contextualização**

*Encoders Rotativos e Sinais em Quadratura*

Um Encoder Rotativo (como o modelo EC11) é um dispositivo eletromecânico que converte a posição angular do seu eixo em sinais digitais. Diferente de um potenciômetro, que possui um limite de giro e gera um sinal analógico, o encoder gira “infinitamente”.

Para determinar a direção do giro (horário ou anti-horário), o encoder utiliza dois canais de saída (A e B). Esses canais geram pulsos defasados em 90 graus, fenômeno conhecido como sinal em quadratura. Analisando qual sinal sobe primeiro (Borda de Subida) em relação ao estado do outro pino, o microcontrolador consegue saber exatamente a direção do movimento.

*O Periférico PCNT (Pulse Counter)*

Monitorar os canais A e B via *Polling* ou mesmo por *Interrupções Comuns* em altas velocidades consumiria muitos recursos da CPU. Para resolver isso, o ESP32 possui um periférico de hardware dedicado chamado PCNT ****(Pulse Counter).

- **Autonomia:** O PCNT decodifica sinais em quadratura e incrementa ou decrementa contadores fisicamente em hardware, sem intervenção da CPU.
- **Filtro de Ruído (*Glitch Filter*):** Como os encoders mecânicos sofrem de *bouncing* (trepidação dos contatos), o PCNT possui um filtro em hardware que ignora pulsos muito curtos, garantindo uma leitura limpa.

*Comunicação Segura com Filas (Queues) no FreeRTOS*

Neste projeto, explora-se uma nova estrutura do FreeRTOS: as Filas (*Queues*). Enquanto a *Notificação de Tarefa* serve apenas para avisar que algo aconteceu, a *Fila* permite trafegar dados de forma segura entre uma Interrupção (ISR) e a tarefa principal. Se o encoder atingir múltiplos pontos rapidamente, os valores são enfileirados e a tarefa principal os consome um a um, garantindo que nenhuma informação seja perdida.

**Análise do código**

*Criação de projeto*

1. Crie um novo projeto baseado no rotary_encoder dentro do ESP-IDF Examples, localizado no submenu peripherals e, dentro dele, a categoria pcnt
2. Escoha um nome para o projeto, o caminho onde ele será salvo, qual o Chip Target, qual modelo de Board e clique no botão de Criar Projeto

*Inclusão de Bibliotecas*

Importam-se as bibliotecas de sistema, as ferramentas do FreeRTOS (agora incluindo queue.h) e o driver específico do contador de pulsos (pulse_cnt.h).

*#include* "sdkconfig.h"

*#include* "freertos/FreeRTOS.h"

*#include* "freertos/task.h"

*#include* "freertos/queue.h"

*#include* "esp_log.h"

*#include* "driver/pulse_cnt.h"

*#include* "driver/gpio.h"

*#include* "esp_sleep.h"

*Definições e Limites*

Definem-se os pinos conectados ao encoder e os limites matemáticos do contador. Se o contador passar de 100 ou cair abaixo de -100, ele pode disparar eventos específicos ou zerar.

*static* *const* *char* ***TAG *=* "example";

*#define* EXAMPLE_PCNT_HIGH_LIMIT 100

*#define* EXAMPLE_PCNT_LOW_LIMIT  *-*100

*#define* EXAMPLE_EC11_GPIO_A 0

*#define* EXAMPLE_EC11_GPIO_B 2

*Callback do PCNT*

Esta função é executada pelo hardware sempre que o contador atinge um "ponto de observação" predefinido. A função insere o valor alcançado na Fila usando xQueueSendFromISR, que é uma função segura para uso dentro de interrupções.

*static* *bool* example_pcnt_on_reach(pcnt_unit_handle_t *unit*, *const* pcnt_watch_event_data_t **edata*, *void* **user_ctx*)

{

BaseType_t high_task_wakeup;

QueueHandle_t queue *=* (QueueHandle_t)user_ctx;

*// send event data to queue, from this interrupt callback*

xQueueSendFromISR(queue, *&*(edata->watch_point_value), *&*high_task_wakeup);

*return* (high_task_wakeup *==* pdTRUE);

}

*Configuração da Unidade PCNT e Filtro*

Na função principal, é inicializada a unidade controladora e configura-se o filtro de ruído mecânico. Pulsos com duração inferior a 1000 nanossegundos serão classificados como ruído e ignorados.

*void* app_main(*void*)

{

ESP_LOGI(TAG, "install pcnt unit");

pcnt_unit_config_t unit_config *=* {

.high_limit *=* EXAMPLE_PCNT_HIGH_LIMIT,

.low_limit *=* EXAMPLE_PCNT_LOW_LIMIT,

};

pcnt_unit_handle_t pcnt_unit *=* NULL;

ESP_ERROR_CHECK(pcnt_new_unit(*&*unit_config, *&*pcnt_unit));

ESP_LOGI(TAG, "set glitch filter");

pcnt_glitch_filter_config_t filter_config *=* {

.max_glitch_ns *=* 1000,

};

ESP_ERROR_CHECK(pcnt_unit_set_glitch_filter(pcnt_unit, *&*filter_config));

*Configuração dos Canais (Quadratura)*

O PCNT necessita saber como reagir às transições. Configura-se um canal principal (A) que atua nas bordas e avalia o nível do canal B. O segundo canal (B) atua nas bordas avaliando o nível do canal A. Isso instrui o hardware a incrementar ou decrementar de acordo com a lógica de quadratura.

ESP_LOGI(TAG, "install pcnt channels");

pcnt_chan_config_t chan_a_config *=* {

.edge_gpio_num *=* EXAMPLE_EC11_GPIO_A,

.level_gpio_num *=* EXAMPLE_EC11_GPIO_B,

};

pcnt_channel_handle_t pcnt_chan_a *=* NULL;

ESP_ERROR_CHECK(pcnt_new_channel(pcnt_unit, *&*chan_a_config, *&*pcnt_chan_a));

pcnt_chan_config_t chan_b_config *=* {

.edge_gpio_num *=* EXAMPLE_EC11_GPIO_B,

.level_gpio_num *=* EXAMPLE_EC11_GPIO_A,

};

pcnt_channel_handle_t pcnt_chan_b *=* NULL;

ESP_ERROR_CHECK(pcnt_new_channel(pcnt_unit, *&*chan_b_config, *&*pcnt_chan_b));

ESP_LOGI(TAG, "set edge and level actions for pcnt channels");

ESP_ERROR_CHECK(pcnt_channel_set_edge_action(pcnt_chan_a, PCNT_CHANNEL_EDGE_ACTION_DECREASE, PCNT_CHANNEL_EDGE_ACTION_INCREASE));

ESP_ERROR_CHECK(pcnt_channel_set_level_action(pcnt_chan_a, PCNT_CHANNEL_LEVEL_ACTION_KEEP, PCNT_CHANNEL_LEVEL_ACTION_INVERSE));

ESP_ERROR_CHECK(pcnt_channel_set_edge_action(pcnt_chan_b, PCNT_CHANNEL_EDGE_ACTION_INCREASE, PCNT_CHANNEL_EDGE_ACTION_DECREASE));

ESP_ERROR_CHECK(pcnt_channel_set_level_action(pcnt_chan_b, PCNT_CHANNEL_LEVEL_ACTION_KEEP, PCNT_CHANNEL_LEVEL_ACTION_INVERSE));

*Pontos de Observação (Watch Points) e Registro*

Define-se quais valores devem disparar interrupções. Cria-se a Fila (xQueueCreate) com espaço para 10 mensagens do tipo inteiro, e associa-se a fila à função de Callback definida no Passo 3. Em seguida, a unidade é habilitada.

ESP_LOGI(TAG, "add watch points and register callbacks");

*int* watch_points*[]* *=* {EXAMPLE_PCNT_LOW_LIMIT, *-*50, 0, 50, EXAMPLE_PCNT_HIGH_LIMIT};

*for* (*size_t* i *=* 0; i *<* *sizeof*(watch_points) */* *sizeof*(watch_points[0]); i*++*) {

ESP_ERROR_CHECK(pcnt_unit_add_watch_point(pcnt_unit, watch_points[i]));

}

pcnt_event_callbacks_t cbs *=* {

.on_reach *=* example_pcnt_on_reach,

};

QueueHandle_t queue *=* xQueueCreate(10, *sizeof*(*int*));

ESP_ERROR_CHECK(pcnt_unit_register_event_callbacks(pcnt_unit, *&*cbs, queue));

ESP_LOGI(TAG, "enable pcnt unit");

ESP_ERROR_CHECK(pcnt_unit_enable(pcnt_unit));

ESP_LOGI(TAG, "clear pcnt unit");

ESP_ERROR_CHECK(pcnt_unit_clear_count(pcnt_unit));

ESP_LOGI(TAG, "start pcnt unit");

ESP_ERROR_CHECK(pcnt_unit_start(pcnt_unit));

*O Laço Principal (Consumo da Fila)*

No loop, a função xQueueReceive bloqueia a tarefa por até 1000 milissegundos (pdMS_TO_TICKS(1000)) aguardando dados da interrupção. Se o encoder atingir um *watch point*, o valor entra na fila e é impresso imediatamente. Caso a fila continue vazia após o tempo limite (Timeout), a leitura do contador atual é solicitada diretamente ao hardware e exibida.

*int* pulse_count *=* 0;

*int* event_count *=* 0;

*while* (1) {

*if* (xQueueReceive(queue, *&*event_count, pdMS_TO_TICKS(1000))) {

ESP_LOGI(TAG, "Watch point event, count: %d", event_count);

} *else* {

ESP_ERROR_CHECK(pcnt_unit_get_count(pcnt_unit, *&*pulse_count));

ESP_LOGI(TAG, "Pulse count: %d", pulse_count);

}

}

}

*Conectar o encoder*

Faça a conexão entre os pinos de alimentação e de sinal entre o encoder e o ESP32.

*Desafios Práticos*

1. **Manipulação de Fila e Limites:**
    - Modifique o vetor watch_points para conter pontos de observação a cada 25 unidades em vez de 50. Compile e observe no terminal se o volume de eventos notificados preenche a fila adequadamente durante giros rápidos.
2. **Filtragem de Ruído Físico:**
    - Comente a linha ESP_ERROR_CHECK(pcnt_unit_set_glitch_filter(...)); desativando o filtro de hardware. Realize movimentos no encoder e analise o comportamento do contador no terminal. Relate como a ausência do filtro afeta a precisão da contagem de passos devido ao *bouncing*.
3. **Aceleração de Resposta:**
    - Na função xQueueReceive(), altere o parâmetro de Timeout de pdMS_TO_TICKS(1000) para pdMS_TO_TICKS(100). Observe como o terminal passará a imprimir a contagem parcial mais frequentemente quando o encoder não estiver em pontos de observação estabelecidos.