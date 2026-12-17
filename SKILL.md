---
name: dk-big-idea-myanmar-ebook
description: Create topic-by-topic Myanmar-language eBooks and PowerPoint book pages in the DK Big Idea Simply Explained visual style. Use for Microsoft Office, Word, project-control, and other technical guide books that require official-source extraction, Myanmar explanatory prose, English technical/UI terms, Padauk and Century Gothic typography, linked TOCs and headers, and controlled PDF export.
---

# DK Big Idea Myanmar eBook

Use this skill when converting a technical course outline, presentation, or official product documentation into a long-form Myanmar eBook with a reusable PowerPoint/page template.

## Source and content rules

Treat the user's pasted topic list as the book's authoritative chapter order. Preserve topic numbering and titles unless the user asks for a rename.

For each topic, research the relevant official Microsoft Support, Microsoft Learn, Microsoft 365, or Microsoft product documentation pages. Prefer one primary official guide and add related official pages only when they explain a procedure, command, accessibility rule, or export behavior that the chapter needs.

Keep each source page's useful definitions, prerequisites, steps, UI labels, warnings, examples, and links. Do not turn a procedure into a shallow summary. Write natural explanatory Myanmar prose that explains what a feature is, why it matters for project control, and how to use it. Avoid stiff word-for-word translation and unrelated commentary.

Keep standard technical terms, product names, UI labels, application commands, file names, error messages, and keyboard shortcuts in English. Explain them in Myanmar around the English term when useful. Do not fabricate Microsoft behavior, shortcut keys, version support, or citations. Preserve source URLs and cite factual claims in the chapter.

## Chapter pattern

Every topic should normally contain a topic title and purpose, what the Word feature is responsible for in project control, when to use it, what can go wrong if it is skipped, a clear procedure using English UI labels and commands, a realistic project-control example, a checkable output or quality checklist, documented keyboard shortcuts, and related official Microsoft sources.

Keep separate concepts in separate headings. Preserve the relationship between heading, explanation, steps, examples, warnings, and source links. If a topic is broad, create additional subheadings and pages rather than shrinking body text.

## Keyboard shortcut appendix

Keep the chapter's shortcut section as a short, topic-specific quick reference and place the comprehensive lists in a separate `Appendices/` Markdown file. The appendix should group shortcuts by project-document workflow: file control (`Save`, `Save As`, `Open`, `Close`), output (`Export`, PDF, `Print Preview`), navigation, selection/editing, formatting and Heading Styles, review (`Comments`, `Track Changes`, `Accept`, `Reject`), references/fields (`TOC`, `F9`), and accessibility/quality checks. Include UI paths where Microsoft does not provide a single universal shortcut, especially for `Export`.

Use Microsoft’s official shortcut page as the source. State the target environment, normally Word for Windows desktop with a US keyboard layout, and clearly label Word for Mac or Word for the web differences. Do not invent version-independent shortcuts. For Ribbon commands, explain that `Alt` displays version-dependent `Key Tips`; for commands such as `Export`, use `Alt + F`/`File` or `Alt + Q`/Search and confirm the visible Key Tip. Link every topic's quick-reference section to the stable appendix target, for example `[See Keyboard Shortcut Lists page](Appendices/Keyboard%20Shortcut%20Lists.md)`.

## Sharing permission and storage-platform decision

Explain sharing as two related but different decisions: **who can access the file** and **which platform provides collaboration/version control**. Do not describe sharing as OneDrive and SharePoint only.

