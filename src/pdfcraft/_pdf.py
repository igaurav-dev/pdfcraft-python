"""Page operations: ``client.pdf.merge(...)``, ``client.pdf.compress(...)`` and the
rest, plus ``client.pipeline.run(...)``.

Each is one of the free tools on pdfcraft.dev, run on the server by the same
code. Mirrors the TypeScript SDK's ``pdfcraft.pdf`` method for method, in
snake_case. A file may be ``bytes``, a base64 string, or an https URL the API
fetches. Pages are counted from 1 and a range looks like ``"1-3, 5"``.
"""

from __future__ import annotations

import base64
import json
from dataclasses import dataclass
from typing import TYPE_CHECKING, Any, Mapping, Sequence, Union

if TYPE_CHECKING:  # pragma: no cover
    from ._client import PDFCraft

FileLike = Union[bytes, bytearray, memoryview, str]
JsonDict = dict[str, Any]


@dataclass(frozen=True)
class PdfFile:
    """One output file of a split, a page-to-picture conversion or a pipeline."""

    name: str
    content_type: str
    data: bytes


class PdfOperations:
    def __init__(self, client: "PDFCraft") -> None:
        self._client = client

    def merge(self, *, files: Sequence[FileLike], idempotency_key: str | None = None, **options: Any) -> bytes:
        """Join PDFs in the order given. ``bookmarks=True`` adds one per input."""
        return self._file("/v1/pdf/merge", {"files": files, **options}, idempotency_key)

    def split(self, *, file: FileLike, idempotency_key: str | None = None, **options: Any) -> list[PdfFile]:
        """``mode="ranges", ranges="1-3, 4"`` or ``mode="every", size=1``."""
        return self._files("/v1/pdf/split", {"file": file, **options}, idempotency_key)

    def pages(self, *, file: FileLike, order: Sequence[Mapping[str, int]], idempotency_key: str | None = None) -> bytes:
        """Rebuild page by page: ``order=[{"page": 3}, {"page": 1, "rotate": 90}]``."""
        return self._file("/v1/pdf/pages", {"file": file, "order": list(order)}, idempotency_key)

    def rotate(self, *, file: FileLike, degrees: int, idempotency_key: str | None = None, **options: Any) -> bytes:
        return self._file("/v1/pdf/rotate", {"file": file, "degrees": degrees, **options}, idempotency_key)

    def delete_pages(self, *, file: FileLike, pages: str, idempotency_key: str | None = None) -> bytes:
        return self._file("/v1/pdf/delete-pages", {"file": file, "pages": pages}, idempotency_key)

    def extract_pages(self, *, file: FileLike, pages: str, idempotency_key: str | None = None) -> bytes:
        return self._file("/v1/pdf/extract-pages", {"file": file, "pages": pages}, idempotency_key)

    def compress(self, *, file: FileLike, idempotency_key: str | None = None, **options: Any) -> bytes:
        """Recompress pictures (``level`` light, balanced or strong). Text stays sharp."""
        return self._file("/v1/pdf/compress", {"file": file, **options}, idempotency_key)

    def stamp_image(
        self, *, file: FileLike, image: FileLike, idempotency_key: str | None = None, **options: Any
    ) -> bytes:
        """Put a picture, such as a signature, on a page. ``x``, ``y`` and ``width`` are 0 to 1."""
        return self._file("/v1/pdf/stamp-image", {"file": file, "image": image, **options}, idempotency_key)

    def fill_form(
        self, *, file: FileLike, values: Mapping[str, Any], idempotency_key: str | None = None, **options: Any
    ) -> bytes:
        return self._file("/v1/pdf/fill-form", {"file": file, "values": dict(values), **options}, idempotency_key)

    def form_fields(self, *, file: FileLike) -> JsonDict:
        return self._json("/v1/pdf/form-fields", {"file": file})

    def page_numbers(self, *, file: FileLike, idempotency_key: str | None = None, **options: Any) -> bytes:
        """``format`` takes ``{n}`` and ``{total}``, e.g. ``"Page {n} of {total}"``."""
        return self._file("/v1/pdf/page-numbers", {"file": file, **options}, idempotency_key)

    def watermark(self, *, file: FileLike, text: str, idempotency_key: str | None = None, **options: Any) -> bytes:
        return self._file("/v1/pdf/watermark", {"file": file, "text": text, **options}, idempotency_key)

    def from_images(self, *, images: Sequence[FileLike], idempotency_key: str | None = None, **options: Any) -> bytes:
        """One page per picture. PNG and JPEG go in untouched; WebP, GIF, TIFF and AVIF are converted."""
        return self._file("/v1/pdf/from-images", {"images": images, **options}, idempotency_key)

    def to_images(self, *, file: FileLike, idempotency_key: str | None = None, **options: Any) -> list[PdfFile]:
        """One JPG or PNG per page (``format``, ``dpi``, ``pages``)."""
        return self._files("/v1/pdf/to-images", {"file": file, **options}, idempotency_key)

    def to_markdown(self, *, file: FileLike, **options: Any) -> JsonDict:
        return self._json("/v1/pdf/to-markdown", {"file": file, **options})

    def to_text(self, *, file: FileLike, **options: Any) -> JsonDict:
        return self._json("/v1/pdf/to-text", {"file": file, **options})

    def metadata(self, *, file: FileLike, idempotency_key: str | None = None, **options: Any) -> Any:
        """With only ``file``, the fields as a dict. With ``set`` or ``clear``, the rewritten PDF."""
        if not options.get("set") and not options.get("clear"):
            return self._json("/v1/pdf/metadata", {"file": file})
        return self._file("/v1/pdf/metadata", {"file": file, **options}, idempotency_key)

    # ── plumbing ──────────────────────────────────────────────────────────

    def _file(self, path: str, body: Mapping[str, Any], idempotency_key: str | None) -> bytes:
        return self._client._request("POST", path, _encode(body, "binary"), idempotency_key).read()

    def _files(self, path: str, body: Mapping[str, Any], idempotency_key: str | None) -> list[PdfFile]:
        response = self._client._request("POST", path, _encode(body, "base64"), idempotency_key)
        payload = json.loads(response.read().decode("utf-8"))
        return [
            PdfFile(name=f["name"], content_type=f["content_type"], data=base64.b64decode(f["data"]))
            for f in payload["files"]
        ]

    def _json(self, path: str, body: Mapping[str, Any]) -> JsonDict:
        response = self._client._request("POST", path, _encode(body, None))
        return json.loads(response.read().decode("utf-8"))


