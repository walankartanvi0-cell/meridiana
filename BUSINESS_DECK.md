# Meridiana — 12-Page Business Deck

**Prepared by:** Tejal Walankar (YF18A / 9250)
**Project:** Meridiana — M&A Advisory Website + Client Portal
**Purpose:** Project handover and demonstration for teammates and managers

> **Important:** This deck intentionally does **not** contain passwords, Atlas connection strings, or any other secrets. Admin access details must be shared separately through a secure channel.

---

## How to use this document

Each of the 12 sections below corresponds to one slide/page of the deck. For every slide:

- **On-slide content** is the text that should appear on the slide. Keep it short.
- **Speaker notes** explain what to say when presenting. These are detailed so that any teammate can present the project confidently.
- **Visual suggestion** tells you what screenshot or diagram to place on the slide.

Recommended format: 16:9 PowerPoint or Google Slides, dark navy background with gold accents (matching the website), maximum 6–8 lines of text per slide.

---

## Slide 1 — Title

### On-slide content

**MERIDIANA**
M&A Advisory Website and Confidential Client Portal

**Full-stack web application**
Next.js · Node.js/Express · MongoDB

**Prepared by:** Tejal Walankar (YF18A)
**Date:** November 2026

### Speaker notes

Introduce yourself and the project in one or two sentences. Meridiana is a premium advisory platform for lower-middle-market mergers and acquisitions. The goal was not just to build a marketing website, but a complete working portal where buyers, sellers, advisors and administrators can manage every stage of a transaction securely.

Mention that the project is already deployed and that the live links will be shown later in the deck. Established context: the project followed the organization's mandated stack — Next.js for the frontend, Node.js with Express for the backend, and MongoDB for the database.

### Visual suggestion

Use the Meridiana logo/text from the live homepage with a dark navy background and a subtle gold divider line.

---

## Slide 2 — Executive Summary

### On-slide content

**What was built**

A secure, role-based M&A workspace covering:

- Public marketing website with enquiry forms
- Buyer, seller, advisor and admin registration/login
- Role-specific dashboards
- Deal management and transaction pipeline
- Documents, NDAs, meetings, tasks and messages
- Analytics, notifications and account settings
- Live deployment on Vercel and Render

**Live website:** https://meridiana-rosy.vercel.app/
**Source code:** https://github.com/walankartanvi0-cell/meridiana

### Speaker notes

Give the "big picture" in 45–60 seconds. Emphasize that the application is not a static demo: it has real authentication, real database records, server-side authorization, file uploads and a deployed backend connected to MongoDB Atlas.

Explain that the public website is the front door for prospective clients, while the portal is the private working area. A visitor can read about the firm, request a consultation and then register as a buyer or seller. Once inside, each role sees a different dashboard with only the tools and data relevant to them.

Point out that the project was developed in stages: foundation and design, backend and authentication, dashboards, deal management, collaboration tools, quality testing, and finally deployment. All eight planned stages are now complete.

### Visual suggestion

Place the live homepage screenshot on the left and a small "Stage 1 → Stage 8" progress strip on the right.

---

## Slide 3 — The Problem

### On-slide content

**Why this project exists**

- M&A transactions involve sensitive information spread across emails, spreadsheets and folders.
- Buyers, sellers and advisors need a single, confidential place to collaborate.
- Manual tracking makes it easy to lose documents, miss meetings or lose visibility of deal progress.
- Generic tools are not designed around the M&A workflow.

**Result:** risk of leaks, duplicated work and poor client experience.

### Speaker notes

Explain the business problem before talking about technology. In a typical lower-middle-market transaction, founders and advisors exchange confidentiality agreements, financial documents, meeting notes and task lists. When these live in personal email accounts or shared drives, it becomes hard to know who has access, what is current, and what still needs to be done.

Use a concrete example: a seller uploads a confidential information memorandum, a buyer requests an NDA, an advisor schedules a management meeting, and the admin needs to see the overall pipeline. Without a dedicated platform, this becomes a chain of emails and attachments.

Tie this back to Meridiana's brand promise — "confidential by design." The platform was built to make confidentiality and visibility part of the product, not an afterthought.

### Visual suggestion

A simple "before" graphic: scattered email icons, spreadsheets and folders with a red cross, contrasted with one locked portal.

---

## Slide 4 — The Solution

### On-slide content

**One secure workspace for the whole transaction**

- Public website for enquiries and brand presence
- Private portal after login
- Four roles with clearly separated permissions
- Deal-centric structure: every document, NDA, meeting, task and message can be linked to a deal
- Admin oversight across the whole platform
- Hosted online and accessible from any browser

### Speaker notes

