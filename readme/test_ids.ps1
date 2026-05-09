# PowerShell script to test the IDS in real-time
# Make sure both Flask app (python app.py) and MITMProxy (mitmproxy -s mitm.py) are running!

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  IDS Real-Time Test Suite" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Make sure:" -ForegroundColor Yellow
Write-Host "  1. Flask app is running (python app.py)" -ForegroundColor White
Write-Host "  2. MITMProxy is running (mitmproxy -s mitm.py)" -ForegroundColor White
Write-Host "  3. IDS Console is open at http://localhost:5000" -ForegroundColor White
Write-Host ""
Write-Host "Press any key to start testing..." -ForegroundColor Green
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
Write-Host ""

# Test 1: SQL Injection - UNION (Rule-based detection)
Write-Host "[TEST 1] SQL Injection - UNION operator" -ForegroundColor Yellow
Write-Host "Expected: '[!] UNION operator found in url!'" -ForegroundColor Gray
curl.exe -x http://127.0.0.1:8080 -s "http://example.com/search?q=UNION%20SELECT%20*%20FROM%20users" | Out-Null
Write-Host "Request sent! Check IDS console for alert..." -ForegroundColor Green
Start-Sleep -Seconds 5
Write-Host ""

# Test 2: XSS - script in URL (Rule-based detection)
Write-Host "[TEST 2] XSS Attack - script tag in URL" -ForegroundColor Yellow
Write-Host "Expected: '[!] Script tag found in url!'" -ForegroundColor Gray
curl.exe -x http://127.0.0.1:8080 -s "http://example.com/page?input=script" | Out-Null
Write-Host "Request sent! Check IDS console for alert..." -ForegroundColor Green
Start-Sleep -Seconds 5
Write-Host ""

# Test 3: XSS - script in content (Rule-based detection)
Write-Host "[TEST 3] XSS Attack - script tag in content" -ForegroundColor Yellow
Write-Host "Expected: '[!] Possible XSS Attack.'" -ForegroundColor Gray
curl.exe -x http://127.0.0.1:8080 -s -X POST -H "Content-Type: application/x-www-form-urlencoded" -d "data=<script>alert('xss')</script>" "http://example.com/submit" | Out-Null
Write-Host "Request sent! Check IDS console for alert..." -ForegroundColor Green
Start-Sleep -Seconds 5
Write-Host ""

# Test 4: Header-based rule (Rule-based detection)
Write-Host "[TEST 4] Header-based detection" -ForegroundColor Yellow
Write-Host "Expected: 'Test HEADER'" -ForegroundColor Gray
curl.exe -x http://127.0.0.1:8080 -s -H "Host: localhost" "http://example.com/test" | Out-Null
Write-Host "Request sent! Check IDS console for alert..." -ForegroundColor Green
Start-Sleep -Seconds 5
Write-Host ""

# Test 5: Normal request (Should NOT trigger)
Write-Host "[TEST 5] Normal request (Should NOT trigger alert)" -ForegroundColor Yellow
Write-Host "Expected: No alert" -ForegroundColor Gray
curl.exe -x http://127.0.0.1:8080 -s "http://example.com/about" | Out-Null
Write-Host "Request sent! No alert should appear..." -ForegroundColor Green
Start-Sleep -Seconds 3
Write-Host ""

# Test 6: SQL Injection - OR condition (Rule-based detection)
Write-Host "[TEST 6] SQL Injection - OR condition" -ForegroundColor Yellow
Write-Host "Expected: '[!] SQL Injection detected: OR condition found in url!'" -ForegroundColor Gray
curl.exe -x http://127.0.0.1:8080 -s "http://example.com/login?id=1'%20OR%20'1'='1" | Out-Null
Write-Host "Request sent! Check IDS console for alert..." -ForegroundColor Green
Start-Sleep -Seconds 5
Write-Host ""

# Test 7: SQL Injection - OR condition (Rule-based detection)
Write-Host "[TEST 7] SQL Injection - OR condition" -ForegroundColor Yellow
Write-Host "Expected: '[!] SQL Injection detected: OR condition found in url!'" -ForegroundColor Gray
curl.exe -x http://127.0.0.1:8080 -s "http://example.com/login?user=admin'%20OR%20'1'='1" | Out-Null
Write-Host "Request sent! Check IDS console for alert..." -ForegroundColor Green
Start-Sleep -Seconds 5
Write-Host ""

# Test 8: SQL Injection - DROP TABLE (Rule-based detection)
Write-Host "[TEST 8] SQL Injection - DROP TABLE" -ForegroundColor Yellow
Write-Host "Expected: '[!] SQL Injection detected: DROP TABLE statement found!'" -ForegroundColor Gray
curl.exe -x http://127.0.0.1:8080 -s "http://example.com/admin?action=DROP%20TABLE%20users" | Out-Null
Write-Host "Request sent! Check IDS console for alert..." -ForegroundColor Green
Start-Sleep -Seconds 5
Write-Host ""

