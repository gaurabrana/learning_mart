<?php
// Opens the database connection once and gives two small helpers.
require __DIR__ . '/config.php';

try {
    $pdo = new PDO("mysql:host=$DB_HOST;port=$DB_PORT;dbname=$DB_NAME;charset=utf8mb4", $DB_USER, $DB_PASS, [
        PDO::ATTR_ERRMODE            => PDO::ERRMODE_EXCEPTION,  // show SQL errors as exceptions
        PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,        // rows come back as ['column' => value]
    ]);
} catch (PDOException $e) {
    die('<p style="color:#b00">Cannot connect to MySQL. Is MAMP/XAMPP running, and are the settings in config.php right?<br>'
        . htmlspecialchars($e->getMessage()) . '</p>');
}

// h() = make text safe to print in HTML (stops broken pages and script injection)
function h($text) { return htmlspecialchars((string)$text, ENT_QUOTES, 'UTF-8'); }

// npr() = print money the Nepali way: 45000 -> NPR 45,000
function npr($amount) { return 'NPR ' . number_format((float)$amount, 0); }

// The page header and footer used by every page
function page_top($title) {
    echo '<!DOCTYPE html><html><head><meta charset="utf-8"><title>' . h($title) . '</title>'
       . '<link rel="stylesheet" href="style.css"></head><body>'
       . '<header><b>Model College SIS</b> · Fee module'
       . '<nav><a href="index.php">Dues list</a> <a href="payments.php">Payments report</a></nav></header>'
       . '<main><h1>' . h($title) . '</h1>';
}
function page_bottom() { echo '</main></body></html>'; }
