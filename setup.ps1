# Run once from the worm-chain folder in PowerShell:  .\setup.ps1
python -m venv .venv
.\.venv\Scripts\python -m pip install --upgrade pip
.\.venv\Scripts\pip install -r requirements.txt
Write-Host "Done. Activate with: .\.venv\Scripts\Activate.ps1"
Write-Host "Then check your balance with: python check_balance.py"