# Test 9: SQL Injection - INSERT statement (Rule-based detection)
Write-Host "[TEST 9] SQL Injection - INSERT statement" -ForegroundColor Yellow
Write-Host "Expected: '[!] SQL Injection detected: INSERT statement found!'" -ForegroundColor Gray
curl.exe -x http://127.0.0.1:8080 -s "http://example.com/register?data=INSERT%20INTO%20users" | Out-Null
Write-Host "Request sent! Check IDS console for alert..." -ForegroundColor Green
Start-Sleep -Seconds 5
Write-Host ""

# Test 10: SQL Injection - Comment injection (Rule-based detection)
Write-Host "[TEST 10] SQL Injection - Comment injection" -ForegroundColor Yellow
Write-Host "Expected: '[!] SQL Injection detected: Comment injection found!'" -ForegroundColor Gray
curl.exe -x http://127.0.0.1:8080 -s "http://example.com/login?id=1'--" | Out-Null
Write-Host "Request sent! Check IDS console for alert..." -ForegroundColor Green
Start-Sleep -Seconds 5
Write-Host ""

# Test 11: XSS - JavaScript event handler (Rule-based detection)
Write-Host "[TEST 11] XSS Attack - JavaScript event handler" -ForegroundColor Yellow
Write-Host "Expected: '[!] XSS Attack detected: JavaScript event handler found!'" -ForegroundColor Gray
curl.exe -x http://127.0.0.1:8080 -s "http://example.com/search?q=onerror=alert(1)" | Out-Null
Write-Host "Request sent! Check IDS console for alert..." -ForegroundColor Green
Start-Sleep -Seconds 5
Write-Host ""

# Test 12: XSS - img tag with onerror (Rule-based detection)
Write-Host "[TEST 12] XSS Attack - img tag with onerror" -ForegroundColor Yellow
Write-Host "Expected: '[!] XSS Attack detected: Suspicious img tag found!'" -ForegroundColor Gray
curl.exe -x http://127.0.0.1:8080 -s "http://example.com/comment?text=<img%20src=x%20onerror=alert(1)>" | Out-Null
Write-Host "Request sent! Check IDS console for alert..." -ForegroundColor Green
Start-Sleep -Seconds 5
Write-Host ""

# Test 13: Command Injection - Basic (Rule-based detection)
Write-Host "[TEST 13] Command Injection - Basic" -ForegroundColor Yellow
Write-Host "Expected: '[!] Command Injection detected: Linux command found!'" -ForegroundColor Gray
curl.exe -x http://127.0.0.1:8080 -s "http://example.com/api?cmd=ls%20-la" | Out-Null
Write-Host "Request sent! Check IDS console for alert..." -ForegroundColor Green
Start-Sleep -Seconds 5
Write-Host ""

# Test 14: Command Injection - Windows (Rule-based detection)
Write-Host "[TEST 14] Command Injection - Windows commands" -ForegroundColor Yellow
Write-Host "Expected: '[!] Command Injection detected: Windows command found!'" -ForegroundColor Gray
curl.exe -x http://127.0.0.1:8080 -s "http://example.com/exec?command=dir%20C:\\" | Out-Null
Write-Host "Request sent! Check IDS console for alert..." -ForegroundColor Green
Start-Sleep -Seconds 5
Write-Host ""

# Test 15: Path Traversal (Rule-based detection)
Write-Host "[TEST 15] Path Traversal Attack" -ForegroundColor Yellow
Write-Host "Expected: '[!] Path Traversal detected: Directory traversal pattern found!'" -ForegroundColor Gray
curl.exe -x http://127.0.0.1:8080 -s "http://example.com/file?path=../../../etc/passwd" | Out-Null
Write-Host "Request sent! Check IDS console for alert..." -ForegroundColor Green
Start-Sleep -Seconds 5
Write-Host ""

# Test 16: Path Traversal - Windows style (Rule-based detection)
Write-Host "[TEST 16] Path Traversal - Windows style" -ForegroundColor Yellow
Write-Host "Expected: '[!] Path Traversal detected: Windows directory traversal pattern found!'" -ForegroundColor Gray
curl.exe -x http://127.0.0.1:8080 -s "http://example.com/download?file=..\\..\\..\\windows\\system32" | Out-Null
Write-Host "Request sent! Check IDS console for alert..." -ForegroundColor Green
Start-Sleep -Seconds 5
Write-Host ""

# Test 17: LDAP Injection (Rule-based detection)
Write-Host "[TEST 17] LDAP Injection" -ForegroundColor Yellow
Write-Host "Expected: '[!] LDAP Injection detected: LDAP injection pattern found!'" -ForegroundColor Gray
curl.exe -x http://127.0.0.1:8080 -s "http://example.com/search?user=*)(uid=*" | Out-Null
Write-Host "Request sent! Check IDS console for alert..." -ForegroundColor Green
Start-Sleep -Seconds 5
Write-Host ""

