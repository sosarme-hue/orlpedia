<?php
// Descarga en el servidor las imágenes de Wikimedia Commons y Unsplash de lista.json
// a assets/img/<clave>.jpg (máx. 960 px). Cada visita hace una tanda; se puede repetir hasta que diga «Faltan: 0».
header('Content-Type: text/html; charset=utf-8');
@set_time_limit(90);
$L = json_decode(file_get_contents(__DIR__ . '/lista.json'), true) ?: [];
$dir = __DIR__ . '/../assets/img';
if (!is_dir($dir)) @mkdir($dir, 0755, true);
$dir = realpath($dir);
$hechas = 0; $fallos = []; $t0 = time();
foreach ($L as $k => $url) {
    if (!preg_match('/^[a-z0-9-]+$/', $k) || (strpos($url, 'https://upload.wikimedia.org/') !== 0 && strpos($url, 'https://images.unsplash.com/') !== 0)) continue;
    $dest = "$dir/$k.jpg";
    if (is_file($dest)) continue;
    if (time() - $t0 > 40) break;
    $ch = curl_init($url);
    curl_setopt_array($ch, [CURLOPT_RETURNTRANSFER => true, CURLOPT_FOLLOWLOCATION => true, CURLOPT_TIMEOUT => 60,
        CURLOPT_USERAGENT => 'OralpediaImages/1.0 (https://oralpedia.org/)']);
    $b = curl_exec($ch); $code = curl_getinfo($ch, CURLINFO_HTTP_CODE); curl_close($ch);
    if ($code != 200 || !$b) { $fallos[] = "$k ($code)"; if ($code == 429) { sleep(20); } continue; }
    $im = @imagecreatefromstring($b);
    if (!$im) { $fallos[] = "$k (formato)"; continue; }
    $w = imagesx($im); $h = imagesy($im);
    $nw = min(1200, $w); $nh = (int)round($h * $nw / $w);
    $out = imagecreatetruecolor($nw, $nh);
    imagefill($out, 0, 0, imagecolorallocate($out, 255, 255, 255));
    imagecopyresampled($out, $im, 0, 0, 0, 0, $nw, $nh, $w, $h);
    imageinterlace($out, true);
    if (imagejpeg($out, $dest, 84)) $hechas++; else $fallos[] = "$k (escritura)";
    usleep(800000);
}
$faltan = 0; foreach ($L as $k => $u) if (!is_file("$dir/$k.jpg")) $faltan++;
if ($faltan > 0 && ($hechas > 0 || preg_grep("/429/", $fallos))) echo '<meta http-equiv="refresh" content="3">';
echo "<pre>Hechas ahora: $hechas\nFaltan: $faltan\n" . ($fallos ? "Fallos: " . htmlspecialchars(implode(', ', $fallos)) . "\n" : "") . ($faltan > 0 && ($hechas > 0 || preg_grep("/429/", $fallos)) ? "Sigue solo; deja esta pestaña abierta.\n" : ($faltan == 0 ? "Listo. Ya puedes cerrar esta pestaña.\n" : "")) . "</pre>";
