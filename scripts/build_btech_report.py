from __future__ import annotations

"""Build the BoundaryX B.Tech report in the supplied Delhi University format."""

from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm, inch
from reportlab.platypus import (
    BaseDocTemplate, Frame, Image, PageBreak, PageTemplate, Paragraph, Spacer,
    Table, TableStyle, KeepTogether, Flowable,
)
from reportlab.platypus.tableofcontents import TableOfContents


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "output" / "pdf" / "BoundaryX_BTech_Project_Report.pdf"
LOGO = ROOT / "reports" / "assets" / "university-of-delhi-emblem.jpg"
PAGE_W, PAGE_H = A4


def roman(number: int) -> str:
    pairs = [(1000,"m"),(900,"cm"),(500,"d"),(400,"cd"),(100,"c"),(90,"xc"),
             (50,"l"),(40,"xl"),(10,"x"),(9,"ix"),(5,"v"),(4,"iv"),(1,"i")]
    out = ""
    for value, token in pairs:
        while number >= value:
            out += token
            number -= value
    return out


def page_label(page: int) -> str:
    return roman(page - 1) if page <= 9 else str(page - 9)


class ReportDoc(BaseDocTemplate):
    def __init__(self, filename: str):
        super().__init__(filename, pagesize=A4,
            leftMargin=3.5*cm, rightMargin=1.25*cm,
            topMargin=2.5*cm, bottomMargin=1.25*cm,
            title="BoundaryX: Benchmarking Framework for Agent Interoperability",
            author="Avi Pandey, Nizamuddin, Eshiv Pandey")
        frame = Frame(self.leftMargin, self.bottomMargin, self.width, self.height,
                      id="main", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        self.addPageTemplates(PageTemplate(id="all", frames=[frame], onPage=self.draw_page))
        self.heading_key = 0

    def beforeDocument(self):
        self.heading_key = 0

    def draw_page(self, canvas, doc):
        page = canvas.getPageNumber()
        if page == 1:
            return
        canvas.saveState()
        canvas.setFont("Times-Roman", 9)
        if page <= 9:
            label = roman(page - 1)
        else:
            label = str(page - 9)
        canvas.drawCentredString(PAGE_W/2, 0.72*cm, label)
        canvas.restoreState()

    def afterFlowable(self, flowable):
        style = getattr(flowable, "style", None)
        name = getattr(style, "name", "")
        if name in ("ChapterTitle", "SectionHeading", "SubsectionHeading"):
            text = flowable.getPlainText()
            level = {"ChapterTitle": 0, "SectionHeading": 1, "SubsectionHeading": 2}[name]
            self.heading_key += 1
            key = f"bx-heading-{self.heading_key}"
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(text, key, level=level, closed=(level > 0))
            self.notify("TOCEntry", (level, text, self.page, key))
        if name == "FrontHeading":
            raw_text = flowable.getPlainText()
            front_labels = {
                "CANDIDATE'S DECLARATION": "Candidate's Declaration",
                "ABSTRACT": "Abstract",
                "ACKNOWLEDGEMENT": "Acknowledgement",
                "LIST OF FIGURES": "List of Figures",
                "LIST OF TABLES": "List of Tables",
                "DEFINITIONS, ACRONYMS AND ABBREVIATIONS": "Definitions, Acronyms and Abbreviations",
                "CONTENTS": "Contents",
            }
            text = front_labels.get(raw_text)
            if text:
                self.heading_key += 1
                key = f"bx-front-{self.heading_key}"
                self.canv.bookmarkPage(key)
                self.notify("TOCEntry", (1, text, self.page, key))
        if name == "FigureCaption":
            text = flowable.getPlainText()
            self.heading_key += 1
            key = f"bx-figure-{self.heading_key}"
            self.canv.bookmarkPage(key)
            self.notify("LOFEntry", (0, text, self.page, key))
        if name == "TableCaption":
            text = flowable.getPlainText()
            self.heading_key += 1
            key = f"bx-table-{self.heading_key}"
            self.canv.bookmarkPage(key)
            self.notify("LOTEntry", (0, text, self.page, key))


class PipelineDiagram(Flowable):
    def __init__(self, labels, width=450, height=105):
        super().__init__()
        self.labels, self.width, self.height = labels, width, height

    def draw(self):
        c = self.canv
        n = len(self.labels)
        gap = 13
        box_w = (self.width - gap*(n-1))/n
        y = 26
        for i, label in enumerate(self.labels):
            x = i*(box_w+gap)
            c.setStrokeColor(colors.HexColor("#5B625F"))
            c.setFillColor(colors.HexColor("#F2F3EF") if i != n-1 else colors.HexColor("#E7EEE7"))
            c.roundRect(x, y, box_w, 52, 5, stroke=1, fill=1)
            c.setFillColor(colors.HexColor("#202522"))
            words = label.split(" ")
            lines, line = [], ""
            for word in words:
                candidate = (line + " " + word).strip()
                if c.stringWidth(candidate, "Times-Roman", 9) > box_w-10 and line:
                    lines.append(line); line = word
                else:
                    line = candidate
            if line: lines.append(line)
            for j, part in enumerate(lines[:3]):
                c.setFont("Times-Roman", 9)
                c.drawCentredString(x+box_w/2, y+30-(j*12), part)
            if i < n-1:
                sx, ex = x+box_w+2, x+box_w+gap-2
                c.setStrokeColor(colors.HexColor("#426A55"))
                c.setLineWidth(1.1)
                c.line(sx, y+26, ex, y+26)
                c.line(ex-4, y+29, ex, y+26)
                c.line(ex-4, y+23, ex, y+26)


def build_styles():
    s = getSampleStyleSheet()
    s.add(ParagraphStyle(name="Body", fontName="Times-Roman", fontSize=12, leading=23,
        alignment=TA_JUSTIFY, spaceAfter=9, allowWidows=0, allowOrphans=0))
    s.add(ParagraphStyle(name="BodyLeft", parent=s["Body"], alignment=TA_LEFT))
    s.add(ParagraphStyle(name="ChapterTitle", fontName="Times-Bold", fontSize=16, leading=20,
        alignment=TA_CENTER, spaceBefore=0, spaceAfter=26, keepWithNext=True, uppercase=True))
    s.add(ParagraphStyle(name="SectionHeading", fontName="Times-Bold", fontSize=14, leading=19,
        alignment=TA_LEFT, spaceBefore=14, spaceAfter=8, keepWithNext=True))
    s.add(ParagraphStyle(name="SubsectionHeading", fontName="Times-Bold", fontSize=12, leading=16,
        alignment=TA_LEFT, spaceBefore=9, spaceAfter=5, keepWithNext=True))
    s.add(ParagraphStyle(name="FrontHeading", fontName="Times-Bold", fontSize=16, leading=21,
        alignment=TA_CENTER, spaceAfter=25))
    s.add(ParagraphStyle(name="Center", fontName="Times-Roman", fontSize=12, leading=18, alignment=TA_CENTER))
    s.add(ParagraphStyle(name="Small", fontName="Times-Roman", fontSize=10, leading=12, alignment=TA_LEFT))
    s.add(ParagraphStyle(name="SmallCenter", parent=s["Small"], alignment=TA_CENTER))
    s.add(ParagraphStyle(name="Cover12", fontName="Times-Roman", fontSize=12, leading=16, alignment=TA_LEFT))
    s.add(ParagraphStyle(name="Caption", fontName="Times-Italic", fontSize=10, leading=13,
        alignment=TA_CENTER, spaceBefore=5, spaceAfter=14))
    s.add(ParagraphStyle(name="FigureCaption", parent=s["Caption"]))
    s.add(ParagraphStyle(name="TableCaption", parent=s["Caption"], spaceBefore=2, spaceAfter=5))
    s.add(ParagraphStyle(name="TOC0", fontName="Times-Bold", fontSize=11, leading=14, leftIndent=0, firstLineIndent=0, spaceBefore=4))
    s.add(ParagraphStyle(name="TOC1", fontName="Times-Roman", fontSize=10, leading=13, leftIndent=16, firstLineIndent=0))
    s.add(ParagraphStyle(name="TOC2", fontName="Times-Italic", fontSize=9.5, leading=12, leftIndent=30, firstLineIndent=0))
    return s


S = build_styles()


def para(text: str, style="Body"):
    return Paragraph(text, S[style])


def body(text: str):
    return para(text, "Body")


def section(text: str, level=1):
    style = "SectionHeading" if level == 1 else "SubsectionHeading"
    return para(text, style)


def chapter(text: str):
    return Paragraph(text.upper(), S["ChapterTitle"])


def table_caption(text: str):
    return para(text, "TableCaption")


def figure_caption(text: str):
    return para(text, "FigureCaption")


def make_table(headers, rows, widths):
    data = [[para(escape(str(x)), "Small") for x in headers]]
    for row in rows:
        data.append([para(str(x), "Small") for x in row])
    t = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    t.setStyle(TableStyle([
        ("FONTNAME", (0,0), (-1,-1), "Times-Roman"),
        ("BACKGROUND", (0,0), (-1,0), colors.HexColor("#ECEDE8")),
        ("TEXTCOLOR", (0,0), (-1,0), colors.black),
        ("GRID", (0,0), (-1,-1), .45, colors.HexColor("#6B6B6B")),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("LEFTPADDING", (0,0), (-1,-1), 5),
        ("RIGHTPADDING", (0,0), (-1,-1), 5),
        ("TOPPADDING", (0,0), (-1,-1), 5),
        ("BOTTOMPADDING", (0,0), (-1,-1), 5),
    ]))
    return t


def front_page():
    items = [Spacer(1, 14), para("PROJECT REPORT", "FrontHeading"), Spacer(1, 2),
        para("on", "Center"), Spacer(1, 12),
        Paragraph("BOUNDARYX: A FRAMEWORK FOR MEASURING<br/>INTEROPERABILITY LOSS ACROSS AGENT BOUNDARIES", ParagraphStyle(
            "CoverTitle", fontName="Times-Bold", fontSize=14, leading=19, alignment=TA_CENTER, spaceAfter=18)),
        Paragraph("SUBMITTED IN PARTIAL FULFILLMENT OF THE REQUIREMENTS<br/>FOR THE AWARD OF THE DEGREE OF", ParagraphStyle(
            "CoverReq", fontName="Times-Roman", fontSize=12, leading=18, alignment=TA_CENTER)),
        Spacer(1, 16), Paragraph("BACHELOR OF TECHNOLOGY", ParagraphStyle("CoverDegree", fontName="Times-Bold", fontSize=14, leading=18, alignment=TA_CENTER)),
        para("Faculty of Technology, University of Delhi", "Center"),
        para("Interdisciplinary project team (CSE/ECE)", "Center"), Spacer(1, 12)]
    logo = Image(str(LOGO), width=1.45*inch, height=1.36*inch, kind="proportional")
    logo.hAlign = "CENTER"
    items.extend([logo, Spacer(1, 8), para("University of Delhi emblem; source: official University annual report [7].", "SmallCenter"), Spacer(1, 14),
        para("Session: 2026-2027", "Center"), Spacer(1, 22)])
    student_rows = [
        [para("<b>SUBMITTED BY</b>", "Cover12"), para("<b>UNDER THE GUIDANCE OF</b>", "Cover12")],
        [para("Avi Pandey (CSE)<br/>University Roll No.: 23293916114<br/><br/>Nizamuddin (CSE)<br/>University Roll No.: 23293916132<br/><br/>Eshiv Pandey (ECE)<br/>University Roll No.: 23294917022", "Cover12"),
         para("Dr. Sangeeta Yadav<br/>Designation: Project Supervisor<br/><br/><br/><br/>", "Cover12")],
    ]
    t = Table(student_rows, colWidths=[3.35*inch, 2.7*inch], hAlign="CENTER")
    t.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),12),
        ("RIGHTPADDING",(0,0),(-1,-1),12),("TOPPADDING",(0,0),(-1,-1),5),("BOTTOMPADDING",(0,0),(-1,-1),5)]))
    items.extend([t, Spacer(1, 18),
        para("DEPARTMENT OF ELECTRONICS &amp; COMMUNICATION ENGINEERING", "Center"),
        para("FACULTY OF TECHNOLOGY", "Center"), para("UNIVERSITY OF DELHI", "Center")])
    return items


