function initCheckoutSelection() {
    const options = document.querySelectorAll('.payment-option input');
    options.forEach((input) => {
        input.addEventListener('change', () => {
            document.querySelectorAll('.payment-option').forEach((label) => {
                label.classList.remove('selected');
            });
            const selected = input.closest('.payment-option');
            if (selected) {
                selected.classList.add('selected');
            }
        });
    });
}

function initPaymentForm(paymentMethod) {
    const input = document.getElementById('payment_details');
    const instruction = document.getElementById('payment_instructions');
    const form = document.getElementById('payment_form');
    if (!input || !instruction || !form) return;

    const settings = {
        'Credit / Debit Card': {
            placeholder: 'Enter 12-19 digit card number without spaces',
            pattern: '^\\d{12,19}$',
            text: 'Enter your card number exactly as shown on your card. Do not include spaces or letters.'
        },
        UPI: {
            placeholder: 'Enter UPI ID (example@okhdfcbank)',
            pattern: '^[A-Za-z0-9._\\-]{3,}@[A-Za-z]{2,}$',
            text: 'Scan the QR code or enter your UPI ID in the format name@bank.'
        },
        'Net Banking': {
            placeholder: 'Enter your bank username or reference ID',
            pattern: '^.{5,}$',
            text: 'Enter your net banking username or transaction ID.'
        },
        Wallet: {
            placeholder: 'Enter your wallet ID or registered mobile number',
            pattern: '^.{5,}$',
            text: 'Enter your wallet account ID or registered phone number.'
        }
    };

    const current = settings[paymentMethod] || settings['Net Banking'];
    input.placeholder = current.placeholder;
    input.pattern = current.pattern;
    instruction.textContent = current.text;

    form.addEventListener('submit', function (event) {
        if (!input.checkValidity()) {
            event.preventDefault();
            input.reportValidity();
        }
    });
}
