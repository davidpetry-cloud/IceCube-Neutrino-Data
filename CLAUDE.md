# Instructions for Claude

## Publishing

Merging to `main` updates the live site at
https://davidpetry-cloud.github.io/IceCube-Neutrino-Data/, so:

- Always ask David before merging anything into `main`, and wait for a clear yes.
- Make changes on a branch and open a **draft** pull request first.
- Say plainly when a change will go public, and what will change on the live site.

## Keeping private details out

This repository and its site are public. Nothing published here should help someone attack
David or the site:

- Commit messages and pull request text never include links to Claude sessions
  (`claude.ai/code/session_…`) or other private tool links.
- No personal contact details, account names beyond the public GitHub handle, secrets,
  internal addresses, local file paths, or software and version details.
- Don't list the apps, services or accounts David has connected; describe tools generally.
- After rebuilding a PDF, strip its metadata:
  `python3 -I tools/clean_pdf_metadata.py <file.pdf>` (keeps only the title).
- Images carry no EXIF, GPS or XMP data; SVGs carry no editor metadata or file paths.
