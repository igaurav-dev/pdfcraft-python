# GENERATED FILE — do not edit.
# Written by packages/contract/scripts/sync-polyglot.mjs from the same
# definitions the PDFCraft API validates requests against.
# Editing it by hand will be silently overwritten on the next sync.

CONTRACT_HASH = "55f7496b4df1c854e267c4df67f051ace3032ffcfc34243a265e2222e1f246a9"

#: Stable machine-readable codes. Branch on these, never on the message.
ERROR_CODES: tuple[str, ...] = (
    "invalid_request",
    "invalid_api_key",
    "payment_required",
    "not_found",
    "render_timeout",
    "render_failed",
    "rate_limited",
    "quota_exceeded",
    "demo_busy",
    "unsupported_file",
    "extraction_failed",
    "internal_error",
)

PAGE_FORMATS: tuple[str, ...] = (
    "A4",
    "A3",
    "A5",
    "Letter",
    "Legal",
    "Tabloid",
)

EMULATE_MEDIA: tuple[str, ...] = (
    "print",
    "screen",
)

OUTPUT_MODES: tuple[str, ...] = (
    "binary",
    "url",
)

EXTRACT_OUTPUT_MODES: tuple[str, ...] = (
    "inline",
    "url",
)

MAX_TIMEOUT_MS = 120000
DEFAULT_TIMEOUT_MS = 30000

#: Accessibility severity, worst first. Ordered, not merely enumerated.
A11Y_SEVERITIES: tuple[str, ...] = (
    "blocker",
    "major",
    "minor",
    "pass",
)

#: Scan lifecycle. Poll until the status is terminal.
SCAN_STATUSES: tuple[str, ...] = (
    "queued",
    "crawling",
    "checking",
    "succeeded",
    "failed",
)

#: Which layer found a finding. "geometric" is the half a conformance validator cannot do.
FINDING_LAYERS: tuple[str, ...] = (
    "machine",
    "geometric",
)

#: Page operations: what a /v1/pdf/* call returns. The client sets it per method.
PDF_OUTPUT_MODES: tuple[str, ...] = (
    "binary",
    "url",
    "base64",
)

COMPRESS_LEVELS: tuple[str, ...] = (
    "light",
    "balanced",
    "strong",
)

PAGE_POSITIONS: tuple[str, ...] = (
    "top-left",
    "top-center",
    "top-right",
    "bottom-left",
    "bottom-center",
    "bottom-right",
)

IMAGE_PAGE_SIZES: tuple[str, ...] = (
    "fit",
    "a4",
    "letter",
)

#: The step names a pipeline accepts, in no particular order.
PIPELINE_STEPS: tuple[str, ...] = (
    "merge",
    "images_to_pdf",
    "compress",
    "page_numbers",
    "watermark",
    "rotate",
    "metadata",
    "split",
)

MAX_PIPELINE_STEPS = 10