- For Microsoft-native Word `real-time co-authoring`, `AutoSave`, and Word/SharePoint version history, prefer OneDrive or SharePoint. Teams files use the SharePoint access model because Teams stores its files in SharePoint.
- For Google Drive, explain that `Viewer`, `Commenter`, `Editor`, `Restricted`, and `Anyone with the link` are Google Drive permissions. Google Drive can store `.docx` files, support Google web editing/comments for Office files, and sync Office files through Drive for desktop.
- State the important limitation precisely: Microsoft explicitly says Microsoft does not support co-authoring Word documents stored on Google Drive. Do not present Google Drive Office-file collaboration as identical to Microsoft Word native OneDrive/SharePoint co-authoring or versioning.
- For local files or USB copies, explain that sharing, concurrent editing, version history, and conflict prevention must be handled manually.
- Recommend a single authoritative `Master` location for each project. Define whether a file is `For Review`, `Approved`, `For Information`, or `Superseded`, and assign the minimum necessary permission: `Viewer` for read-only distribution, `Commenter` for review without direct editing, and `Editor` only for controlled drafting or co-authoring.
- Link the beginner resource [`More Understandable Resources`](references/More%20Understandable%20Resources.md) whenever the reader may not understand access roles, link sharing, platform limits, or the difference between a shared file and a controlled version.

When a chapter makes a platform recommendation, include the source storage location, intended permission, review method, version-history method, and final-output location. Cite the relevant Microsoft and Google official guides rather than implying that all cloud drives provide the same Word behavior.

## Visual identity extracted from the reference deck

The reference deck is an A4 portrait book exported from PowerPoint. Its repeating visual system is a white page background, generous margins, a small uppercase English book/topic label at the top-left, a small section label or running metadata at the top-right, a thin muted-gold horizontal rule below the metadata, dark navy body and heading text, muted gray secondary text, muted-gold accents, and page numbers at the bottom-right with author/book labels at the bottom-left. Chapter openers use a large dark heading, a small gold rule, and spacious composition. Interior pages use one or two text columns only when useful, and body text remains readable.

For this project, use `Padauk` for Myanmar text and `Century Gothic` for English text, technical terms, UI labels, commands, and shortcuts. Do not use font fallback lists in a PowerPoint text run. Apply the correct font at run level when a paragraph mixes Myanmar and English.

## Navigation and export rules

The TOC entry for every chapter must hyperlink to that chapter's first page or slide. Every page header that names a chapter or topic must hyperlink back to the TOC or to the relevant section target. Use stable IDs for TOC and chapter targets, not page order alone. Add a PDF bookmark for every chapter and section header when exporting, and verify bookmarks after export. Preserve source URLs as clickable links in the chapter reference area. Keep page numbers stable after insertion and regenerate TOC targets after structural changes.

## Topic-by-topic production workflow

1. Read the current topic title and its position in the master outline.
2. Find and fetch the relevant official Microsoft pages before writing.
3. Extract the source title, URL, definitions, steps, UI labels, warnings, shortcuts, and related links.
4. Draft the topic in Myanmar using the chapter pattern while keeping technical and UI English exact.
5. Add citations or source links near the relevant explanation and a short source list at the end.
6. Lay out the topic using the established book-page style. Use multiple pages when the content needs them.
7. Add TOC and header hyperlinks using stable page IDs.
8. Run readability, overflow, font, link, and heading checks.
9. Export a topic-specific Markdown/source file and updated PowerPoint book pages when requested.
10. After each completed topic, create or update a versioned Skill File/package note if the user requests the workflow to remain reusable.

## Quality checks

Before delivery, verify that Myanmar text renders with `Padauk` and English/UI text with `Century Gothic`; no source paragraph, warning, step, or qualifier was silently omitted; UI labels, commands, file names, and shortcuts remain English; every chapter title appears in the TOC and links to the correct target; every chapter header link resolves; official Microsoft URLs remain clickable; no text is clipped or too small; chapter order matches the user's outline; PDF bookmarks contain the chapter hierarchy; and the exported PDF opens with tested TOC and chapter targets.

## Known presentation constraint

The Manus Slides authoring environment uses a fixed 16:9 canvas and cannot author an exact A4 portrait deck. When exact A4 is required, state the limitation clearly and either use the user's A4 reference PPTX as an editable external template for a later PowerPoint/Office workflow, or create a 16:9 Slides template with the same visual system and instruct the user to apply `Design → Slide Size → Custom Slide Size` in PowerPoint after download. Never claim an exact A4 result from a fixed 16:9 Slides export.
