"""Export the submission report from its authoritative Word document."""
from pathlib import Path
import os
import shutil
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "reports" / "TopK_Lazy_FCA_实验报告.docx"
PDF = REPORT.with_name("TopK_Lazy_FCA_Report.pdf")

WORD_EXPORT = """
$ErrorActionPreference = 'Stop'
$word = New-Object -ComObject Word.Application
try {
    $word.Visible = $false
    $word.DisplayAlerts = 0
    $doc = $word.Documents.Open($env:FCA_REPORT_INPUT, $false, $true)
    try { $doc.ExportAsFixedFormat($env:FCA_REPORT_OUTPUT, 17) }
    finally { $doc.Close(0) }
} finally { $word.Quit() }
"""


def main():
    with tempfile.TemporaryDirectory(dir=PDF.parent) as temp:
        output = Path(temp) / (REPORT.stem + ".pdf")
        office = shutil.which("soffice")
        if office:
            profile = (Path(temp) / "profile").as_uri()
            subprocess.run([office, f"-env:UserInstallation={profile}", "--headless",
                            "--convert-to", "pdf", "--outdir", temp, str(REPORT)], check=True)
        elif os.name == "nt":
            env = dict(os.environ, FCA_REPORT_INPUT=str(REPORT), FCA_REPORT_OUTPUT=str(output))
            subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command",
                            WORD_EXPORT], env=env, check=True, timeout=180)
        else:
            raise SystemExit("Install LibreOffice to export the Word report.")
        with output.open("rb") as stream:
            if stream.read(5) != b"%PDF-":
                raise ValueError("The export did not produce a PDF.")
        os.replace(output, PDF)
    print(PDF)


if __name__ == "__main__":
    main()