class Pipeline:
    def __init__(self, ops: PdfOperations) -> None:
        self._ops = ops

    def run(
        self,
        *,
        files: Sequence[FileLike],
        steps: Sequence[Mapping[str, Any]],
        idempotency_key: str | None = None,
        **options: Any,
    ) -> list[PdfFile]:
        """Up to ten steps in one call, e.g. ``[{"merge": {}}, {"compress": {"level": "balanced"}}]``.

        Several files are joined first by ``merge`` or ``images_to_pdf``, and
        ``split`` can only come last.
        """
        return self._ops._files(
            "/v1/pipeline", {"files": files, "steps": [dict(s) for s in steps], **options}, idempotency_key
        )


def _encode(body: Mapping[str, Any], output: str | None) -> JsonDict:
    if "output" in body:
        from ._errors import PDFCraftError

        raise PDFCraftError("invalid_request", "Do not pass `output`; the method you call decides it.", 400)
    out: JsonDict = {}
    for key, value in body.items():
        if value is None:
            continue
        if key in ("file", "image"):
            out[key] = _one(value)
        elif key in ("files", "images"):
            out[key] = [_one(item) for item in value]
        else:
            out[key] = value
    if output is not None:
        out["output"] = output
    return out


def _one(value: FileLike) -> str:
    if isinstance(value, str):
        return value
    return base64.b64encode(bytes(value)).decode("ascii")
