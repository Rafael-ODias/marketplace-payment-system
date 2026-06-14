const responseArea = document.getElementById('response');
const submit = document.getElementById('submit');

submit.addEventListener('click', async () => {
  responseArea.textContent = '';
  const payload = {
    customer: document.getElementById('customer').value,
    amount: Number(document.getElementById('amount').value),
    payment_method: document.getElementById('payment_method').value,
  };

  try {
    const res = await fetch('https://marketplace-payment-checkout.onrender.com/checkout', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    });
    const data = await res.json();
    if (!res.ok) throw new Error(data.detail || 'Erro no checkout');
    responseArea.className = 'message';
    responseArea.textContent = `Sucesso: ${data.message} | Notificação: ${data.notification}`;
  } catch (error) {
    responseArea.className = 'error';
    responseArea.textContent = error.message;
  }
});
