<?php
/**
 * contact.php — Kognis contact form handler (Story D2).
 *
 * Responds with JSON to the fetch() submit (Story D1) and with a plain HTML
 * page to a no-JS POST. Validates and sanitizes server-side, checks a honeypot,
 * and rate-limits per IP. No secrets live here — see config(.example).php.
 */
declare(strict_types=1);

$config = is_file(__DIR__ . '/config.php')
    ? require __DIR__ . '/config.php'
    : require __DIR__ . '/config.example.php';

header('X-Content-Type-Options: nosniff');

/** Does the caller want a JSON response (fetch) rather than an HTML page? */
function wants_json(): bool {
    $accept = $_SERVER['HTTP_ACCEPT'] ?? '';
    return str_contains($accept, 'application/json');
}

function respond(bool $ok, string $error = ''): void {
    http_response_code($ok ? 200 : 422);
    if (wants_json()) {
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode(['ok' => $ok, 'error' => $error]);
        return;
    }
    // No-JS fallback page.
    $title = $ok ? 'Message sent' : 'Could not send';
    $msg = $ok
        ? "Thanks — your message has been sent. We'll be in touch."
        : ($error !== '' ? $error : 'Please check your entries and try again.');
    header('Content-Type: text/html; charset=utf-8');
    echo '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">'
       . '<meta name="viewport" content="width=device-width, initial-scale=1">'
       . '<title>' . htmlspecialchars($title) . ' — Kognis</title>'
       . '<meta name="color-scheme" content="light dark">'
       . '<link rel="stylesheet" href="assets/css/tokens.css">'
       . '<link rel="stylesheet" href="assets/css/base.css">'
       . '<link rel="stylesheet" href="assets/css/layout.css">'
       . '<link rel="stylesheet" href="assets/css/components.css"></head><body>'
       . '<main id="main"><section class="page container"><h1>' . htmlspecialchars($title) . '</h1>'
       . '<p class="lede">' . htmlspecialchars($msg) . '</p>'
       . '<p><a class="btn btn--secondary" href="contact.html">Back to contact</a></p>'
       . '</section></main></body></html>';
}

if (($_SERVER['REQUEST_METHOD'] ?? 'GET') !== 'POST') {
    respond(false, 'Method not allowed.');
    exit;
}

// Honeypot: real users never see the "company" field. Bots do. Silent success.
if (trim((string)($_POST['company'] ?? '')) !== '') {
    respond(true);
    exit;
}

// Rate limit: max 3 submissions per IP per 10 minutes (file-based).
$ip = $_SERVER['REMOTE_ADDR'] ?? '0.0.0.0';
$bucketFile = sys_get_temp_dir() . '/kognis_rl_' . hash('sha256', $ip) . '.json';
$now = time();
$window = 600;
$hits = is_file($bucketFile)
    ? (json_decode((string)file_get_contents($bucketFile), true) ?: [])
    : [];
$hits = array_values(array_filter($hits, static fn($t) => (int)$t > $now - $window));
if (count($hits) >= 3) {
    respond(false, 'Too many messages from your connection. Please try again later.');
    exit;
}

// Validate + sanitize (never trust the client).
$name = trim((string)($_POST['name'] ?? ''));
$email = trim((string)($_POST['email'] ?? ''));
$message = trim((string)($_POST['message'] ?? ''));

$errors = [];
if ($name === '') {
    $errors[] = 'Name is required.';
}
if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
    $errors[] = 'A valid email address is required.';
}
if (mb_strlen($message) < 10) {
    $errors[] = 'Message must be at least 10 characters.';
}
// Block header injection via the name/email that feed mail headers.
if (preg_match('/[\r\n]/', $name . $email)) {
    $errors[] = 'Invalid characters in name or email.';
}

if ($errors) {
    respond(false, implode(' ', $errors));
    exit;
}

// Record this submission against the rate-limit window before sending.
$hits[] = $now;
@file_put_contents($bucketFile, json_encode($hits), LOCK_EX);

// Compose the message. Newlines are stripped from header-bound fields above.
$to = $config['recipient'];
$subject = 'Kognis contact form: ' . mb_substr($name, 0, 60);
$body = "Name: {$name}\nEmail: {$email}\n\n{$message}\n";
$headers = implode("\r\n", [
    'From: ' . $config['from'],
    'Reply-To: ' . $email,
    'Content-Type: text/plain; charset=utf-8',
    'X-Mailer: Kognis-Contact',
]);

$sent = @mail($to, $subject, $body, $headers);

if ($sent) {
    respond(true);
} else {
    // If mail() deliverability is poor on the host, switch to the documented
    // fallback: point the form's action at $config['fallback_endpoint']
    // (Formspree / Web3Forms) — no other front-end change required.
    respond(false, 'The message could not be sent right now. Please email us directly.');
}
