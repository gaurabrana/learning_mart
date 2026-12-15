<?php
// ---- Database settings: change ONLY these lines ----------------------------
// MAMP (Mac):     port 8889, user root, password root
// XAMPP (Windows): port 3306, user root, password ''   (empty)
$DB_HOST = '127.0.0.1';
$DB_PORT = getenv('DB_PORT') ?: '8889';
$DB_NAME = 'model_college_sis';
$DB_USER = 'root';
$DB_PASS = getenv('DB_PASS') !== false ? getenv('DB_PASS') : 'root';