Describe how the application solves the problem. The solution has two layers. The first is the public website, which communicates the firm's expertise and allows visitors to request a consultation or register. The second is the authenticated portal, where the actual transaction work happens.

The key design decision was to make the **deal** the central object. A deal represents a transaction and holds its stage, value, EBITDA, assigned advisor, seller, buyer interest and progress. Collaboration records can be attached to that deal, so an advisor can open one deal and see its documents, NDAs, meetings, tasks and messages together.

Explain that the system enforces confidentiality technically, not just visually. A buyer cannot see another buyer's saved opportunities; a seller only sees their own transaction; an advisor sees only assigned deals; the admin sees everything. These rules are enforced on the server, so changing the frontend cannot bypass them.

### Visual suggestion

A central "Deal" box with five connected boxes: Documents, NDAs, Meetings, Tasks, Messages.

---

## Slide 5 — Users and Roles

### On-slide content

| Role | Main responsibilities |
| --- | --- |
| **Buyer** | Browse opportunities, save deals, request NDAs, access shared documents, meetings, tasks and messages |
| **Seller** | Maintain business profile, follow transaction progress, review buyer interest, collaborate with advisor |
| **Advisor** | Manage assigned deals, pipelines, documents, NDAs, meetings, tasks and messages |
| **Admin** | Manage users, buyers, sellers and all deals; view analytics; oversee documents, NDAs, meetings, tasks and messages |

Public registration creates **Buyer** and **Seller** accounts only. Advisor and admin accounts are created by an administrator.

### Speaker notes

Walk through each role as a persona.

A **buyer** is looking for acquisitions. They can view available opportunities, save the ones they are interested in, open deal details, request confidentiality and communicate with the advisory team.

A **seller** is exploring a sale or recapitalisation. They maintain a business profile and can see where their transaction stands, which buyers have expressed interest and what documents or meetings are pending.

An **advisor** runs the transaction day to day. They manage assigned deals, buyer and seller pipelines, deal progress, documents, NDAs, meetings, tasks and messages.

An **admin** has full platform oversight: user management, buyer and seller records, all deals, the transaction pipeline, analytics and every collaboration record.

Emphasize that role checks happen on the API, not only in the interface. The frontend hides links a user should not see, but the backend independently verifies the JWT and role on every protected request.

### Visual suggestion

Use four simple person icons with short capability lists. Keep the table readable — do not paste the whole permission matrix.

---

## Slide 6 — Key Features

### On-slide content

**Platform capabilities**

1. **Authentication** — registration, login, JWT sessions, logout, password change
2. **Dashboards** — tailored landing pages and quick links per role
3. **Deal management** — stages, values, EBITDA, notes, saved opportunities, pipeline analytics
4. **Documents** — secure upload/download, file-type and size checks, role-based visibility
5. **NDAs** — buyer requests, advisor/admin approval, signature tracking
6. **Meetings** — scheduling, attendees, agendas, deal links, status tracking
7. **Tasks** — assignment, priority, due dates and status
8. **Messages** — deal-linked conversations, recipients, read tracking and unread counts
9. **Notifications** — in-app alerts for important activity
10. **Analytics** — platform-level metrics for administrators

### Speaker notes

Group the features into three themes for a clearer story.

**Trust and access:** authentication, role-based dashboards and account settings. Passwords are hashed with bcrypt, and every protected request carries a JWT that the server verifies.

**Transaction management:** deals, saved opportunities, pipeline views and analytics. This is where the business value lives — the platform gives a clear line of sight from first contact to closing.

**Collaboration workspace:** documents, NDAs, meetings, tasks, messages and notifications. These features replace scattered emails and files with a structured, auditable record.

Mention that all of these features are live and connected to the database, not placeholder screens. If presenting to teammates, offer to open the live site and demonstrate one flow — for example, registering a buyer, creating a deal as admin and sending a message.

### Visual suggestion

Use screenshots of the admin dashboard and the deal pipeline. Optionally show the admin messages page added at `/dashboard/admin/messages`.

---

## Slide 7 — Technology Stack

### On-slide content

| Layer | Technology |
| --- | --- |
| Frontend | Next.js 16 (App Router), React 19, TypeScript, Tailwind CSS v4 |
| Backend | Node.js + Express.js, TypeScript |
| Database | MongoDB Atlas with Mongoose |
| Authentication | JWT + bcrypt |
| Validation | express-validator, central error handling |
| Hosting | Vercel (frontend), Render (backend) |
| Version control | Git + GitHub (public repository) |

This matches the organization's mandated full-stack standard.

### Speaker notes

Explain why each technology was chosen and how it satisfies the standard.

**Next.js** provides file-system routing, server components and production-ready builds. The frontend lives in the `frontend/` folder and runs on port 3000 locally.

