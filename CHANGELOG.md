# Changelog

The TypeScript, Python and Go SDKs share one version number. The section for a version is
what its release page on GitHub says.

## 1.6.0

Page operations: work on PDFs you already have, not only render new ones.

- **`client.pdf`:** `merge`, `split`, `pages`, `rotate`, `delete_pages`, `extract_pages`,
  `compress`, `stamp_image`, `fill_form`, `form_fields`, `page_numbers`, `watermark`,
  `from_images`, `to_images`, `to_markdown`, `to_text` and `metadata`.
- **`client.pipeline.run`:** up to ten steps in one call, from merge, images to PDF, compress,
  page numbers, watermark, rotate, metadata and split.
- **Files:** `bytes`, base64 or an https URL.
- **README:** the async example now uses `callback_url`, the name the API accepts.
- **Errors:** password-protected PDFs are refused with `unsupported_file`, because the API does
  not accept document passwords.
- **Billing:** one unit per page processed. A failed call is not charged.

Nothing in 1.5.0 was removed or renamed.
