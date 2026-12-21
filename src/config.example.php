<?php
/**
 * Copy this file to `config.php` and fill in real values.
 * `config.php` is gitignored — never commit real addresses or credentials.
 */
return [
    // Inbox that should receive contact messages.
    'recipient' => 'hello@example.com',

    // Envelope "From" address. Use an address on YOUR sending domain — many
    // shared hosts (GoDaddy/BigRock) reject mail claiming a foreign From.
    'from' => 'no-reply@example.com',

    // Optional fallback if PHP mail() deliverability is poor on the host.
    // Create a Formspree/Web3Forms endpoint and set the contact form's
    // action="" to this URL — no other front-end change needed.
    'fallback_endpoint' => '',
];