**Express with TypeScript** provides the REST API. It lives in `backend/`, runs on port 5000 locally and exposes endpoints such as `/api/health`, `/api/auth`, `/api/deals` and `/api/documents`.

**MongoDB with Mongoose** stores users, profiles, deals, documents, NDAs, meetings, tasks, messages and notifications. The local development mode can start its own MongoDB instance automatically, so a new teammate does not need to install MongoDB.

**JWT and bcrypt** handle authentication safely. Tokens are stored in the browser and sent with protected requests; passwords are never stored in plain text.

Point out that the stack is exactly the one required by the organization: Next.js, Node/Express and MongoDB.

### Visual suggestion

A layered stack diagram: Browser → Next.js → Express API → MongoDB, with labels for JWT and hosting.

---

## Slide 8 — Architecture and Data Flow

### On-slide content

**How a request travels**

1. Browser opens the Next.js frontend on Vercel.
2. Frontend calls the Express API using `NEXT_PUBLIC_API_URL`.
3. API verifies JWT and role, validates input, then queries MongoDB Atlas.
4. API returns JSON; frontend updates the dashboard.
5. CORS allows only the configured production `CLIENT_URL`.

**Local development:** `npm run dev` starts both apps together with an automatic local MongoDB.

### Speaker notes

Explain the runtime flow step by step. A user signs in on the frontend. The frontend sends a POST request to `/api/auth/login`. The backend finds the user, compares the bcrypt hash, signs a JWT and returns it. The frontend stores the token and includes it in later requests.

For a protected request such as creating a deal, the backend runs `protect` to verify the token and `authorize` to check the role. Validators check the incoming data before the controller runs. If anything fails, a central error handler returns a consistent JSON error instead of crashing.

Explain CORS simply: the browser blocks a website from calling a different domain unless the API explicitly allows it. The production API therefore has `CLIENT_URL=https://meridiana-rosy.vercel.app`. During development, any localhost port is allowed, which avoids port mismatch problems.

Mention that uploaded documents are stored on the backend server's filesystem and protected by authenticated download endpoints. On the free hosting tier, that storage is not permanent — noted later under limitations.

### Visual suggestion

Use a numbered horizontal flow diagram with arrows and small lock icons at the JWT and CORS steps.

---

## Slide 9 — Security and Quality

### On-slide content

**Security measures**

- Passwords hashed with bcrypt; JWT on every protected route
- Role-based authorization on the server
- Input validation on all forms and API routes
- Safe error envelopes; malformed IDs return clean 400 errors
- Upload type/size restrictions and generated filenames
- No secrets committed — environment variables only

**Quality checks**

- `npm run typecheck` ✅
- `npm run lint` ✅
- Backend and frontend production builds ✅
- Hostile-input and UI flow tests passed ✅

### Speaker notes

This slide builds confidence. Explain that security was treated as a core requirement, not a final polish step.

Role checks are enforced server-side: even if someone manipulated the browser, the API would still reject unauthorized access. Input validation prevents malformed or hostile data from reaching the database. Error handling ensures the client always receives a predictable JSON response rather than a stack trace or a server crash.

Explain the secret handling rule clearly: real credentials live in `backend/.env`, which is gitignored. The repository only contains `.env.example` templates. The public GitHub repo has no real passwords or database URIs.

Summarize verification: TypeScript compilation, ESLint, production builds and earlier hostile-input/UI test suites all passed. This is why the live deployment is stable.

### Visual suggestion

Use a shield icon with four short labels: Auth, Roles, Validation, Secrets. Add small green checkmarks next to the quality commands.

---

## Slide 10 — Deployment and Live Links

### On-slide content

**Live deployment**

| Resource | Link |
| --- | --- |
| Website | https://meridiana-rosy.vercel.app/ |
| API health | https://meridiana-api.onrender.com/api/health |
| GitHub repository | https://github.com/walankartanvi0-cell/meridiana |

**How it was deployed**

- Frontend: Vercel, root directory `frontend`
- Backend: Render, using `render.yaml`
- Database: MongoDB Atlas
- Environment variables set in hosting dashboards, never in GitHub

### Speaker notes

Demonstrate the links. Open the website first, then the health endpoint. The health response should show `"database":"connected"`, proving the deployed API can reach Atlas.

Explain the two-host setup: Vercel is optimized for Next.js, while Render runs the Express process. The backend URL is injected into the frontend at build time through `NEXT_PUBLIC_API_URL`. The backend's `CLIENT_URL` is set to the Vercel URL so CORS allows browser requests.

