# Marketplace Payment System

## 1. Descrição do problema

A solução foca na parte de pagamento de um marketplace, com dois microsserviços principais e um front-end estático. O problema escolhido é como processar um pedido de checkout, delegar o processamento de pagamento e notificar o cliente de forma desacoplada e escalável.

## 2. Divisão em microsserviços

- `checkout_service`: responsável por receber pedidos de checkout, orquestrar o pagamento e enviar notificações.
- `payment_service`: responsável por processar pagamentos com diferentes métodos (PIX, Cartão de Crédito, Boleto).
- `frontend`: interface web mínima para simular um pedido de checkout.

## 3. Organização com Arquitetura Limpa

Cada microsserviço usa camadas claras:
- `domain`: entidades e modelos de negócio.
- `usecases`: regras de aplicação e casos de uso.
- `adapters`: interfaces para serviços externos e integração HTTP.
- `app`: camada de entrada, expõe API REST com FastAPI.

## 4. Aplicação de SOLID

- Single Responsibility: cada classe tem responsabilidade única, como `PaymentClient`, `NotificationFactory`, `CheckoutUseCase`.
- Open/Closed: novos métodos de pagamento podem ser adicionados sem mudar o uso do caso de uso.
- Liskov Substitution: diferentes estratégias de pagamento implementam a mesma interface `PaymentMethod`.
- Interface Segregation: adaptadores e notificadores expõem apenas os métodos necessários.
- Dependency Inversion: `CheckoutUseCase` depende de abstrações/objetos injetados como `PaymentClient`, não de implementações concretas.

## 5. Design Patterns aplicados

- Strategy: `payment_service` usa `PaymentMethod` e `payment_strategy_factory` para escolher o método de pagamento.
- Factory: `NotificationFactory` cria o notificador de e-mail, e `payment_strategy_factory` cria a estratégia de pagamento correta.
- Adapter: `PaymentClient` encapsula a chamada HTTP ao `payment_service`.
- Singleton: `Logger` implementa uma instância única para registrar eventos em cada serviço.

## 6. Evidências de Clean Code

- Nomes claros e significativos.
- Separação de responsabilidades.
- Camadas de arquitetura bem definidas.
- Código pequeno e funções objetivas.

## 7. Testes e BDD

- Testes unitários estão em `checkout_service/tests/` e `payment_service/tests/`.
- Cenários de comportamento usando BDD estão em `checkout_service/tests/features/checkout.feature`.
- O projeto já contempla TDD com testes que validam o caso de uso de checkout e as estratégias de pagamento.

## 8. Docker e execução

Executar localmente:

```powershell
docker compose up --build
```

Acesse o front-end em `http://localhost:8080`.

## 9. Deploy na nuvem

O repositório está organizado para deploy em Render. A publicação exige cadastro e link do projeto Render.

## 10. Observações

Este projeto oferece um front-end simples para demonstrar a experiência de checkout e a separação de responsabilidades entre microsserviços.
