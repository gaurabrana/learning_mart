<?php
// PAGE 3 — OUTPUT: the receipt for one payment (what the student takes home).
require __DIR__ . '/db.php';

$stmt = $pdo->prepare("SELECT p.payment_id, p.amount, p.method, p.paid_on,
                              f.invoice_no, f.semester, f.amount AS billed,
                              s.student_id, s.name, s.programme_code,
                              f.amount - (SELECT SUM(p2.amount) FROM payment p2
                                          WHERE p2.invoice_no = f.invoice_no) AS due_after
                       FROM payment p
                       JOIN fee_invoice f ON f.invoice_no = p.invoice_no
                       JOIN student s     ON s.student_id = f.student_id
                       WHERE p.payment_id = ?");
$stmt->execute([$_GET['id'] ?? 0]);
$r = $stmt->fetch();

page_top('Fee receipt');
if (!$r) { echo '<p class="err">Receipt not found.</p>'; page_bottom(); exit; }
?>
<div class="receipt">
  <h2>Model College, Lakeside Road, Pokhara</h2>
  <p>Receipt no. <b>R-<?= h($r['payment_id']) ?></b> · Date <?= h($r['paid_on']) ?></p>
  <table>
    <tr><th>Student</th><td><?= h($r['student_id']) ?> · <?= h($r['name']) ?> (<?= h($r['programme_code']) ?>, semester <?= h($r['semester']) ?>)</td></tr>
    <tr><th>Invoice</th><td><?= h($r['invoice_no']) ?> · billed <?= npr($r['billed']) ?></td></tr>
    <tr><th>Paid now</th><td><b><?= npr($r['amount']) ?></b> by <?= h($r['method']) ?></td></tr>
    <tr><th>Still due</th><td><?= npr($r['due_after']) ?></td></tr>
  </table>
</div>
<p class="ok">✓ Payment saved.</p>
<p><a class="btn" href="index.php">Back to dues list</a> <button onclick="window.print()">Print</button></p>
<?php page_bottom();
