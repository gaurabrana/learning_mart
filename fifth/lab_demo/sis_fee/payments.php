<?php
// PAGE 4 — REPORT: all payments between two dates, with totals by method.
require __DIR__ . '/db.php';

$from = $_GET['from'] ?? date('Y-m-01', strtotime('-6 months'));
$to   = $_GET['to']   ?? date('Y-m-d');

$stmt = $pdo->prepare("SELECT p.payment_id, p.paid_on, p.amount, p.method, f.invoice_no, s.student_id, s.name
                       FROM payment p
                       JOIN fee_invoice f ON f.invoice_no = p.invoice_no
                       JOIN student s     ON s.student_id = f.student_id
                       WHERE p.paid_on BETWEEN ? AND ?
                       ORDER BY p.paid_on, p.payment_id");
$stmt->execute([$from, $to]);
$rows = $stmt->fetchAll();

page_top('Payments report');
?>
<form method="get" class="inline">
  <label>From <input type="date" name="from" value="<?= h($from) ?>"></label>
  <label>To <input type="date" name="to" value="<?= h($to) ?>"></label>
  <button>Show</button>
</form>
<?php
$total = 0; $byMethod = [];
echo '<table><tr><th>Receipt</th><th>Date</th><th>Student</th><th>Invoice</th><th>Method</th><th class="r">Amount</th></tr>';
foreach ($rows as $r) {
    $total += $r['amount'];
    $byMethod[$r['method']] = ($byMethod[$r['method']] ?? 0) + $r['amount'];
    echo '<tr><td>R-' . h($r['payment_id']) . '</td><td>' . h($r['paid_on']) . '</td><td>' . h($r['student_id']) . ' · ' . h($r['name'])
       . '</td><td>' . h($r['invoice_no']) . '</td><td>' . h($r['method']) . '</td><td class="r">' . npr($r['amount']) . '</td></tr>';
}
if (!$rows) echo '<tr><td colspan="6">No payments in this period.</td></tr>';
echo '<tr class="total"><td colspan="5">Total (' . count($rows) . ' payments)</td><td class="r">' . npr($total) . '</td></tr></table>';
foreach ($byMethod as $m => $amt) echo '<p>' . h($m) . ': ' . npr($amt) . '</p>';
page_bottom();
