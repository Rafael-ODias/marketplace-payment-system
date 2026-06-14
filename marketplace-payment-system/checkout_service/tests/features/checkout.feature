Feature: Checkout de marketplace
  Como cliente de um marketplace
  Quero enviar um pedido de checkout
  Para receber confirmação de pagamento e notificação por e-mail

  Scenario Outline: Checkout com pagamento válido
    Given que o cliente "<customer>" quer pagar R$ <amount> usando <method>
    When o checkout for processado
    Then o pagamento deve ser aprovado
    And uma notificação por email deve ser enviada

    Examples:
      | customer | amount  | method       |
      | Ana      | 150.00  | PIX          |
      | Maria    | 280.50  | CREDIT_CARD  |
      | Carlos   | 320.00  | BOLETO       |
