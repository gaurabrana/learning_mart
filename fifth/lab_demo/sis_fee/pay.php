<?php
// PAGE 2 — ENTRY FORM: record one payment against one invoice.
// The checks below are the fee rules from analysis; each one is a test case.
require __DIR__ . '/db.php';

$invoice_no = $_GET['invoice'] ?? $_POST['invoice'] ?? '';

// 1. Find the invoice and how much is still due
$stmt = $pdo->prepare("SELECT f.invoice_no, f.amount, s.student_id, s.name,
                              f.amount - COALESCE((SELECT SUM(p.amount) FROM payment p
                                                   WHERE p.invoice_no = f.invoice_no), 0) AS due
                       FROM fee_invoice f JOIN student s ON s.student_id = f.student_id
                       WHERE f.invoice_no = ?");
$stmt->execute([$invoice_no]);
$inv = $stmt->fetch();

page_top('Record a fee payment');
if (!$inv) { echo '<p class="err">No invoice "' . h($invoice_no) . '". Go back to the <a href="index.php">dues list</a>.</p>'; page_bottom(); exit; }

$methods = ['cash', 'eSewa', 'Khalti', 'bank'];
$errors  = [];
$amount  = $_POST['amount']  ?? '';
$method  = $_POST['method']  ?? 'cash';
$paid_on = $_POST['paid_on'] ?? date('Y-m-d');

// 2. When the form is submitted: check every rule, then save
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    if (!is_numeric($amount))                 $errors[] = 'Amount must be a number.';
    elseif ($amount <= 0)                     $errors[] = 'Amount must be more than 0.';
    elseif ($amount > $inv['due'])            $errors[] = 'Amount is more than the due (' . npr($inv['due']) . ').';
    if (!in_array($method, $methods, true))   $errors[] = 'Choose a payment method.';
    $d = DateTime::createFromFormat('Y-m-d', $paid_on);
    if (!$d || $d->format('Y-m-d') !== $paid_on) $errors[] = 'Date must be a real date (YYYY-MM-DD).';
    elseif ($paid_on > date('Y-m-d'))         $errors[] = 'Payment date cannot be in the future.';

    if (!$errors) {
        // Prepared statement: the ? marks keep user input out of the SQL (no SQL injection)
        $ins = $pdo->prepare('INSERT INTO payment (invoice_no, amount, method, paid_on) VALUES (?, ?, ?, ?)');
        $ins->execute([$inv['invoice_no'], $amount, $method, $paid_on]);
        header('Location: receipt.php?id=' . $pdo->lastInsertId());   // go to the receipt
        exit;
    }
}

// 3. Show the form (with errors, if any)
echo '<p>Invoice <b>' . h($inv['invoice_no']) . '</b> · ' . h($inv['student_id']) . ' ' . h($inv['name'])
   . ' · billed ' . npr($inv['amount']) . ' · <b>due ' . npr($inv['due']) . '</b></p>';
foreach ($errors as $e) echo '<p class="err">✖ ' . h($e) . '</p>';
?>
<form method="post">
  <input type="hidden" name="invoice" value="<?= h($inv['invoice_no']) ?>">
  <label>Amount (NPR) <input name="amount" value="<?= h($amount) ?>" autofocus></label>
  <label>Method
    <select name="method">
      <?php foreach ($methods as $m) echo '<option' . ($m === $method ? ' selected' : '') . '>' . h($m) . '</option>'; ?>
    </select>
  </label>
  <label>Paid on <input type="date" name="paid_on" value="<?= h($paid_on) ?>"></label>
  <button>Save payment</button> <a href="index.php">Cancel</a>
</form>
<?php page_bottom();
