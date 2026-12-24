"""PDFCraft — HTML to PDF, PDF to structured JSON, and every page operation, in one call.

    from pdfcraft import PDFCraft

    client = PDFCraft("sk_live_...")
    pdf = client.render(html="<h1>hello</h1>")
    data = client.extract_pdf(pdf)
    merged = client.pdf.merge(files=[pdf, pdf])

Zero dependencies. Every failure raises `PDFCraftError`; branch on `.code`.
"""

from ._client import DEFAULT_BASE_URL, PDFCraft
from ._contract import (
    A11Y_SEVERITIES,
    COMPRESS_LEVELS,
    ERROR_CODES,
    FINDING_LAYERS,
    PAGE_FORMATS,
    PAGE_POSITIONS,
    SCAN_STATUSES,
)
from ._errors import PDFCraftError
from ._pdf import PdfFile
from ._version import __version__

__all__ = [
    "PDFCraft",
    "PDFCraftError",
    "PdfFile",
    "ERROR_CODES",
    "PAGE_FORMATS",
    "A11Y_SEVERITIES",
    "SCAN_STATUSES",
    "FINDING_LAYERS",
    "COMPRESS_LEVELS",
    "PAGE_POSITIONS",
    "DEFAULT_BASE_URL",
    "__version__",
]
