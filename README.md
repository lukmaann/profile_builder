# Lukmaan Dastgir Nadaf — Resume & Profile Workspace

This folder is the working home for Lukmaan's personal resume and professional profile updates. Keep profile state and edit history current before starting each new revision so the next pass can focus on changes since the last saved version.

## Folders

- `resumes/general/latest/` — latest general resume.
- `resumes/company-wise/` — one tailored resume per company or role.
- `state/naukri-profile.json` — current known Naukri profile state and review items.
- `state/CHANGELOG.md` — dated record of completed edits.
- `create_resume.py` — generates editable DOCX and ATS-readable PDF files from a JSON resume source.

## Create a resume

Install the dependency once:

```sh
python3 -m pip install -r requirements.txt
```

Create a blank source file, then edit it with verified facts from the supplied resume:

```sh
python3 create_resume.py --init
```

Generate the general resume:

```sh
python3 create_resume.py --input resumes/general/resume-data.json --variant general
```

Generate a company-specific resume:

```sh
python3 create_resume.py --input resumes/company-wise/resume-data.json --variant company --company "Company Name"
```

Company versions go into `resumes/company-wise/`. General versions replace `resumes/general/latest/latest_resume.docx` and `latest_resume.pdf`. The JSON source is the editable content; DOCX and PDF files are generated outputs. Do not add a company version until its source reflects the job description and only verified experience.

## Resume-to-Naukri workflow

When Lukmaan provides the source resume and tailoring prompt, use those as the content source, save the revised general or company-specific DOCX here, update the relevant profile state and changelog, then upload the approved resume file to Naukri and verify that Naukri shows the new file. Do not change account credentials, contact details, salary, dates, or claims unless Lukmaan supplies the correct values.

## Profile update workflow

Before editing a profile, read its state file and recent changelog entries. After saving and verifying changes in the profile UI, update the state snapshot and append a dated changelog entry. Record fields left untouched or awaiting user facts, such as salary, dates, credential validity, and resume source material. Never store passwords, OTPs, or private account credentials here.

Additional platforms should get their own state file, for example `state/linkedin-profile.json`, using the same structure as the Naukri file.

## Git workflow

This workspace is tracked in the local Git repository. After each completed resume or profile update, include its editable source, generated files, relevant profile state, and changelog entry in a commit. Keep generated deliverables and supplied source resumes tracked unless Lukmaan asks otherwise.