# Test 18: XML Injection (Rule-based detection)
Write-Host "[TEST 18] XML Injection" -ForegroundColor Yellow
Write-Host "Expected: '[!] XML Injection detected: XML content in POST body!'" -ForegroundColor Gray
curl.exe -x http://127.0.0.1:8080 -s -X POST -H "Content-Type: application/xml" -d "<?xml version='1.0'?><user><name>admin</name><role>admin</role></user>" "http://example.com/xml" | Out-Null
Write-Host "Request sent! Check IDS console for alert..." -ForegroundColor Green
Start-Sleep -Seconds 5
Write-Host ""

# Test 19: SSI Injection (Rule-based detection)
Write-Host "[TEST 19] SSI Injection" -ForegroundColor Yellow
Write-Host "Expected: '[!] SSI Injection detected: Server-Side Include injection found!'" -ForegroundColor Gray
curl.exe -x http://127.0.0.1:8080 -s "http://example.com/page?name=<!--#exec%20cmd='ls'-->" | Out-Null
Write-Host "Request sent! Check IDS console for alert..." -ForegroundColor Green
Start-Sleep -Seconds 5
Write-Host ""

# Test 20: SQL Injection - Time-based (Rule-based detection)
Write-Host "[TEST 20] SQL Injection - Time-based blind" -ForegroundColor Yellow
Write-Host "Expected: '[!] SQL Injection detected: Time-based blind SQL injection!'" -ForegroundColor Gray
curl.exe -x http://127.0.0.1:8080 -s "http://example.com/query?id=1%20AND%20SLEEP(5)" | Out-Null
Write-Host "Request sent! Check IDS console for alert..." -ForegroundColor Green
Start-Sleep -Seconds 5
Write-Host ""

# Test 21: XSS - Base64 encoded (Rule-based detection)
Write-Host "[TEST 21] XSS Attack - Base64 encoded" -ForegroundColor Yellow
Write-Host "Expected: '[!] XSS Attack detected: Base64 encoded script found!'" -ForegroundColor Gray
curl.exe -x http://127.0.0.1:8080 -s "http://example.com/decode?data=PHNjcmlwdD5hbGVydCgxKTwvc2NyaXB0Pg==" | Out-Null
Write-Host "Request sent! Check IDS console for alert..." -ForegroundColor Green
Start-Sleep -Seconds 5
Write-Host ""

# Test 22: SQL Injection - Boolean-based (Rule-based detection)
Write-Host "[TEST 22] SQL Injection - Boolean-based" -ForegroundColor Yellow
Write-Host "Expected: '[!] SQL Injection detected: Boolean-based SQL injection!'" -ForegroundColor Gray
curl.exe -x http://127.0.0.1:8080 -s "http://example.com/login?id=1%20AND%201=1" | Out-Null
Write-Host "Request sent! Check IDS console for alert..." -ForegroundColor Green
Start-Sleep -Seconds 5
Write-Host ""

# Test 23: XSS - SVG with script (Rule-based detection)
Write-Host "[TEST 23] XSS Attack - SVG with script" -ForegroundColor Yellow
Write-Host "Expected: '[!] XSS Attack detected: SVG with potential script in content!'" -ForegroundColor Gray
curl.exe -x http://127.0.0.1:8080 -s -X POST -H "Content-Type: application/x-www-form-urlencoded" -d "svg=<svg><script>alert(1)</script></svg>" "http://example.com/upload" | Out-Null
Write-Host "Request sent! Check IDS console for alert..." -ForegroundColor Green
Start-Sleep -Seconds 5
Write-Host ""

# Test 24: SQL Injection - Stacked queries (Rule-based detection)
Write-Host "[TEST 24] SQL Injection - Stacked queries" -ForegroundColor Yellow
Write-Host "Expected: '[!] SQL Injection detected: UPDATE statement found!'" -ForegroundColor Gray
curl.exe -x http://127.0.0.1:8080 -s "http://example.com/query?id=1;%20UPDATE%20users%20SET%20pass='hacked'" | Out-Null
Write-Host "Request sent! Check IDS console for alert..." -ForegroundColor Green
Start-Sleep -Seconds 5
Write-Host ""

# Test 25: Normal request - Multiple normal requests
Write-Host "[TEST 25] Normal requests (Should NOT trigger)" -ForegroundColor Yellow
Write-Host "Expected: No alerts" -ForegroundColor Gray
curl.exe -x http://127.0.0.1:8080 -s "http://example.com/home" | Out-Null
Start-Sleep -Seconds 1
curl.exe -x http://127.0.0.1:8080 -s "http://example.com/products" | Out-Null
Start-Sleep -Seconds 1
curl.exe -x http://127.0.0.1:8080 -s "http://example.com/contact" | Out-Null
Write-Host "Normal requests sent! No alerts should appear..." -ForegroundColor Green
Start-Sleep -Seconds 3
Write-Host ""

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Extended Test Suite Completed!" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Check the following:" -ForegroundColor Yellow
Write-Host "  - IDS Console: http://localhost:5000" -ForegroundColor White
Write-Host "  - View Logs page for all alerts" -ForegroundColor White
Write-Host "  - alert.log file for logged alerts" -ForegroundColor White
Write-Host ""
Write-Host "To view recent alerts:" -ForegroundColor Green
Write-Host "  Get-Content alert.log -Tail 10" -ForegroundColor White
Write-Host ""

