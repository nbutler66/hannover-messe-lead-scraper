# Hannover Messe attendee automation

An automation I built with Claude Code that remote-controlled an iPhone, moved through the attendee list in the Hannover Messe event app and recorded each attendee's name, title, company and country. The goal was to map attendees ahead of Hannover Messe, the industrial trade show in Germany, so we could prepare before the show.

I'm a marketer by background and I don't write code by hand. I built this by describing what I needed to Claude Code in the terminal and working through the setup with it, using Python and Xcode.

The rebuilt pipeline in this repo can be demonstrated with the sample screens included here.

---

## The problem

Hannover Messe draws a large crowd and the event app held a pool of about 18,000 contacts. Going through that list by hand, opening each profile and typing the details into a spreadsheet, is slow and nobody keeps it up for long.

Before a show, the sales team wants to know who will be there, which companies they come from and which of them are worth meeting, so the team can prepare. At Mesh I prepared sales teams for trade shows by using AI to pull attendee and exhibitor data and flag the highest-value contacts, so reps could book meetings before each event. This project was the Hannover Messe version of that work.

The attendee list existed only in the event's iPhone app. There was no web version and no export. So I had the computer drive the phone instead of working from a website or a file.

## Who used it

- **Built by:** me, at Mesh Systems in 2026.
- **Used by:** I filtered the captured list down to a smaller group of people who were high value to the company, enriched them in Clay to find contact information and gave that list to our CEO and VP of Business Development for the show.
- **Status:** the run was stopped before it finished going through the full list. We ran out of time before the team left for the show, so we switched to a simpler solution. It was more error prone but good enough to do the job.

## Architecture

```mermaid
flowchart LR
    A[Mac running<br/>Claude Code in Terminal] --> B[Automation built<br/>with Claude Code and Python]
    B --> C[iPhone connected<br/>by USB through Xcode]
    C --> D[Hannover Messe event app<br/>registered attendee account]
    D --> E[Attendee list<br/>about 18,000 contacts]
    C --> F[Screenshots]
    F --> G[Python script reads text<br/>off each screenshot]
    G --> H[CSV with name, title,<br/>company, country]
    H --> I[Claude reviews rows and fixes<br/>or removes failed sniff tests]
    I --> J[Filter to high-value people]
    J --> K[Enrich in Clay to find<br/>contact information]
    K --> L[List for the CEO and<br/>VP of Business Development]
```

## How it worked, step by step

1. **Connect the phone.** The iPhone was connected to the Mac by USB and accessed through Xcode.
2. **Describe the job to Claude Code.** I worked in Claude Code in the terminal and explained the task: go through the attendee list in the event app and record each person.
3. **Work through the app.** The automation worked entirely on the app's front end. It worked through the app's normal interface with a registered attendee account, scrolling and tapping through the app the way a person would.
4. **Capture each screen.** It took screenshots as it moved through the list.
5. **Read the text.** A Python script read the text off the screenshots and wrote it to a CSV. For each attendee it captured name, title, company and country. Each contact took about 20 to 30 seconds.
6. **Review the rows.** Claude reviewed the rows for fields that failed a sniff test, such as someone named "Student", and corrected or removed them.
7. **Narrow and enrich.** I filtered the captured list down to a smaller group of people who were high value to the company and enriched them in Clay to find contact information.
8. **Hand it over.** I gave that list to our CEO and VP of Business Development for the show.
9. **Stop point.** The run was stopped before it finished because we ran out of time before the team left for the show. We switched to a simpler solution that was more error prone but good enough to do the job.

## The artifacts

### The original code

I no longer have the original code, so this repo contains a **clean rebuild of the parsing half of the pipeline**, written for this portfolio in December 2026 and labeled as a rebuild. It shows how captured screens become a clean attendee list. It does not drive a phone.

| File | What it is |
|---|---|
| [`src/parse_screens.py`](src/parse_screens.py) | Reads screen captures, turns them into text, groups the lines into name, title, company and country, removes duplicates and writes a CSV. Can add an illustrative persona flag. |
| [`src/mock_phone.py`](src/mock_phone.py) | A stand-in for the phone control step that replays saved sample screens, so the pipeline runs on a laptop. |
| [`sample/screens/`](sample/screens/) | Three mock event app screens with fictional attendees. |
| [`sample/ocr_text/`](sample/ocr_text/) | The text for those screens, used when OCR isn't installed. |
| [`sample/sample-attendees-output.csv`](sample/sample-attendees-output.csv) | The output of running the rebuild on the sample screens. |

### Original control approach

The iPhone was connected to the Mac by USB and accessed through Xcode. The automation worked entirely on the app's front end, scrolling and tapping through the app the way a person would, and took screenshots as it went. A Python script then read the text off the screenshots and wrote it to a CSV.

## Results

- Each contact took about 20 to 30 seconds to capture.
- The app held a pool of about 18,000 contacts.
- The run was stopped before it finished and I don't have a count of how many attendees were captured.
- The captured list was filtered down to a smaller group of high-value people, enriched in Clay to find contact information and given to our CEO and VP of Business Development for the show.

To put the speed in context: at 20 to 30 seconds per contact, capturing the full pool of about 18,000 would have taken about 100 hours of continuous running. This is an estimate based on those two figures rather than a measured result.

## What I'd improve next

- Start earlier, so the full capture has time to finish before the team leaves for the show.
- Build a simpler fallback into the plan from the start and check its error rate, since the simpler solution we switched to was more error prone.
- Add a review step that flags rows failing a sniff test, such as a name like "Student", so the cleanup is consistent every time.
- Build the filtering to high-value people and the Clay enrichment into the pipeline, so the list comes out ready to hand over.

## How to run the rebuild

You need Python 3.9 or newer. Nothing else is required for the sample run.

```
python src/mock_phone.py sample/screens captured/
python src/parse_screens.py sample/screens --ocr-text sample/ocr_text --out attendees.csv --flag-personas
```

If you install Tesseract OCR, the parser reads the images directly and the saved text files aren't needed.

## About the data and the approach

- Every person and company in the sample screens and output is fictional. No attendee data from Hannover Messe or Mesh Systems is published here.
- This repo documents an automation I built for internal event preparation. The rebuild deliberately leaves out phone control and isn't meant to be pointed at any live app. Anyone repeating this kind of work should check the terms of the app and the event first.