def make_story():
    story = front_page()
    story.append(PageBreak())
    story += [para("CANDIDATE'S DECLARATION", "FrontHeading"),
        body("We hereby declare that the work presented in the project entitled <b>“BoundaryX: A Framework for Measuring Interoperability Loss Across Agent Boundaries”</b> is our project work submitted in partial fulfilment of the requirements for the degree of Bachelor of Technology at the Faculty of Technology, University of Delhi. The project and its report describe the work carried out by the student team during the academic session 2026-2027. We further declare that this work has not been submitted by us for a degree at another University or Institute. This declaration is to be reviewed and signed by each candidate before submission. Third-party bridge software and open-source components are identified in the report; the project contribution is the framework integration, task-relative measurement, experiments, evidence capture, and validation described herein."),
        Spacer(1, 28), body("<b>Student signatures</b> (to be signed by each candidate):"), Spacer(1, 22),
        body("Avi Pandey: ____________________________________    Date: ______________"), Spacer(1, 12),
        body("Nizamuddin: _____________________________________    Date: ______________"), Spacer(1, 12),
        body("Eshiv Pandey: ____________________________________    Date: ______________"), Spacer(1, 28),
        body("<b>Project Guide</b>"), Spacer(1, 22),
        body("Signature: _______________________________________    Date: ______________"),
        body("Name: Dr. Sangeeta Yadav"), body("Designation: Project Supervisor"),
        PageBreak(), para("ABSTRACT", "FrontHeading"),
        body("Agent applications increasingly exchange tasks through protocols and software bridges. During such a handoff, a task may appear to complete even when fields, constraints, task identity, tool capabilities, or artefact details have changed. This project presents BoundaryX, a research framework for measuring task-relative interoperability loss across heterogeneous Agent2Agent (A2A) and Model Context Protocol (MCP) boundaries. The work separates source task definitions, sent messages, received observations, receiver outcomes, public task reads, and evidence manifests so that conversion loss and application-level correctness can be examined separately."),
        body("The framework combines strict JSON and manifest handling, protocol evidence decoders, route adapters, deterministic task contracts, fresh execution allocations, and a separately implemented verification path. The completed development studies include 1,920 controlled diagnostic episodes and 6,400 repair interventions, 480 protocol episodes with 960 additional read probes, and 80 upstream artefact tasks. In the artefact study, the mgcrea typed view retained 5 of 50 required artefact fields on first observation; an authorised same-task raw read restored all 50 required fields in 20 of 20 eligible recoveries. A later exploratory run of a frozen 20-proposal bank passed 80 of 80 task-route checks through four route labels using a deterministic reference receiver."),
        body("An outside researcher subsequently completed the patched reproduction pipeline: all 11 fresh stages passed, with independent file-manifest verification. A local Qwen3 1.7B pilot sent five model responses through native A2A; all five response payloads were delivered and read back unchanged, while 0 of 5 task answers matched the proposed gold. The current proposed gold remains provisional and human approval is not established. These results support finite, reproducible contract and transport observations, not population loss prevalence, broad live-LLM performance, production safety, or scientific novelty. The next step is evaluation of a task-solving LLM application through the bridge routes using development tasks before any held-out application study."),
        para("Keywords: agent interoperability, A2A, MCP, semantic preservation, artefact recovery, protocol evaluation", "BodyLeft"),
        PageBreak(), para("ACKNOWLEDGEMENT", "FrontHeading"),
        body("We thank Dr. Sangeeta Yadav for supervising this project and providing academic guidance. We acknowledge the University of Delhi Faculty of Technology for the project-report format and the open-source maintainers whose A2A and MCP libraries made protocol-level experiments possible."),
        body("We also thank the external researcher who independently ran the documented reproduction workflow and supplied execution receipts. The report distinguishes those external reproduction results from the project team's local results. Any future review of the current proposed task bank should be recorded against its exact version and hash; this report does not claim human approval of the current v3 gold."),
        body("The University of Delhi emblem on the title page was extracted from the University's official 103rd Annual Report 2025-2026, page 2 [7]."),
        body("<b>Project team:</b> Avi Pandey, Nizamuddin, and Eshiv Pandey."),
        PageBreak(), para("LIST OF FIGURES", "FrontHeading")]
    lof = TableOfContents()
    lof._notifyKind = "LOFEntry"
    lof.formatter = page_label
    lof.levelStyles = [S["Small"]]
    story += [lof, PageBreak(), para("LIST OF TABLES", "FrontHeading")]
    lot = TableOfContents()
    lot._notifyKind = "LOTEntry"
    lot.formatter = page_label
    lot.levelStyles = [S["Small"]]
    story += [lot, PageBreak(), para("DEFINITIONS, ACRONYMS AND ABBREVIATIONS", "FrontHeading")]
    abbreviations = [
        ("A2A", "Agent2Agent protocol"), ("API", "Application Programming Interface"), ("CI", "Continuous Integration"),
        ("CLI", "Command-Line Interface"), ("JSON", "JavaScript Object Notation"), ("LLM", "Large Language Model"),
        ("MCP", "Model Context Protocol"), ("MCP bridge", "Software that exposes or adapts A2A operations through MCP tools"),
        ("NFC", "Unicode Normalization Form C"), ("SHA-256", "Secure Hash Algorithm, 256-bit digest"),
        ("Task-relative", "Evaluated against a particular task's declared requirements"),
        ("Typed view", "A structured tool interface that projects selected task or artefact fields"),
        ("Wire capture", "Recorded protocol request/response bytes or packets"),
    ]
    story.append(make_table(["Term", "Meaning"], [[escape(a), escape(b)] for a,b in abbreviations], [1.35*inch, 4.7*inch]))
    story += [PageBreak(), para("CONTENTS", "FrontHeading")]
    toc = TableOfContents()
    toc.levelStyles = [S["TOC0"], S["TOC1"], S["TOC2"]]
    toc.dotsMinLevel = 0
    toc.formatter = page_label
    story.append(toc)
    story.append(PageBreak())

    story += [chapter("CHAPTER 1 - INTRODUCTION & PROJECT FORMULATION"),
        section("1.1 Overview"),
        body("A multi-agent application may contain an LLM client, one or more tool servers, an agent-to-agent service, a transport bridge, and a task receiver. Each component can use a different data model and interface. Interoperability therefore involves more than whether a network request succeeds: the receiver must obtain the right facts, preserve the intended identity and constraints, and return a result in a form that remains usable by the requester."),
        body("BoundaryX treats interoperability as a task-relative property. For a declared task, it records the original source, the converted/sent payload, the receiver's answer, the public task state, and any later read used for recovery. A task can pass one contract field and fail another. Keeping these observations separate makes it possible to distinguish extraction errors, transport conversion loss, receiver answer errors, capability mismatches, and recovery outcomes."),
        section("1.2 Existing system and problem statement"),
        body("Existing protocol tests commonly check whether a method can be called, whether a server returns a valid message, or whether a client can parse a response. Such checks are necessary, but by themselves they do not show that the receiving agent has all task-required information. A typed tool may expose a useful summary while omitting a filename, media type, original key, task handle, or binary payload. A JSON parser can accept both the integer zero and the Boolean false while an application contract treats them differently [3]."),
        body("The project addresses the following problem: given a fixed task definition and an observed A2A/MCP route, how can a researcher record and compare the task-relevant information and capabilities that survive a handoff, and determine whether an explicitly permitted recovery read restores missing requirements?"),
        section("1.3 User requirement analysis"),
        body("The primary users are students and researchers investigating agent interoperability, bridge implementers diagnosing lost fields, and reviewers who need to verify how a result was produced. The system must make evidence traceable to an allocation, task definition, route, source code/build state, and final public read. It must label whether a receiver is deterministic or model-driven and whether an observed failure is a controlled injection or a naturally observed event."),
        body("The user-visible requirements are: (1) support multiple real route implementations; (2) preserve raw and decoded evidence; (3) compare typed task and artefact fields against explicit requirements; (4) distinguish missing evidence from explicit JSON null; (5) record task and context identifiers; (6) allow authorised same-task recovery and verify its identity; (7) refuse output-directory reuse; and (8) provide independent, readable reports that do not overstate the study."),
        table_caption("Table 1.1. User requirements and observable acceptance evidence."),
        make_table(["Requirement", "Acceptance evidence"], [
            ["Traceability", "Allocation metadata binds task-bank/source hashes and output manifests."],
            ["Real route execution", "Captured A2A/MCP requests and returned task/artefact state."],
            ["Task-relative scoring", "Field checks tied to explicit task requirements."],
            ["Recovery safety", "Same-task GetTask read uses original task/context; no new submission."],
            ["Reproducibility", "Fresh output paths, command receipts, versions and manifests."],
            ["Claim discipline", "Results label deterministic receiver, controlled faults, proposed gold and limitations."],
        ], [1.55*inch, 4.5*inch]),
        section("1.4 Feasibility study"),
        section("1.4.1 Technical feasibility", 2),
        body("The framework uses Python 3.12 or later for task contracts, orchestration, evidence, and verification. Node.js provides the A2A SDK and two pinned upstream bridge implementations. The components operate locally and can be run without hosted model credentials for deterministic experiments. A local Ollama model was later used for a bounded pilot. Pinned dependencies, manifests, and fresh allocations support repeatability; upstream builds and Windows-specific path behaviour remain platform-sensitive."),
        section("1.4.2 Operational feasibility", 2),
        body("The CLI and static evidence reports are designed for offline review after dependencies are prepared. The benchmark runner does not require the user to manually inspect every raw packet. The project also includes a teacher-facing overview page that links to saved evidence. A source checkout is the complete research artifact; a Python wheel alone is insufficient because the project depends on scripts, task banks, evidence, and Node packages."),
        section("1.4.3 Economic and schedule feasibility", 2),
        body("Core protocol and deterministic experiments run locally without paid model APIs. The local Qwen3 pilot made no hosted API calls. This reduced direct API cost but limited model scale and did not provide a hosted-model comparison. The project scope was kept finite by using defined task banks and bounded route/task allocations."),
        section("1.5 Project objectives"),
        body("The objectives were to: (1) create a modular framework for measuring task-relative preservation across A2A and MCP boundaries; (2) keep source, sent, received, and final task observations distinct; (3) exercise pinned, independently implemented bridge code using real protocol execution; (4) quantify controlled information-loss and repair cases; (5) inspect structured artefact fidelity and same-task recovery; (6) independently verify saved evidence; (7) test an outside reproduction workflow; and (8) begin a no-cost local model pilot without representing it as broad LLM evaluation."),
        section("1.6 Scope and limitations"),
        body("This report covers the BoundaryX repository and its recorded finite experiments through 2 December 2026. It does not claim population loss rates, support for every A2A/MCP feature, production authentication behaviour, general protocol conformance, broad LLM ability, or scientific novelty. The proposed gold for the current v3 development and held-out banks remains provisional. The held-out deterministic run used a deterministic reference receiver, not an LLM solver."),
        section("1.7 Organization of this report"),
        body("Chapter 1 formulates the problem and objectives. Chapter 2 describes system design and requirements. Chapter 3 describes implementation, experiments, results, and verification. Chapter 4 presents conclusions and future work."),

        chapter("CHAPTER 2 - PROJECT DESIGN"),
        section("2.1 Project perspective"),
        body("BoundaryX sits between task-bank definitions and agent protocol executions. It is an experimental and evidence framework, not a user-facing agent marketplace or an LLM itself. A task begins as a source record with required facts, target, identity, and constraints. A route adapter carries the request to a receiver. The captured response is then checked against the original contract and written into a new evidence allocation."),
        PipelineDiagram(["Frozen task definition", "A2A or MCP route", "Receiver and public read", "Independent checks", "Manifested evidence"]),
        figure_caption("Figure 2.1. High-level BoundaryX measurement path."),
        body("A2A supplies task/message-oriented agent communication [1]. MCP exposes tools and structured interfaces to applications [2]. BoundaryX observes what selected bridge surfaces actually carry; it does not infer support from a route name alone. In the recorded experiments, the native path uses A2A, while bridge routes expose A2A tasks through MCP tools."),
        section("2.2 Project functions"),
        body("The main functions are: task-bank loading and hash validation; source/sent/received payload recording; A2A task/context and artefact capture; MCP tool-call/result capture; deterministic task evaluation; field-level artefact comparison; authorised recovery reads; finite fault and repair generation; software and evidence verification; and result summaries with limitations. Output folders are new allocations so a previous result is not silently overwritten."),
        section("2.3 User characteristics"),
        body("The intended user is familiar with basic Python/Node commands, JSON, and command-line operation. A reader of the report need not understand the internal bridge source, but should understand that an agent task, an MCP tool call, and an artefact projection are different observations. The evidence explorer and report provide a higher-level entry point for instructors and reviewers."),
        section("2.4 Design constraints"),
        body("Important constraints include: preserve historical metrics and evidence identities; keep development, held-out, external reproduction, and local-model allocations separate; do not read proposed gold inside the deterministic reference receiver; do not tune against a held-out result; use only authorised recovery reads; exclude credentials and machine-specific configuration from shared artefacts; and report failed runs and Windows platform failures rather than masking them."),
        body("The route labels are not all independent implementations. `mgcrea_typed` and `mgcrea_raw` use the same underlying bridge, although their tool interfaces differ. The two other bridge labels are based on a separate implementation. This limits route-independence claims."),
        section("2.5 Methodology"),
        section("2.5.1 Diagnostics and repair", 2),
        body("The diagnostic design used ten task families, sixteen finite variants per family, and twelve conditions: 160 instances and 1,920 episodes. Conditions include a reference, harmless/identity variants, individual loss or mismatch conditions, and compound conditions. For each applicable task, the runner tested combinations of four repair groups: records, task identity, constraints, and tool binding. Across the allocation, 6,400 interventions were captured. Minimality is bounded to this explicitly enumerated repair universe."),
        section("2.5.2 Protocol experiment", 2),
        body("The controlled protocol study used ten task families, twelve conditions, and four route labels, yielding 480 protocol episodes. Two separate read probes per episode produced 960 additional read observations. The reference, placebo identity, harmless reorder, and authorised reread conditions pass their original task contract; deliberately damaging conditions are fault injections and are not described as naturally occurring failures."),
        section("2.5.3 Artifact experiment", 2),
        body("The artefact study executed 80 tasks: four artefact forms across four routes and five repetitions. It distinguished payload utility from complete fidelity of required fields such as data, media type, and filename. Where a typed view omitted required fields, the recovery policy allowed one raw GetTask read on the original task and context. A new send was not considered recovery."),
        section("2.5.4 Held-out and model separation", 2),
        body("Twenty proposed held-out task structures were frozen separately from development tasks. A deterministic reference receiver executed the 20 tasks across four routes for an exploratory 80-cell result. This was a deterministic qualification, not model evaluation. The local model was evaluated in separate development-only allocations. No model calls were used by the deterministic held-out run."),
        section("2.6 Equipment and apparatus required"),
        table_caption("Table 2.1. Software and execution environment used in the recorded work."),
        make_table(["Component", "Role in project", "Recorded scope"], [
            ["Python 3.12 / 3.13", "Contracts, orchestration, receivers, verification", "Windows and reproduction environment"],
            ["Node.js 22", "A2A SDK, bridge clients and real protocol requests", "Pinned lockfiles and captured builds"],
            ["AmirK a2a-to-mcp", "HTTP MCP-to-A2A bridge route", "Typed tool route; separate implementation"],
            ["mgcrea mcp-a2a", "stdio MCP bridge and A2A client", "Typed and raw tool surfaces share this bridge"],
            ["Ollama / Qwen3 1.7B", "Local language-model pilot", "Five-task A2A payload echo allocation"],
            ["Git and SHA-256", "Source pins and evidence integrity receipts", "Manifests verified for saved allocations"],
        ], [1.55*inch, 2.35*inch, 2.15*inch]),
        section("2.7 Assumptions and dependencies"),
        body("The finite task contracts are accepted as the study's declared requirements, not as a universal ground truth. A deterministic receiver provides repeatable reference answers but does not simulate a general LLM. Captured wire data and hashes support traceability but do not cryptographically authenticate an outside researcher or prove that every external business effect was observed. A bridge build is tied to exact upstream versions and restored bundle hashes; building from another toolchain can change generated chunk names."),
        section("2.8 Specific requirements"),
        body("For each cell, the evidence should identify the selected task and route, preserve the source and sent payloads, record the final received result, validate task and context identity, and store the checks used for the final status. A missing field, explicit null, wrong type, wrong identity, transport failure, model failure, and recovered field are different outcomes and must remain distinct in the data model."),
        section("2.9 Measures and definitions"),
        table_caption("Table 2.2. Core measurement concepts used in BoundaryX."),
        make_table(["Measure", "Meaning"], [
            ["Task completion", "Whether the receiver completed the declared contract for the original task."],
            ["Field preservation", "Whether each required source value or artefact field remains available and equal."],
            ["Task/context identity", "Whether the original task and its context remain bound to the response."],
            ["Capability usability", "Whether a declared operation is actually usable for the required probe."],
            ["Recovery success", "Whether authorised same-task reads restore the required missing fields."],
            ["Execution error", "Whether transport, process, or parsing failure prevented a scored observation."],
        ], [1.55*inch, 4.5*inch]),

        chapter("CHAPTER 3 - DEVELOPMENT AND IMPLEMENTATION"),
        section("3.1 Introduction to the tools"),
        body("The project core is implemented in Python and uses the standard library for strict JSON handling, hash calculation, path-safe manifest verification, SQLite checking, and command orchestration. JavaScript/TypeScript programs exercise the A2A SDK and the upstream MCP bridges. JSON is the exchange and evidence format [3]. The project stores dependency locks and build receipts so the observed bridge source and generated runtime can be identified."),
        section("3.2 Software structure"),
        body("The `src/boundaryx` package contains core evidence utilities, A2A and MCP decoders, route descriptions, task contracts, execution management, independent verification, metrics, recovery, and reporting. The historical `src/interoperability` package preserves earlier interfaces and finite admission research. Task banks are kept under `benchmarks/development` and `benchmarks/heldout`; actual executions and reports are stored under `results/development`. The static teacher overview is under `demo/teacher`."),
        PipelineDiagram(["Benchmark and source", "Route adapter", "Protocol bridge", "Captured task/artefact", "Verifier and report"]),
        figure_caption("Figure 3.1. Implementation components from task input to report."),
        section("3.3 Route and evidence implementation"),
        body("The native route uses the official A2A JavaScript SDK to send a task message, retrieve its final public task, and inspect returned artefacts. The typed Amir route calls MCP `initialize` and `tools/call` operations through the a2a-to-mcp bridge. The typed mgcrea route calls structured tools through a stdio client. The mgcrea raw route calls the bridge's lower-level A2A request tool. These routes use real local loopback execution. The deterministic receiver computes a task answer without consulting the proposed gold. The independent verifier checks saved source, identity, fields, protocol evidence, and manifests using a separate SQLite implementation."),
        body("Every allocation has a new output location. Source hashes, task hashes, runtime/build identities, wire records, result files, and SHA-256 manifests are preserved. A manifest detects mismatch against recorded bytes but is not a digital signature or proof of the submitter's identity."),
        section("3.4 Test design and validation"),
        body("The project has unit and integration tests, finite contract checks, independent evidence verification, reproducibility scripts, and external reproduction receipts. The external Windows reproduction completed four history stages and all eleven fresh pipeline stages after a path-normalisation patch. The software stage reported 279 passes with zero failures, errors, or skips. Independent verification checked 5,770 diagnostic files, 859 protocol files, and 121 artefact files. The researcher reported that the original repro-001 allocation remained unchanged [8]."),
        body("This external reproduction supports reproducibility of the finite recorded workflows. It is not independent scientific replication of population-level claims. The researcher used Python 3.12.0 and Node.js 22.21.0; the project documents different target versions. The returned packet omitted raw logs for some setup steps, although the summary and pipeline receipts were supplied."),
        section("3.5 Results and observations"),
        table_caption("Table 3.1. Summary of project experiments and their scope."),
        make_table(["Experiment", "Observed result", "Interpretation"], [
            ["Finite loss diagnostics", "1,920 episodes; 6,400 interventions", "Controlled finite contracts and repair universe."],
            ["Protocol routes", "480 episodes; 960 separate read probes", "Real SDK/bridge execution with deterministic receiver."],
            ["Artefacts", "80 tasks; mgcrea typed retained 5/50 required fields", "Observed typed artefact projection was incomplete for these fixtures."],
            ["Same-task recovery", "20/20 eligible reads restored all 50 required fields", "Recovery was a separately authorised raw read on the same task."],
            ["Frozen v3 proposals", "80/80 task-route cells passed", "Deterministic reference qualification only; proposed gold."],
            ["Outside reproduction 002", "11/11 fresh stages passed", "Independent run of a finite pipeline with retained receipts."],
            ["Local Qwen3 A2A pilot", "5/5 payloads preserved; 0/5 task answers passed", "Payload delivery passed; model task accuracy did not."],
        ], [1.3*inch, 1.85*inch, 2.9*inch]),
        section("3.5.1 Protocol route results", 2),
        body("The selected frozen v3 bank contains twenty proposed task structures. The exploratory deterministic reference run allocated four route labels per task, for eighty task-route cells. All eighty cells passed and no execution error was recorded. This result shows that the selected route and receiver path reproduced the finite expected contract under that allocation. It does not show that an LLM answered the held-out tasks, that the gold was human-approved, or that the route supports every protocol feature."),
        section("3.5.2 Artifact handoff and recovery", 2),
        body("The upstream artefact experiment included text, structured data, a file URI, and inline image data. For the typed mgcrea view, only five of fifty required artefact fields were present on the initial reads; complete artefact fidelity was zero of twenty. An authorised raw GetTask recovery on the original typed task restored all fifty required fields in twenty of twenty eligible reads. This is a bounded observation about these fixture types and route implementation. The file URI was not fetched; the test measured the URI field rather than external file accessibility."),
        section("3.5.3 Local live-model pilot", 2),
        body("A local Ollama Qwen3 1.7B model [6] was used to avoid a paid API. In the successful A2A pilot, a model response was wrapped in a task payload, submitted to a native loopback A2A service, and retrieved as a task artefact. All five payloads were returned with exact JSON-value preservation and there were no route errors. None of the five model answers matched all scored proposed-gold fields. The receiver in this pilot only echoed model output; it was not an LLM-driven task solver. Therefore the result separates route transport success from model answer correctness but does not qualify an end-to-end LLM application. No held-out tasks were used and no hosted API calls were made."),
        section("3.6 Figures and result interpretation"),
        PipelineDiagram(["80 allocated cells", "A2A/MCP routes", "80 matched", "0 execution errors"]),
        figure_caption("Figure 3.2. Frozen-v3 deterministic reference outcome; no model calls."),
        body("The route result is summarised as finite bank performance rather than a general success probability. The eighty cells share the same task bank and deterministic receiver and are not eighty independent samples of natural agent workloads. Likewise, repeated artefact operations are not independent application families."),
        PipelineDiagram(["5 local model calls", "5 A2A deliveries", "5 payload echoes", "0/5 task passes"]),
        figure_caption("Figure 3.3. Local Qwen3 development pilot separates payload delivery from task correctness."),
        section("3.7 User presentation interface"),
        body("The project includes a static, responsive overview page for instructor review. It presents the research question, measurement path, verified result summaries, evidence links, and open limitations. It does not launch an experiment, require external packages, or make network calls. The dashboard intentionally distinguishes deterministic route results from the local-model pilot."),
        section("3.8 Security, ethics and integrity"),
        body("The experiments use local fixtures and loopback servers for the reported route runs. Recovery is read-only and task-bound. No credentials are included in the report or evidence bundle. Hash manifests support integrity checking, while the report remains cautious that hashes alone do not prove authenticity or full external state observation. The current proposed gold has not received human approval; the two human-authored reviews in the repository apply only to an archived development bank, not the current v3 proposals."),

        chapter("CHAPTER 4 - CONCLUSION AND FUTURE SCOPE"),
        section("4.1 Conclusion"),
        body("BoundaryX provides a modular way to study whether declared task requirements survive agent-protocol boundaries. The implementation separates task definitions, route conversion, received values, final task state, artefacts, recovery, and verification. The experiments show that finite protocol execution can pass while a typed artefact view omits fields required by the task. In the tested artefact cases, same-task raw recovery restored the specified fields. A separately frozen deterministic reference run passed all eighty route cells, and an outside researcher reproduced the patched finite pipeline. A local model pilot showed that perfect payload round-trip and task-answer correctness are separate measures: all five messages were preserved, but none of five answers passed the proposed gold."),
        body("The strongest conclusion is methodological and finite: BoundaryX can capture and check task-relative evidence for the selected route/task combinations, and it can report answer and transport outcomes separately. The work does not yet establish performance of a general LLM-powered application, natural loss prevalence, production-grade security, human-approved gold for current v3, or broad scientific novelty."),
        PageBreak(), section("4.2 Future scope"),
        body("Future work should first connect an actual task-solving LLM agent to the MCP/A2A route adapters and qualify its tool behaviour on development tasks. A stable harness should freeze model identity, prompt, sampling parameters, tool schemas, retry limits, scoring rules, and request budget before a held-out application run. Additional development cases should examine strict JSON types, exact arithmetic, interleaved task/context IDs, UTF-8 and Unicode normalisation, binary artefacts, authorisation-scope intersection, and schema downgrade. Each model failure must be separated from transport loss and receiver/effect behaviour."),
        body("The current v3 task definitions and proposed gold should receive domain-appropriate human review before being treated as human-validated. External reproduction should continue to preserve raw command logs and source snapshots. Broader claims would require more independent task families, diverse models and application clients, naturally observed workloads, stronger authentication/side-effect observation, cross-platform validation, an explicit project license decision, and independent scientific review."),
        PageBreak(), chapter("REFERENCES"),
        body("[1] A2A Project, “Agent2Agent Protocol Specification, version 1.0.0,” [Online]. Available: https://a2a-protocol.org/latest/specification/. Accessed: Dec. 2, 2026."),
        body("[2] Model Context Protocol, “MCP Specification, 2025-11-25,” [Online]. Available: https://modelcontextprotocol.io/specification/2025-11-25. Accessed: Dec. 2, 2026."),
        body("[3] T. Bray, “The JavaScript Object Notation (JSON) Data Interchange Format,” RFC 8259, Internet Engineering Task Force, Dec. 2017. Available: https://www.rfc-editor.org/rfc/rfc8259."),
        body("[4] E. Pandey, N. Pandey, and A. Pandey, “BoundaryX: Benchmarking Framework for LLM-Based Agent Interoperability,” source repository, GitHub. Available: https://github.com/Eshiv-Pandey/BoundaryX. Accessed: Dec. 2, 2026. Local project evidence is versioned separately in the submitted source bundle."),
        body("[5] E. Pandey, N. Pandey, and A. Pandey, “BoundaryX migration and research report,” project report, Nov. 2026, with dated updates through Dec. 2, 2026. Local project documentation."),
        body("[6] Ollama, “qwen3:1.7b model,” Ollama model library, [Online]. Available: https://ollama.com/library/qwen3%3A1.7b. Accessed: Dec. 2, 2026."),
        body("[7] University of Delhi, “103rd Annual Report 2025-2026, Part I,” official University report, 2026, p. 2. Available: https://www.du.ac.in/uploads/new-web/01122026-EC-AR%20%282025-26%29%20English%20Version%20Part-I.pdf."),
        body("[8] E. Pandey, “External reproduction 002: patched Windows reproduction summary and receipts,” BoundaryX project evidence, Dec. 2, 2026, results/development/external-reproduction-researcher-002/."),
        PageBreak(), chapter("APPENDIX"),
        section("A.1 Submission identity"),
        body("Project repository: https://github.com/Eshiv-Pandey/BoundaryX [4]. The supplied repository snapshot contains the project source, task banks, scripts, documentation, licensed upstream bridge source/build inputs, and saved evidence selected for the submission archive. The report describes the local project state as of 2 December 2026; the public repository page may not contain the uncommitted local results and report artefacts in this package. Additional project history is in the local final report [5]."),
        section("A.2 Core reproduction commands"),
        body("From the project root, with Python and pinned Node dependencies installed, the documented entry points include:"),
        para("python -B scripts/boundaryx.py routes<br/>python -B scripts/boundaryx.py check-history --output results/development/my-history-001<br/>python -B scripts/boundaryx.py reproduce --output results/development/my-reproduction-001 --protocols<br/>python -B scripts/boundaryx.py heldout-status", "BodyLeft"),
        body("Each execution requires a fresh output directory. The held-out reference run is deterministic and exploratory; it must not be described as a model evaluation."),
        section("A.3 Key evidence locations"),
        table_caption("Table A.1. Evidence files included for the principal claims."),
        make_table(["Evidence", "Repository location"], [
            ["Final deterministic held-out route result", "results/development/heldout-protocol-v3-ai-exploratory-004/"],
            ["External reproduction 002", "results/development/external-reproduction-researcher-002/"],
            ["Local Qwen3 native A2A pilot", "results/development/live-llm-qwen3-1.7b-a2a-pilot-003/"],
            ["Task and protocol design", "docs/EXPERIMENT_PROTOCOL.md; docs/HELDOUT_EXECUTION.md"],
            ["Current task banks", "benchmarks/development/v3/; benchmarks/heldout/v3/"],
            ["Teacher-facing overview", "demo/teacher/index.html"],
        ], [2.4*inch, 3.65*inch]),
        section("A.4 Items to complete before formal submission"),
        body("The report preserves the supplied report format while avoiding fabricated approvals. Before binding or formal university submission, the candidates should review the declaration text, sign their own declaration lines, and obtain the project guide's signature. Confirm the project period and the supervisor's official designation with the department. Confirm whether the submission department should remain Electronics and Communication Engineering for this interdisciplinary CSE/ECE team, and verify the academic session shown on the title page. Any correction should be made before the report is signed."),
        body("The logo source is the University's own 103rd Annual Report 2025-2026, page 2 [7], and is retained in the submission source bundle. The approved University emblem is reproduced without modification."),
    ]
    return story


def main():
    if not LOGO.exists():
        raise FileNotFoundError(f"University emblem not found: {LOGO}")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc = ReportDoc(str(OUT))
    toc, lof, lot = None, None, None
    # Each instance in story is an independently populated index, discovered from its type.
    story = make_story()
    indexes = [f for f in story if isinstance(f, TableOfContents)]
    if len(indexes) != 3:
        raise RuntimeError(f"expected contents, figures, tables indexes; found {len(indexes)}")
    # ReportLab repeats builds until all index page references settle.
    doc.multiBuild(story, maxPasses=6)
    print(f"created {OUT}")


if __name__ == "__main__":
    main()
