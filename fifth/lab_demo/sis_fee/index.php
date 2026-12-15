<?php
// PAGE 1 — LIST: every invoice with how much is paid and how much is still due.
// Dues are CALCULATED (billed - paid), never stored — the design decision from Lab 11.
require __DIR__ . '/db.php';

$sql = "SELECT f.invoice_no, f.semester, f.amount, f.due_date,
               s.student_id, s.name, s.programme_code,
               COALESCE(SUM(p.amount), 0)            AS paid,
               f.amount - COALESCE(SUM(p.amount), 0) AS due
        FROM fee_invoice f
        JOIN student s      ON s.student_id = f.student_id
        LEFT JOIN payment p ON p.invoice_no = f.invoice_no
        GROUP BY f.invoice_no, f.semester, f.amount, f.due_date, s.student_id, s.name, s.programme_code
        ORDER BY due DESC, f.invoice_no";
$rows = $pdo->query($sql)->fetchAll();

page_top('Fee dues');
echo '<table><tr><th>Invoice</th><th>Student</th><th>Programme / Sem</th><th>Due date</th>'
   . '<th class="r">Billed</th><th class="r">Paid</th><th class="r">Due</th><th></th></tr>';
foreach ($rows as $r) {
    $late = $r['due'] > 0 && $r['due_date'] < date('Y-m-d');
    echo '<tr' . ($late ? ' class="late"' : '') . '>'
       . '<td>' . h($r['invoice_no']) . '</td>'
       . '<td>' . h($r['student_id']) . ' · ' . h($r['name']) . '</td>'
       . '<td>' . h($r['programme_code']) . ' / ' . h($r['semester']) . '</td>'
       . '<td>' . h($r['due_date']) . ($late ? ' <span class="tag">overdue</span>' : '') . '</td>'
       . '<td class="r">' . npr($r['amount']) . '</td>'
       . '<td class="r">' . npr($r['paid']) . '</td>'
       . '<td class="r"><b>' . npr($r['due']) . '</b></td>'
       . '<td>' . ($r['due'] > 0
                    ? '<a class="btn" href="pay.php?invoice=' . urlencode($r['invoice_no']) . '">Record payment</a>'
                    : '<span class="ok">Paid ✓</span>') . '</td>'
       . '</tr>';
}
echo '</table>';
page_bottom();
