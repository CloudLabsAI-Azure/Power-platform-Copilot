"""Diagram build script for the Power Platform Copilot lab.

Copy this file to tools/diagrams/build_diagrams.py in a lab repository and replace the two
diagram functions with the lab's own: one function per diagram, registered in DIAGRAMS.

    architecture       the lab environment: the learner, the jump VM and its tools, the shared
                       cloud tenant and the learner's resource group, with one pop-up note per lab
    exercise-2-deploy  a concept flow: five numbered steps with active-step connectors, a terminal
                       that types the commands, and the resources that appear as each one runs

Usage (from the lab repository root, after staging the icons once):
    pwsh tools/diagrams/Get-ProductIcons.ps1 -IconsPath tools/diagrams/icons
    python tools/diagrams/build_diagrams.py [name ...] [--out FOLDER] [--icons FOLDER]
    pwsh tools/diagrams/Render-Diagrams.ps1 -Name <name>

Arguments:
    name       diagrams to build (default: all of them)
    --out      folder for the SVG files (default: Instructions/media in the lab repository that
               holds this script, that is ../../Instructions/media from tools/diagrams)
    --icons    folder with the staged icons (default: the icons folder next to this script)

The script prints every warning from svgkit (text that may overflow, elements outside the canvas,
timings that do not divide the loop) and exits with code 1 when there is one, so fix them all.
It uses only icon keys that Get-ProductIcons.ps1 stages by default. Requires Python 3.11+.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from svgkit import Diagram, TONES, fmt

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
DEFAULT_OUT = REPO / "Instructions" / "Media"
DEFAULT_ICONS = HERE / "icons"


# =============================================================================
# Getting started: the Power Platform Copilot lab
# =============================================================================
def architecture(icons: Path) -> Diagram:
    d = Diagram(
        "architecture-diagram",
        title="Power Platform Copilot lab architecture",
        subtitle="From the lab VM you build an app, flows and an agent in one Power Platform environment, "
                 "backed by Dataverse and Microsoft 365.",
        tag="GETTING STARTED",
        aria=("The learner opens the lab guide and a Windows lab VM side by side and signs in with the lab account. "
              "In the Power Platform environment, Module 1 uses Copilot in Power Apps to create the RealEstateShowing "
              "Dataverse table and the Real Estate Showings canvas app. Module 2 builds a Power Automate approval flow "
              "that starts when a row is added, sends an approval, updates Is Confirmed and emails the client through "
              "Office 365 Outlook. Module 3 builds a weather agent in Copilot Studio that calls an agent flow with the "
              "MSN Weather connector. Module 4 is a read only tour of a template flow that posts to Microsoft Teams when "
              "an email arrives. Module 5 creates a cloud flow in a solution that flags new emails, adds a co-owner and "
              "sends a copy."),
        icons_dir=icons, loop=10, fps=12)

    m1, m2, m3, m4, m5 = (0.0, 2.0), (2.0, 4.0), (4.0, 6.0), (6.0, 8.0), (8.0, 10.0)

    # Left column: the learner and the lab VM.
    d.card("you", 36, 150, 250, 110, "You", ["Lab guide and VM", "open side by side", "Credentials: Environment tab"],
           icon="c-laptop", tone="blue", icon_size=38, title_size=16)
    d.card("vm", 36, 300, 250, 110, "Lab VM", ["Windows, Microsoft Edge", "Sign in with your lab", "account and pass"],
           icon="vm", tone="slate", icon_size=38, title_size=15)
    d.wire("M161 260 V300", color="#9AA7B4", width=1.8, arrow=True)
    for text, win in [("Module 1: app with Copilot", m1),
                      ("Module 2: approval flow", m2),
                      ("Module 3: weather agent", m3),
                      ("Module 4: template tour", m4),
                      ("Module 5: share a flow", m5)]:
        d.toast(36, 450, 250, text, [win], tone="blue", mark="info")

    # Middle: the Power Platform environment.
    d.hero("env", 310, 118, 480, 488, "Power Platform environment", "Apps, flows and agents on Dataverse",
           "power-platform", header_h=72, tone_a="#0F6CBD", tone_b="#5B5FC7")
    d.card("app", 324, 204, 220, 84, "Power Apps", ["Copilot builds the", "Real Estate Showings app"],
           icon="power-apps", tone="purple", icon_size=30, title_size=13.5, glow=[m1])
    d.card("tbl", 556, 204, 220, 84, "Dataverse", ["RealEstateShowing", "table and sample rows"],
           icon="dataverse", tone="teal", icon_size=30, title_size=13.5, glow=[m1, m2])
    d.card("sol", 324, 308, 220, 84, "Solution cloud flow", ["Flags new emails,", "co-owner, send a copy"],
           icon="power-automate", tone="blue", icon_size=30, title_size=13.5, glow=[m5])
    d.card("appr", 556, 308, 220, 84, "Approval flow", ["Row added, approval,", "updates Is Confirmed"],
           icon="power-automate", tone="blue", icon_size=30, title_size=13.5, glow=[m2])
    d.card("agent", 324, 412, 220, 84, "Copilot Studio", ["Weather agent, topic", "asks for a region"],
           icon="copilot-studio", tone="purple", icon_size=30, title_size=13.5, glow=[m3])
    d.card("aflow", 556, 412, 220, 84, "Agent flow", ["Gets the current", "temperature"],
           icon="power-automate", tone="blue", icon_size=30, title_size=13.5, glow=[m3])
    d.card("tmpl", 324, 512, 452, 80, "Flow from a template (Read Only)", ["Email with a keyword arrives, post a message to Teams"],
           icon="power-automate", tone="slate", style="ghost", icon_size=30, title_size=13.5, glow=[m4])

    # Right: Microsoft 365 and the other services and people the lab reaches.
    d.lane(820, 118, 344, 250, "MICROSOFT 365")
    d.card("mail", 832, 136, 320, 66, "Office 365 Outlook", ["Approval and client emails"],
           icon="c-mail", tone="teal", icon_size=28, title_size=13.5, glow=[m2, m5])
    d.card("aps", 832, 210, 320, 66, "Approvals", ["Approve or reject a showing"],
           icon="c-checkmark-circle", tone="green", icon_size=28, title_size=13.5, glow=[m2])
    d.card("teams", 832, 284, 320, 66, "Microsoft Teams", ["Template only, no license"],
           icon="c-chat-multiple", tone="slate", style="ghost", icon_size=28, title_size=13.5, glow=[m4])
    d.lane(820, 390, 344, 216, "SERVICES AND PEOPLE")
    d.card("wx", 832, 408, 320, 84, "MSN Weather connector", ["Current weather for a region"],
           icon="c-cloud", tone="teal", icon_size=30, title_size=13.5, glow=[m3])
    d.card("co", 832, 504, 320, 88, "Another user", ["Co-owner of the flow,", "or gets a copy"],
           icon="c-people", tone="green", icon_size=30, title_size=13.5, glow=[m5])

    # Connectors: the VM link always flows; the others flow during the module that uses them.
    p0 = d.flow("vmenv", "M286 355 H310", tone="blue")
    d.packet_loop(p0, dur=2.5, begin=0.0, tone="blue")
    f1 = d.flow("apptbl", "M544 246 H556", tone="purple", active=[m1])
    f2 = d.flow("tblappr", "M666 288 V308", tone="teal", active=[m2])
    f3 = d.flow("apprm365", "M776 350 C800 350 800 243 832 243", tone="blue", active=[m2])
    d.packet_once(f3, start=2.6, travel=0.8, tone="blue")
    f4 = d.flow("agentflow", "M544 454 H556", tone="purple", active=[m3])
    f5 = d.flow("aflowwx", "M776 454 C800 454 800 450 832 450", tone="teal", active=[m3])
    d.packet_once(f5, start=4.6, travel=0.6, tone="teal")

    # A 1 px black border around the whole image (0.8333 units = 1 px at the default render scale of 1.2).
    d.raw('<rect x="0.41667" y="0.41667" width="1199.16667" height="674.16667" fill="none" stroke="#000000" '
          'stroke-width="0.83333"/>', layer="top")

    d.caption = ("Module 1 builds the app and table that the Module 2 flow automates; Modules 3 to 5 add an agent, "
                 "a template tour and flow sharing.")
    d.legend = [("Data in motion", "blue", "dot"), ("Connection", "blue", "flow")]
    return d


DIAGRAMS = {
    "architecture-diagram": architecture,
}


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Build the example Contoso lab diagrams as animated SVG files.")
    parser.add_argument("names", nargs="*", metavar="name", help=f"diagrams to build (default: all): {', '.join(DIAGRAMS)}")
    parser.add_argument("--out", type=Path, help="folder for the SVG files (default: Instructions/media in the lab repository)")
    parser.add_argument("--icons", type=Path, default=DEFAULT_ICONS, help="folder with the staged icons (default: icons next to this script)")
    args = parser.parse_args(argv)

    unknown = [n for n in args.names if n not in DIAGRAMS]
    if unknown:
        parser.error(f"unknown diagram(s): {', '.join(unknown)}; choose from {', '.join(DIAGRAMS)}")
    out = args.out
    if out is None:
        # Only default into a lab repository, never into the toolkit's own folder.
        if not ((REPO / "masterdoc.json").exists() or (REPO / "Instructions").is_dir()):
            parser.error(f"{REPO} is not a lab repository (no masterdoc.json or Instructions folder); pass --out")
        out = DEFAULT_OUT
    if not args.icons.is_dir():
        parser.error(f"no icons folder at {args.icons}; run Get-ProductIcons.ps1 first or pass --icons")

    warned = False
    for name in args.names or list(DIAGRAMS):
        d = DIAGRAMS[name](args.icons)
        path = d.save(out)
        print(f"wrote {path} ({path.stat().st_size // 1024} KB)")
        for warning in d.warnings:
            warned = True
            print("  WARN", warning)
    return 1 if warned else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