For teammates who want to run it locally, give the short commands: clone the repo, run `npm install` in `frontend` and `backend`, copy the `.env.example` files, set `JWT_SECRET`, then run `npm run dev` from the project root. The first start downloads a MongoDB binary (~780 MB), so allow a few minutes.

Mention that the repository is public and contains only source code and templates. Admin credentials are not in the deck.

### Visual suggestion

Screenshot of the live homepage and the health JSON response side by side.

---

## Slide 11 — Testing, Limitations and Learnings

### On-slide content

**Verified**

- Typecheck, lint and production builds pass
- Registration, login and role-based dashboards work
- Deals, documents, NDAs, meetings, tasks and messages tested
- CORS verified from the live Vercel origin
- Fresh-clone verification passed

**Known limitations**

- Free Render services sleep when idle; first request may take ~30 seconds
- Uploaded files are not permanently stored on the free tier
- No payment gateway — out of scope for this project

### Speaker notes

Be transparent. Explain that a fresh clone was tested exactly as a new teammate would do it, confirming the README instructions and env templates work.

Describe the realistic limitations of the free deployment. Render's free web service stops after inactivity, so the first request after a gap can be slow. Uploaded documents are written to the backend's local disk; on a free plan that disk is not persistent across restarts. For a production system with real client files, we would attach a persistent disk or move uploads to cloud object storage.

Address payments directly, since it is a common question: the platform manages advisory workflows and does not charge users, so no payment gateway was built. Adding one would be a separate, explicitly approved feature.

End with lessons learned: configuration details matter — Node version, ports, CORS origins and environment variables caused most issues, not the application code. Documenting them in the README was part of the deliverable.

### Visual suggestion

Two columns: green checkmarks on the left, amber warning icons on the right.

---

## Slide 12 — Conclusion and Next Steps

### On-slide content

**Status: complete and deployed**

- All 8 planned stages delivered
- Source code on GitHub, live site on Vercel, API on Render
- Secure, role-based, full-stack application
- Ready for teammate handover and demonstration

**Possible next steps**

- Add rate limiting to auth and enquiry endpoints
- Add persistent/cloud storage for uploaded documents
- Add admin audit logs
- Add a payment gateway only if explicitly required

**Thank you — questions welcome**

### Speaker notes

Close confidently. Summarize that the project started as an idea for a confidential M&A workspace and now exists as a working, deployed product with a public website, four role-based dashboards and a complete transaction collaboration suite.

Restate that the three links on slide 10 are the handover package: source code, live website and API health check. Tell teammates they can clone the repo and follow the README to run their own copy locally with a fresh database.

Briefly mention the possible next steps, but make clear they are enhancements, not missing work. Rate limiting and persistent storage would strengthen a real production deployment; payments are out of scope unless management requests them.

Finish by inviting questions and offering a live walkthrough of the admin, buyer and seller dashboards.

### Visual suggestion

Use the same title styling as slide 1, with the three live links repeated at the bottom for easy reference.

---

# Appendix A — Handover Links and Access

These details should be shared with teammates separately from the deck where appropriate.

| Item | Value |
| --- | --- |
| GitHub repository | https://github.com/walankartanvi0-cell/meridiana |
| Live website | https://meridiana-rosy.vercel.app/ |
| API health check | https://meridiana-api.onrender.com/api/health |
| Admin email | `admin@meridiana.local` |
| Admin password | **Share securely — do not place in the deck** |

**Useful routes after admin login**

- Admin overview: `/dashboard/admin`
- User management: `/dashboard/admin/users`
- Deal pipeline: `/dashboard/admin/pipeline`
- Messages: `/dashboard/admin/messages`
- Analytics: `/dashboard/admin/analytics`

# Appendix B — Local Setup for Teammates

```bash
git clone https://github.com/walankartanvi0-cell/meridiana.git
cd meridiana

cd frontend && npm install
cd ../backend && npm install
cd ..
```

Copy `backend/.env.example` to `backend/.env` and set a long random `JWT_SECRET`.
Copy `frontend/.env.local.example` to `frontend/.env.local`.

```bash
npm run dev
```

Open http://localhost:3000. The API is at http://localhost:5000/api/health.

Node.js **20.9 or newer** is required. The first start downloads a MongoDB binary (~780 MB).

# Appendix C — Quick Glossary

| Term | Meaning |
| --- | --- |
| M&A | Mergers and acquisitions |
| EBITDA | Earnings before interest, taxes, depreciation and amortisation — a common valuation measure |
| NDA | Non-disclosure agreement |
| JWT | JSON Web Token — a signed token used to authenticate API requests |
| CORS | Browser rule that controls which websites may call an API |
| Atlas | MongoDB's hosted cloud database service |
| Vercel | Hosting platform used for the Next.js frontend |
| Render | Hosting platform used for the Express backend |
