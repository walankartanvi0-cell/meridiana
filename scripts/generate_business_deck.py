"""
Generate a professional, Microsoft PowerPoint-compatible 12-slide Meridiana deck.

Run from anywhere:
    python scripts/generate_business_deck.py

The output file is written to the repository root as
Meridiana_Business_Deck_MS_PPT.pptx.

Compatibility notes:
    - Standard Office Open XML (.pptx), no macros or external add-ins.
    - Calibri font is used for reliable rendering in older PowerPoint versions.
    - Only standard shapes, text boxes and tables are used.
    - No secrets or credentials are included in the deck.
"""

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "Meridiana_Business_Deck_MS_PPT.pptx"

NAVY = RGBColor(7, 20, 38)
NAVY_2 = RGBColor(13, 34, 61)
NAVY_3 = RGBColor(20, 48, 82)
GOLD = RGBColor(201, 162, 39)
GOLD_LIGHT = RGBColor(224, 193, 94)
WHITE = RGBColor(255, 255, 255)
LIGHT = RGBColor(231, 238, 247)
MUTED = RGBColor(148, 166, 190)
GREEN = RGBColor(64, 200, 128)
AMBER = RGBColor(240, 190, 70)
LINE = RGBColor(38, 66, 101)

SLIDE_W = 13.333
SLIDE_H = 7.5
FONT = "Calibri"


def set_background(slide, color=NAVY):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, 0, 0, Inches(SLIDE_W), Inches(SLIDE_H)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    tree = slide.shapes._spTree
    tree.remove(shape._element)
    tree.insert(2, shape._element)
    return shape


def textbox(
    slide,
    x,
    y,
    w,
    h,
    text,
    size=14,
    color=LIGHT,
    bold=False,
    align=PP_ALIGN.LEFT,
    valign=MSO_ANCHOR.TOP,
    font=FONT,
    margin=0.04,
    spacing=4,
    italic=False,
):
    shape = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    frame = shape.text_frame
    frame.clear()
    frame.word_wrap = True
    frame.margin_left = Inches(margin)
    frame.margin_right = Inches(margin)
    frame.margin_top = Inches(margin)
    frame.margin_bottom = Inches(margin)
    frame.vertical_anchor = valign

    for index, line in enumerate(text.split("\n")):
        paragraph = frame.paragraphs[0] if index == 0 else frame.add_paragraph()
        paragraph.text = line
        paragraph.alignment = align
        paragraph.space_after = Pt(spacing)
        for run in paragraph.runs:
            run.font.size = Pt(size)
            run.font.bold = bold
            run.font.italic = italic
            run.font.name = font
            run.font.color.rgb = color
    return shape


