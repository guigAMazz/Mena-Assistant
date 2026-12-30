# Mena Assistant
---

O Mena Assistant é um projeto amador de assistente de Desktop desenvolvido por um estudante brasileiro que tem como objetivo facilitar o uso do computador. O projeto integra um sistema de controle do computador por meio de gestos, comandos de voz e um locutor que te responde, deixando a navegação pela interface mais fácil e intuitiva.
Mena está em sua primeira versão ainda mas já apresenta um potencial enorme de crescimento e influência. Além de ser divertido de usar, se melhor construído, pode ser uma opção viável para pessoas com deficiências que não consigam usar confortavelmente um computador ou para pessoas que apenas tenham dificuldades em usar a máquina.

O projeto foi desenvolvido totalmente em Python e integra várias bibliotecas diferentes que fazem ele funcioanr como deveria. Entre elas, estão inclusas a PySide6, OpenCV, mediapipe, Vosk, PiperVoice etc. Com esses modelos fica muito mais fácil  

O projeto é apenas um teste e não apresenta perfeito estado. Não confie totalmente para tarefas importantes



## Funcionalidades

#### Controle por gestos
A principal diferença do projeto permite ao usuário controlar o cursor do computador com a mão, podendo clicar e rolar páginas sem tocar em nada. Acontece por meio da leitura da webcam identificando a mão de quem está manipulando o cursor e mexendo ele conforme os comandos enviados por meio das suas próprias mãos. 
Aqui está uma lista dos gestos disponíveis:
- Movimento do cursor pela tela usando a ponta do indicador (ativado automaticamente)
- Clique esquerdo no toque do indicador com o polegar
- Clique direito no toque do médio com o polegar
- Scroll para baixo abaixando o indicador enquanto mantém o polegar encostado na primeira dobra do anelar
- Scroll para cima abaixando o médio enquanto mantém o polegar encostado na primeira dobra do anelar 

**Nota:** é preciso possuir uma webcam nativa para ter acesso a essa funcionalidade

#### Comandos de voz
Possibilita ao usuário controlar sistemas do computador e pedir informações apenas falando com a máquina. Por exemplo, se quiser saber o horário apenas diga em voz alta "hora", ou "que horas são?", e uma voz nativa te responderá. É possível pelo uso de um modelo pré-treinado que identifica o português brasileiro (Vosk) e transcreve sua fala em texto, possibilitando o computador a compreender o que você quis dizer e responder ao seu comando usando uma voz escolhida pelo próprio usuário. Além disso, o assistente usa um sistema de identificação inteligente, tornando os comandos mais flexíveis e naturais. Por exemplo: se você disser "abrir navegador", ou "abra o navegador", o porgrama reconhecerá o mesmo comando: abrir o navegador.
Comandos por voz disponíveis:
- Mudar o volume do computador
- Abrir aplicativos
- Informar horário
- Maximizar e minimizar janelas abertas
- Etc.

**Nota:** os comandos por voz podem ser bem incorretos por causa do modelo de reconhecimento não ser tão bom. Por isso, será um pouco difícil se acostumar com eles no início. Tente falar alto e claro.

#### Locutor nativo
Outro diferencial do Mena é a presença de um locutor nativo que te auxilia e responde seus comandos por voz. Estão presentes 6 vozes diferentes que podem ser escolhidas pelo usuário de acordo com sua preferência. Tente falar "horas, por favor", e ele te responderá com o horário atual. Foi implementado pelo uso da biblioteca PiperTTS e usando modelos já prontos de vozes brasileiras. 



## Tecnologias usadas
Como dito antes, o projeto inteiro foi desenvolvido em Python, umamlinguagem de programação de propósito geral, gratuita e de código aberto, famosa por ter um código fácil de ler e escrever. É muito usada na área de IA e Machine Learning, exatamente o que uso no Mena, por isso escolhi ela para desenvolver o assistente. Por isso, tudo que usei para fazer o projeto são bibliotecas do Python, que são conjuntos de códigos prontos (funções, classes e objetos reutilizáveis) que evitam que você "reinvente a roda" para tarefas comuns e/ou tarefas impossíveis de serem programadas no computador de casa. 

- **OpenCV e MediaPipe:** usadas para a funcionalidade de gestos. _OpenCV_ é usada para capturar a imagem da webcam e o _MediaPipe_ (desenvolvida pela própria google) para identificar a mão e compartilhar posicionamentos dos dedos com o programa.

- **Vosk:** usado para a identificação de falas pelo microfone do computador. Por meio de um modelo pré-treinado de acesso gratuito, transcreve frases em textos manipuláveis. 

- **PiperTTS e pygame:** usadas para criar e reproduzir as falas do locutor nativo. O _PiperTTS_ cria um arquivo de áudio usando um modelo pré-treinado disponível para download pela internet e o _pygame_ o reproduz. 

- **PySide6:** é o Qt6 para Python. Foi usada para criar a interface do assistente, com seus estilos, botões etc. Cria telas gráficas que funcionam como um site HTML com CSS.


Essas são as principais bibliotecas usadas. Entre as demais estão: _sounddevice_ para ter acesso ao seu microfone, _threading_ e _queue_ para deixar que rodos os sistemas funcionem ao mesmo tempo, _pyautogui_ para controlar o cursor e sistemas do computador etc.


## Pré-requisitos
Para ter seu Mena Assistant rodando perfeitamente sem ter problemas com travamento ou uso excessivo da CPU, é preciso ter esses pré-requisitos em seu computador:

- 8GB de memória RAM ou mais
- Windows 10 ou 11 (não é suportado por Linux, Macbook ou outro OS)
- Processador Intel Core i3 ou AMD Ryzen 3 ou superior
- Pelo menos 2GB de armazenamento disponível
- Webcam funcional (você ainda consegue usar os comandos por voz sem webcam mas fica sem os gestos)
- Microfone a alto-falantes funcionais (você ainda consegue usar os gestos sem esses dois mas fica sem os comandos por voz)

**Nota:** o programa precisa ter acesso à sua Webcam e ao seu microfone. NENHUMA IMAGEM OU ÁUDIO É COLETADO OU USADO PARA QUAISQUER FINS



## Instalação e utilização

#### Como instalar?
Para instalar e usar o Mena, siga os passos abaixo:

1. Acesse o site do projeto no link https://mena-assistant.guigamazz.workers.dev/ para instalar a versão mais recente ou acesse os Releases desse repositório para ter a lista dos instaladores de versões anteriores
2. Baixe o arquivo `Mena-x.x.x-Setup.exe`
3. Abra o instalador e siga as instruções e passos para a instalação. Salve a pasta principal em um local que você irá lembrar depois
4. Abra o aplicativo Mena Assistant na pasta principal, salva no diretório escolhido anteriormente
5. Siga os passos de configurações iniciais antes de usar o assistente
6. Feche e reabra o aplicativo com as configurações já salvas para começar a trabalhar com o Mena
7. Pronto! O Mena já está funcionando no seu computador

#### Como utilizar?
Você pode ver todos os comandos disponíveis e como utilizar cada um no link https://mena-assistant.guigamazz.workers.dev/usage. Mais dicas e tutoriais serão lançados em breve.


## Informações adicionais
**Versão:** 1.0.1 
**Data:** 29/12/2026

**Desenvolvedor:** Guilherme Mazzeo