def rect(slide, x, y, w, h, fill, line=None, shape_type=MSO_SHAPE.RECTANGLE):
    shape = slide.shapes.add_shape(
        shape_type, Inches(x), Inches(y), Inches(w), Inches(h)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill
    if line is None:
        shape.line.fill.background()
    else:
        shape.line.color.rgb = line
        shape.line.width = Pt(1)
    return shape


def header(slide, title, kicker=None):
    set_background(slide)
    rect(slide, 0.62, 0.48, 0.10, 0.58, GOLD)
    textbox(slide, 0.86, 0.40, 11.8, 0.62, title, size=28, color=WHITE, bold=True)
    if kicker:
        textbox(slide, 0.88, 1.00, 11.6, 0.28, kicker, size=12, color=GOLD_LIGHT)
    rect(slide, 0.62, 1.34, 12.08, 0.018, GOLD)


def footer(slide, index, total=12):
    textbox(
        slide,
        0.62,
        7.04,
        8.0,
        0.24,
        "MERIDIANA  |  M&A ADVISORY PLATFORM",
        size=9,
        color=MUTED,
        spacing=0,
    )
    textbox(
        slide,
        11.55,
        7.04,
        1.15,
        0.24,
        f"{index:02d} / {total:02d}",
        size=9,
        color=MUTED,
        align=PP_ALIGN.RIGHT,
        spacing=0,
    )


def card(slide, x, y, w, h, title, body, accent=GOLD, body_size=12):
    rect(slide, x, y, w, h, NAVY_2, line=LINE, shape_type=MSO_SHAPE.ROUNDED_RECTANGLE)
    rect(slide, x, y, 0.055, h, accent)
    textbox(slide, x + 0.20, y + 0.14, w - 0.36, 0.35, title, size=15, color=accent, bold=True)
    textbox(slide, x + 0.20, y + 0.52, w - 0.38, h - 0.64, body, size=body_size, color=LIGHT)


def bullet_list(slide, x, y, w, h, items, size=13, color=LIGHT, gap=7):
    text = "\n".join(f"•  {item}" for item in items)
    return textbox(slide, x, y, w, h, text, size=size, color=color, spacing=gap)


def table(slide, x, y, w, h, data, widths, header=True, font_size=11.5):
    rows, cols = len(data), len(data[0])
    graphic = slide.shapes.add_table(rows, cols, Inches(x), Inches(y), Inches(w), Inches(h))
    tbl = graphic.table
    for col, width in enumerate(widths):
        tbl.columns[col].width = Inches(width)

    for row_index, row in enumerate(data):
        for col_index, value in enumerate(row):
            cell = tbl.cell(row_index, col_index)
            cell.text = value
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.08)
            cell.margin_right = Inches(0.08)
            cell.margin_top = Inches(0.04)
            cell.margin_bottom = Inches(0.04)
            cell.fill.solid()
            cell.fill.fore_color.rgb = GOLD if (header and row_index == 0) else NAVY_2
            for paragraph in cell.text_frame.paragraphs:
                paragraph.space_after = Pt(0)
                for run in paragraph.runs:
                    run.font.name = FONT
                    run.font.size = Pt(font_size)
                    run.font.bold = header and row_index == 0
                    run.font.color.rgb = NAVY if (header and row_index == 0) else LIGHT
                    if value.startswith("http"):
                        run.hyperlink.address = value
    return graphic


def add_slide(prs, title, kicker, notes, index):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    header(slide, title, kicker)
    footer(slide, index)
    slide.notes_slide.notes_text_frame.text = notes
    return slide


def build():
    prs = Presentation()
    prs.slide_width = Inches(SLIDE_W)
    prs.slide_height = Inches(SLIDE_H)
    prs.core_properties.title = "Meridiana — Business Deck (MS PowerPoint Compatible)"
    prs.core_properties.author = "Tejal Walankar (YF18A)"
    prs.core_properties.subject = "M&A Advisory Website and Confidential Client Portal"
    prs.core_properties.keywords = "Meridiana, business deck, PowerPoint, M&A"
    prs.core_properties.comments = "Standard .pptx with Calibri, standard shapes, notes and no macros."

    # ------------------------------------------------------------------ Slide 1
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide)
    rect(slide, 0, 0, SLIDE_W, 0.18, GOLD)
    rect(slide, 0.85, 1.55, 0.12, 2.05, GOLD)
    textbox(slide, 1.15, 1.50, 10.8, 1.05, "MERIDIANA", size=54, color=WHITE, bold=True)
    textbox(
        slide,
        1.17,
        2.62,
        10.6,
        0.85,
        "M&A Advisory Website and Confidential Client Portal",
        size=23,
        color=GOLD_LIGHT,
    )
    textbox(
        slide,
        1.17,
        3.70,
        10.6,
        0.55,
        "A full-stack platform built with Next.js, Node.js/Express and MongoDB",
        size=16,
        color=LIGHT,
    )
    rect(slide, 1.17, 4.55, 5.6, 0.02, LINE)
    textbox(slide, 1.17, 4.78, 10.6, 0.85,
            "Prepared by  Tejal Walankar (YF18A / 9250)\nNovember 2026",
            size=14, color=MUTED)
    link = textbox(slide, 1.17, 6.10, 10.6, 0.35,
                   "Live project: https://meridiana-rosy.vercel.app/",
                   size=12, color=GOLD_LIGHT)
    for paragraph in link.text_frame.paragraphs:
        for run in paragraph.runs:
            run.hyperlink.address = "https://meridiana-rosy.vercel.app/"
    footer(slide, 1)
    slide.notes_slide.notes_text_frame.text = (
        "Introduce yourself and the project. Meridiana is a premium advisory platform "
        "for lower-middle-market mergers and acquisitions. The goal was to build not just "
        "a marketing website, but a complete working portal where buyers, sellers, "
        "advisors and administrators can manage every stage of a transaction securely. "
        "Mention that the project is already deployed and that the live links appear "
        "throughout the deck."
    )

    # ------------------------------------------------------------------ Slide 2
    notes = (
        "Give the big picture in 45 to 60 seconds. Emphasize that this is not a static "
        "demo: it has real authentication, database records, server-side authorization, "
        "file uploads and a deployed backend connected to MongoDB Atlas. Explain that the "
        "public website is the front door, while the portal is the private working area. "
        "A visitor can request a consultation and register as a buyer or seller. Once "
        "inside, each role sees a different dashboard. The project was developed in eight "
        "stages, all of which are complete."
    )
    slide = add_slide(prs, "Executive Summary", "What was built and where to find it", notes, 2)
    card(slide, 0.70, 1.65, 3.85, 1.55, "Public website",
         "Brand presence, expertise pages, industries, consultation and contact forms.", body_size=12)
    card(slide, 4.74, 1.65, 3.85, 1.55, "Secure portal",
         "Buyer, seller, advisor and admin dashboards with role-specific tools.", accent=GOLD_LIGHT, body_size=12)
    card(slide, 8.78, 1.65, 3.85, 1.55, "Transaction workspace",
         "Deals, pipeline, documents, NDAs, meetings, tasks, messages and analytics.", body_size=12)
    card(slide, 0.70, 3.45, 5.85, 1.55, "Live deployment",
         "Frontend on Vercel, Express API on Render, MongoDB Atlas database.", accent=GREEN, body_size=12)
    card(slide, 6.72, 3.45, 5.91, 1.55, "Source code",
         "Clean public GitHub repository with setup documentation and env templates.", accent=GREEN, body_size=12)
    table(slide, 0.70, 5.35, 11.93, 1.10,
          [["Website", "https://meridiana-rosy.vercel.app/"],
           ["Repository", "https://github.com/walankartanvi0-cell/meridiana"]],
          [2.0, 9.93], header=False, font_size=12)

    # ------------------------------------------------------------------ Slide 3
    notes = (
        "Explain the business problem before discussing technology. In a typical M&A "
        "transaction, founders and advisors exchange confidentiality agreements, financial "
        "documents, meeting notes and task lists. When these live in personal email accounts "
        "or shared drives, it becomes hard to know who has access, what is current and what "
        "still needs to be done. Use a concrete example: a seller uploads a confidential "
        "memo, a buyer requests an NDA, an advisor schedules a meeting and the admin needs "
        "pipeline visibility. Tie this back to the brand promise: confidential by design."
    )
    slide = add_slide(prs, "The Problem", "Why a dedicated M&A platform was needed", notes, 3)
    problems = [
        ("Scattered information", "Documents and updates live across emails, spreadsheets and folders."),
        ("Weak confidentiality", "It is difficult to control who can see sensitive transaction files."),
        ("Manual tracking", "Deal stages, tasks and meetings are tracked by hand and easily missed."),
        ("Poor client experience", "Buyers and sellers lack a single clear view of progress."),
    ]
    for i, (title, body) in enumerate(problems):
        card(slide, 0.70 + (i % 2) * 6.05, 1.70 + (i // 2) * 2.25, 5.87, 1.85,
             title, body, accent=AMBER if i % 2 else GOLD, body_size=13)
    textbox(slide, 0.72, 6.35, 11.9, 0.5,
            "Result: risk of leaks, duplicated work and a fragmented client experience.",
            size=15, color=GOLD_LIGHT, bold=True)

    # ------------------------------------------------------------------ Slide 4
    notes = (
        "Describe how the application solves the problem. The solution has two layers: a "
        "public website for enquiries and a private authenticated portal for transaction "
        "work. The key design decision was to make the deal the central object. A deal holds "
        "its stage, value, EBITDA, assigned advisor and buyer interest, and collaboration "
        "records can be attached to it. Explain that confidentiality is enforced "
        "technically: buyers cannot see other buyers' saved opportunities, sellers see only "
        "their own transaction, advisors see assigned deals and the admin sees everything. "
        "These rules are enforced on the server."
    )
    slide = add_slide(prs, "The Solution", "One secure workspace for the whole transaction", notes, 4)
    rect(slide, 4.95, 3.05, 3.45, 1.15, GOLD, shape_type=MSO_SHAPE.ROUNDED_RECTANGLE)
    textbox(slide, 5.10, 3.28, 3.15, 0.65, "DEAL\nCentral transaction record",
            size=15, color=NAVY, bold=True, align=PP_ALIGN.CENTER, spacing=2)
    satellites = [
        (0.75, 1.70, "Documents", "Secure files with role-based visibility."),
        (8.98, 1.70, "NDAs", "Requests, approvals and signature tracking."),
        (0.75, 4.55, "Meetings", "Scheduling, attendees and deal links."),
        (8.98, 4.55, "Tasks & Messages", "Assignments, conversations and read tracking."),
    ]
    for x, y, title, body in satellites:
        card(slide, x, y, 3.55, 1.45, title, body, body_size=11.5)
    for x1, y1, x2, y2 in [(4.30, 2.45, 5.15, 3.35), (8.75, 2.45, 8.25, 3.35),
                            (4.30, 3.85, 5.15, 3.90), (8.75, 5.00, 8.25, 4.20)]:
        line = rect(slide, min(x1, x2), min(y1, y2), abs(x2 - x1) or 0.02,
                    abs(y2 - y1) or 0.02, GOLD_LIGHT)
        line.line.fill.background()

    # ------------------------------------------------------------------ Slide 5
    notes = (
        "Walk through each role as a persona. A buyer looks for acquisitions, saves "
        "opportunities, requests NDAs and communicates with the advisory team. A seller "
        "maintains a business profile and follows transaction progress and buyer interest. "
        "An advisor manages assigned deals, pipelines, documents, NDAs, meetings, tasks and "
        "messages. An admin has full platform oversight. Emphasize that public registration "
        "creates only buyers and sellers; advisor and admin accounts are created by an "
        "administrator. Role checks are enforced by the API, not only the interface."
    )
    slide = add_slide(prs, "Users and Roles", "Four personas, clearly separated permissions", notes, 5)
    table(slide, 0.70, 1.70, 11.93, 4.60,
          [["Role", "Primary responsibilities", "Access level"],
           ["Buyer", "Browse and save opportunities, request NDAs, view shared documents, meetings, tasks and messages", "Own activity only"],
           ["Seller", "Maintain business profile, track transaction progress and buyer interest, collaborate with advisor", "Own transaction only"],
           ["Advisor", "Manage assigned deals, buyer/seller pipelines, deal progress and all collaboration records", "Assigned deals only"],
           ["Admin", "Manage users, buyers, sellers, all deals, pipeline, analytics and every collaboration record", "Full platform access"]],
          [1.55, 8.10, 2.28], font_size=12)
    textbox(slide, 0.72, 6.55, 11.9, 0.35,
            "Public registration creates Buyer and Seller accounts only. Admin and Advisor accounts are created by an administrator.",
            size=11.5, color=GOLD_LIGHT, italic=True)

    # ------------------------------------------------------------------ Slide 6
    notes = (
        "Group the features into three themes. Trust and access: authentication, role-based "
        "dashboards and account settings. Transaction management: deals, saved opportunities, "
        "pipeline views and analytics. Collaboration workspace: documents, NDAs, meetings, "
        "tasks, messages and notifications. Emphasize that all features are live and connected "
        "to the database, not placeholder screens. Offer to demonstrate a flow: register a "
        "buyer, create a deal as admin and send a message from the admin messages page."
    )
    slide = add_slide(prs, "Key Features", "A complete transaction collaboration suite", notes, 6)
    features = [
        ("Authentication", "Register, login, JWT sessions, logout and password change."),
        ("Role dashboards", "Tailored overview and quick links for every role."),
        ("Deal management", "Stages, values, EBITDA, notes, saved opportunities."),
        ("Pipeline & analytics", "Stage counts, totals and platform metrics."),
        ("Documents", "Secure upload/download with type and size checks."),
        ("NDAs", "Buyer requests, approvals and signature tracking."),
        ("Meetings", "Scheduling, attendees, agendas and status."),
        ("Tasks", "Assignment, priority, due dates and status."),
        ("Messages", "Deal-linked conversations with read tracking."),
        ("Notifications", "In-app alerts for important platform activity."),
    ]
    for i, (title, body) in enumerate(features):
        x = 0.70 + (i % 2) * 6.05
        y = 1.62 + (i // 2) * 1.03
        card(slide, x, y, 5.87, 0.92, title, body, body_size=10.5)

    # ------------------------------------------------------------------ Slide 7
    notes = (
        "Explain why each technology was chosen and how it satisfies the organization's "
        "mandated stack. Next.js provides file-system routing and production-ready builds; "
        "the frontend is in the frontend folder and runs on port 3000. Express with TypeScript "
        "provides the REST API in the backend folder on port 5000. MongoDB with Mongoose "
        "stores all application data, and local development can start its own MongoDB "
        "automatically. JWT and bcrypt handle authentication. Conclude by stating that the "
        "stack is exactly Next.js, Node/Express and MongoDB as required."
    )
    slide = add_slide(prs, "Technology Stack", "Following the mandated full-stack standard", notes, 7)
    table(slide, 0.70, 1.70, 11.93, 4.75,
          [["Layer", "Technology", "Purpose"],
           ["Frontend", "Next.js 16, React 19, TypeScript, Tailwind CSS v4", "Responsive website and dashboards"],
           ["Backend", "Node.js + Express.js, TypeScript", "REST API and business logic"],
           ["Database", "MongoDB Atlas with Mongoose", "Persistent application data"],
           ["Authentication", "JWT + bcrypt", "Secure sessions and hashed passwords"],
           ["Quality", "express-validator, ESLint, TypeScript", "Validation and code quality"],
           ["Hosting", "Vercel + Render", "Production deployment"],
           ["Version control", "Git + GitHub", "Source code and collaboration"]],
          [1.85, 5.10, 4.98], font_size=11.5)
    textbox(slide, 0.72, 6.65, 11.9, 0.3,
            "Requirement check: Next.js  ✓    Node.js + Express  ✓    MongoDB  ✓",
            size=12, color=GREEN, bold=True)

    # ------------------------------------------------------------------ Slide 8
    notes = (
        "Explain the runtime flow step by step. A user signs in on the frontend, which sends "
        "a POST request to /api/auth/login. The backend verifies the password hash, signs a "
        "JWT and returns it. The frontend stores the token and includes it in later requests. "
        "For protected requests, the backend verifies the token and role, validates input and "
        "then queries MongoDB. Explain CORS simply: the browser blocks a website from calling "
        "a different domain unless the API explicitly allows it, so the production API has "
        "CLIENT_URL set to the Vercel URL. Uploaded documents are stored on the backend and "
        "served through authenticated download endpoints."
    )
    slide = add_slide(prs, "Architecture and Data Flow", "How a request travels through the system", notes, 8)
    flow = [
        (0.70, 2.00, 2.55, "Browser", "User opens the live site on Vercel."),
        (3.65, 2.00, 2.55, "Next.js", "Frontend calls the REST API."),
        (6.60, 2.00, 2.55, "Express API", "JWT, role check and validation."),
        (9.55, 2.00, 3.08, "MongoDB Atlas", "Users, deals and collaboration data."),
    ]
    for x, y, w, title, body in flow:
        card(slide, x, y, w, 1.55, title, body, body_size=11)
    for x in [3.30, 6.25, 9.20]:
        arrow = rect(slide, x, 2.62, 0.30, 0.28, GOLD_LIGHT, shape_type=MSO_SHAPE.RIGHT_ARROW)
        arrow.line.fill.background()
    card(slide, 0.70, 4.10, 5.85, 1.55, "Security checks on every request",
         "protect() verifies JWT; authorize() checks role; validators check input before the controller runs.",
         accent=GREEN, body_size=11.5)
    card(slide, 6.78, 4.10, 5.85, 1.55, "CORS and configuration",
         "Only the configured CLIENT_URL is allowed in production. Local development allows any localhost port.",
         accent=GOLD_LIGHT, body_size=11.5)
    textbox(slide, 0.72, 6.05, 11.9, 0.6,
            "Local development: npm run dev starts backend and frontend together with an automatic local MongoDB.",
            size=13, color=LIGHT)

    # ------------------------------------------------------------------ Slide 9
    notes = (
        "This slide builds confidence. Explain that security was a core requirement. Role "
        "checks are enforced server-side; input validation prevents hostile data; error "
        "handling returns predictable JSON. Real credentials live in backend/.env, which is "
        "gitignored; the repository contains only .env.example templates. Summarize "
        "verification: TypeScript compilation, ESLint, production builds and hostile-input "
        "and UI test suites all passed."
    )
    slide = add_slide(prs, "Security and Quality", "Protecting confidential client information", notes, 9)
    textbox(slide, 0.72, 1.62, 5.6, 0.35, "SECURITY MEASURES", size=14, color=GOLD, bold=True)
    bullet_list(slide, 0.74, 2.05, 5.65, 3.9, [
        "Passwords hashed with bcrypt; JWT on protected routes",
        "Role-based authorization enforced on the server",
        "Input validation on all forms and API routes",
        "Clean error envelopes; malformed IDs return 400",
        "Upload type and size limits with generated filenames",
        "No secrets committed; environment variables only",
    ], size=13)
    textbox(slide, 6.85, 1.62, 5.6, 0.35, "QUALITY CHECKS", size=14, color=GOLD, bold=True)
    checks = [
        ("npm run typecheck", "TypeScript compilation passes"),
        ("npm run lint", "ESLint passes"),
        ("Production builds", "Backend and frontend build successfully"),
        ("Hostile-input tests", "Invalid IDs, tokens and roles handled safely"),
        ("UI flow tests", "Registration, login and dashboards verified"),
    ]
    for i, (label, detail) in enumerate(checks):
        y = 2.02 + i * 0.82
        rect(slide, 6.88, y + 0.06, 0.22, 0.22, GREEN, shape_type=MSO_SHAPE.OVAL)
        textbox(slide, 7.25, y, 5.2, 0.7, f"{label}\n{detail}", size=11.5, color=LIGHT, spacing=1)

    # ------------------------------------------------------------------ Slide 10
    notes = (
        "Demonstrate the links. Open the website, then the health endpoint. The health "
        "response should show database connected, proving the deployed API can reach Atlas. "
        "Explain the two-host setup: Vercel for Next.js and Render for Express. The backend "
        "URL is injected into the frontend through NEXT_PUBLIC_API_URL, and CLIENT_URL is set "
        "to the Vercel URL for CORS. For teammates, give the short local setup commands and "
        "note that the first start downloads a MongoDB binary of about 780 MB."
    )
    slide = add_slide(prs, "Deployment and Live Links", "Everything is online and handover-ready", notes, 10)
    table(slide, 0.70, 1.70, 11.93, 2.25,
          [["Resource", "Link"],
           ["Website", "https://meridiana-rosy.vercel.app/"],
           ["API health check", "https://meridiana-api.onrender.com/api/health"],
           ["GitHub repository", "https://github.com/walankartanvi0-cell/meridiana"]],
          [2.6, 9.33], font_size=12)
    card(slide, 0.70, 4.25, 5.85, 1.65, "Production setup",
         "Frontend: Vercel (root directory frontend). Backend: Render via render.yaml. Database: MongoDB Atlas.",
         accent=GREEN, body_size=11.5)
    card(slide, 6.78, 4.25, 5.85, 1.65, "Secret handling",
         "Environment variables are set in hosting dashboards. No real credentials are stored in GitHub.",
         accent=GOLD_LIGHT, body_size=11.5)
    textbox(slide, 0.72, 6.20, 11.9, 0.55,
            "Local setup: clone the repo → npm install in frontend and backend → copy .env examples → set JWT_SECRET → npm run dev",
            size=11.5, color=LIGHT)

    # ------------------------------------------------------------------ Slide 11
    notes = (
        "Be transparent. A fresh clone was tested exactly as a new teammate would do it, "
        "confirming the README instructions and env templates work. Describe realistic "
        "limitations: Render's free service sleeps when idle, so the first request after a "
        "gap can be slow; uploaded documents use local disk and are not permanently stored "
        "on the free tier. Address payments directly: the platform does not charge users, so "
        "no payment gateway was built. End with lessons learned: most issues came from "
        "configuration details — ports, CORS and environment variables — not application code."
    )
    slide = add_slide(prs, "Testing, Limitations and Learnings", "Verified, with realistic production notes", notes, 11)
    textbox(slide, 0.72, 1.62, 5.6, 0.35, "VERIFIED", size=14, color=GREEN, bold=True)
    bullet_list(slide, 0.74, 2.05, 5.65, 3.9, [
        "Typecheck, lint and production builds pass",
        "Registration, login and role dashboards work",
        "Deals, documents, NDAs, meetings, tasks and messages tested",
        "CORS verified from the live Vercel origin",
        "Fresh-clone verification passed",
    ], size=12.5)
    textbox(slide, 6.85, 1.62, 5.6, 0.35, "LIMITATIONS & LEARNINGS", size=14, color=AMBER, bold=True)
    bullet_list(slide, 6.87, 2.05, 5.65, 3.9, [
        "Free Render services sleep; first request may take ~30 seconds",
        "Uploaded files are not permanent on the free tier",
        "No payment gateway — out of scope for this platform",
        "Most issues were configuration: ports, CORS and env files",
        "Documentation in README makes handover straightforward",
    ], size=12.5, color=LIGHT)

    # ------------------------------------------------------------------ Slide 12
    notes = (
        "Close confidently. Summarize that the project started as an idea for a confidential "
        "M&A workspace and now exists as a working, deployed product with a public website, "
        "four role-based dashboards and a complete transaction collaboration suite. Restate "
        "that the three links on slide 10 are the handover package. Mention next steps as "
        "enhancements, not missing work: rate limiting, persistent storage and optional "
        "payments only if explicitly requested. Invite questions and offer a live walkthrough."
    )
    slide = add_slide(prs, "Conclusion and Next Steps", "Status: complete, deployed and ready for handover", notes, 12)
    rect(slide, 0.70, 1.70, 11.93, 1.10, NAVY_2, line=GOLD, shape_type=MSO_SHAPE.ROUNDED_RECTANGLE)
    textbox(slide, 1.00, 1.95, 11.3, 0.65,
            "All 8 planned stages delivered  •  Source code on GitHub  •  Live site on Vercel  •  API on Render",
            size=16, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
    textbox(slide, 0.72, 3.15, 5.6, 0.35, "POSSIBLE NEXT STEPS", size=14, color=GOLD, bold=True)
    bullet_list(slide, 0.74, 3.58, 5.65, 2.5, [
        "Add rate limiting to auth and enquiry endpoints",
        "Add persistent or cloud storage for uploads",
        "Add admin audit logs",
        "Add payments only if explicitly required",
    ], size=12.5)
    textbox(slide, 6.85, 3.15, 5.6, 0.35, "HANDOVER PACKAGE", size=14, color=GOLD, bold=True)
    bullet_list(slide, 6.87, 3.58, 5.65, 2.5, [
        "GitHub repository with README and env templates",
        "Live website and API health endpoint",
        "Business deck with setup and role details",
        "Teammates can clone and run their own local copy",
    ], size=12.5)
    rect(slide, 0.70, 6.25, 11.93, 0.018, GOLD)
    textbox(slide, 0.72, 6.42, 11.9, 0.4,
            "Thank you — questions and live walkthrough welcome",
            size=14, color=GOLD_LIGHT, align=PP_ALIGN.CENTER)

    prs.save(OUTPUT)
    print(f"Created: {OUTPUT}")
    print(f"Slides: {len(prs.slides)}")


if __name__ == "__main__":
    build()
