#!/usr/bin/env python3
"""
generate.py — md OSINT profile generator (template).
Thin wrapper around profiles/_template/profile_template.py.
"""

import argparse
import sys
from pathlib import Path
from typing import Any

# Make the shared template importable (profiles/_template/).
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "_template"))

from profile_template import ProfileConfig, main  # noqa: E402


# ---- md configuration ----
CONFIG = ProfileConfig(
    company_name="md",
    company_short="md",
    page_title="md — Profile",
    h1_emoji="📄",
    h1_text="md — Profile",
    search_query="",
    live_api_enabled=False,
    also_known_as=[],
    gmaps_hardcoded={
        "name": None,
        "address": None,
        "postcode": None,
        "phone": None,
        "international_phone": None,
        "website": None,
        "about_us_url": None,
        "category": None,
        "services_observed": [],
        "place_id": None,
        "rating": None,
        "reviews": None,
        "google_maps_url": None,
        "source": "not yet gathered",
        "collected_on": None,
    },
    socials_hardcoded={},
    companies_house=None,
    background_note=(
        "Client has had £20,000 seized by the Metropolitan Police (London) as he "
        "is unable to prove its origin with receipts and similar documentation.[1]"
    ),
    actions=[
        "Record everything now: dates, times, officers involved, reference numbers, "
        "what was seized, and exactly what was said about the seizure.",
        "Keep any seizure paperwork and letters from the police or courts.",
        "Instruct a solicitor (criminal defence / proceeds of crime / civil liberties) "
        "as soon as possible; check legal aid eligibility on GOV.UK.",
        "Ask your solicitor to make representations to the police or CPS for the "
        "£20,000 to be returned.",
        "Consider a court application for return of property, depending on the legal "
        "basis of the seizure.",
        "Keep a complete, chronological record of everything connected with the seizure "
        "(letters, notices, receipts, bank statements, and details of conversations "
        "with officers) — it may be needed to explain the money’s origin or to respond "
        "to any Proceeds of Crime Act 2002 proceedings.",
        "If seized under the Proceeds of Crime Act 2002, the police can initially detain "
        "cash for up to 48 hours without court authority; any further detention requires a "
        "magistrates' court order, and total detention can run up to two years.[2] The "
        "police may then apply to the magistrates' court for forfeiture under section "
        "283 POCA — early legal input matters. 4a — To find the magistrates' court "
        "order for continued detention: check the seizure/detention paperwork given "
        "when the £20,000 was taken (it should name the court and hearing dates); ask "
        "the Metropolitan Police which court heard the application and what order was "
        "made; or make a Subject Access Request under UK GDPR Art. 15 to the Met "
        "(one-month response deadline). You can also contact the magistrates' court "
        "listings office directly, or instruct a solicitor to obtain the order and "
        "verify the police followed the 48-hour rule and proper court authority.",
        "4b — Estimated legal costs: instructing a criminal defence / POCA solicitor "
        "to trace the magistrates' court order, review detention authority, and oppose "
        "forfeiture or apply for return of the £20,000 typically involves an initial "
        "review and advice stage, plus representation at magistrates' court hearings. "
        "Costs depend on case complexity, whether the application is opposed, and "
        "whether legal aid is available — check legal aid eligibility on GOV.UK. A "
        "solicitor can provide a cost estimate after reviewing the seizure paperwork "
        "and any court documents.",
        "Complain to the police if you believe the seizure was unlawful; refer serious "
        "conduct concerns to the Independent Office for Police Conduct (IOPC).[3]",
        "Do not obstruct the police, destroy evidence, invent or alter records.",
    ],
    details_blocks=[
        {
            "summary": "More detail — Proceeds of Crime Act 2002 and your case",
            "content": (
                "<p>Under Part 5 of the Proceeds of Crime Act 2002<sup>[4]</sup>, police can detain cash "
                "(including the £20,000 seized by the Metropolitan Police) where they "
                "suspect it is "
                "<span class=\"legal-term\" data-tip=\"In legal terms under POCA 2002, 'recoverable property' means property that represents the proceeds of crime, or is intended for use in unlawful conduct. The court must be satisfied, on the balance of probabilities, that the cash is recoverable property before it can order forfeiture under section 283.\">"
                "<a href=\"https://en.wikipedia.org/wiki/Proceeds_of_Crime_Act_2002\" target=\"_blank\" rel=\"noopener noreferrer\">recoverable property</a>"
                "</span> or intended for use in unlawful conduct. Forfeiture is applied for under section 283 POCA<sup>[5]</sup> and is a civil "
                "proceeding decided on the balance of probabilities<sup>[6]</sup> — not beyond "
                "reasonable doubt. If the court is satisfied the cash is "
                "<span class=\"legal-term\" data-tip=\"In legal terms under POCA 2002, 'recoverable property' means property that represents the proceeds of crime, or is intended for use in unlawful conduct. The court must be satisfied, on the balance of probabilities, that the cash is recoverable property before it can order forfeiture under section 283.\">"
                "<a href=\"https://en.wikipedia.org/wiki/Proceeds_of_Crime_Act_2002\" target=\"_blank\" rel=\"noopener noreferrer\">recoverable property</a>"
                "</span><sup>[7]</sup>, it can order forfeiture. Because Client is unable to prove the "
                "money’s origin with receipts or similar documentation, explaining the "
                "source of the funds will be central to resisting forfeiture or seeking "
                "return. Bank statements, withdrawal records, invoices, correspondence, "
                "and any other evidence showing how the £20,000 was lawfully obtained "
                "should be gathered and given to a solicitor. A solicitor can make "
                "representations opposing detention or forfeiture, apply for the cash’s "
                "return, and advise on legal aid eligibility. "
                "<a href=\"#\" class=\"case-detail-link\">Greater detail relating to the circumstances of this case</a></p>"
            ),
        },
        {
            "summary": "More detail — Detention timelines, forfeiture applications, and challenging the seizure",
            "content": (
                "<ul>"
                "<li><strong>How long the police can hold the money before applying to court:</strong> "
                "Initial detention without court authority is limited to 48 hours<sup>[8]</sup>. To keep holding the cash "
                "beyond that, the police must apply to a magistrates' court for continued detention. A "
                "magistrates' court can authorise further detention, and total detention under POCA Part 5 "
                "can run up to two years<sup>[9]</sup>.</li>"
                "<li><strong>How long the application process takes:</strong> An application for continued "
                "detention is made to a magistrates' court and can be dealt with relatively quickly once listed. "
                "A forfeiture application under section 283 POCA is a separate civil proceeding; it is decided "
                "on the balance of probabilities (not beyond reasonable doubt), and the timing depends on court "
                "listing and whether the application is opposed. Early legal input can affect how quickly the "
                "application progresses and whether it is opposed effectively.</li>"
                "<li><strong>Bringing a case to get the money back:</strong> You (through a solicitor) can make "
                "representations to the police or CPS asking for the £20,000 to be returned, or make a court "
                "application for return of property depending on the legal basis of the seizure. If forfeiture "
                "proceedings are started, you can oppose them — the burden is on the police to show, on the "
                "balance of probabilities, that the cash is recoverable property. Evidence of the money's lawful "
                "origin (bank statements, withdrawal records, invoices, correspondence) is central to resisting "
                "forfeiture or securing return. A solicitor can also advise on legal aid eligibility.</li>"
                "<li><strong>If you believe the seizure was unlawful:</strong> You can complain to the police, "
                "and refer serious conduct concerns to the Independent Office for Police Conduct (IOPC)<sup>[10]</sup>. Do not "
                "obstruct the police, destroy evidence, or invent or alter records.</li>"
                "</ul>"
            ),
        },
        {
            "summary": "Sources & footnotes",
            "content": (
                "<ol>"
                "<li>[1] Client statement regarding £20,000 seizure by Metropolitan Police — not independently verified.</li>"
                "<li>[2] "
                "<span class=\"legal-term\" data-tip=\"UK Act of Parliament: Proceeds of Crime Act 2002. Part 5 (ss.45-63) covers detention of cash seized under anti-money-laundering and proceeds-of-crime powers. Police may detain cash suspected to be recoverable property or intended for unlawful conduct.\">Proceeds of Crime Act 2002</span>, "
                "<span class=\"legal-term\" data-tip=\"Part 5 of POCA 2002 (ss.45-63): Detention of cash — police powers to seize, detain, and apply to court for forfeiture of cash.\">Part 5</span> — detention of cash — "
                "<a href=\"https://www.legislation.gov.uk/uksi/2002/29/part/5/made\" target=\"_blank\" rel=\"noopener noreferrer\">legislation.gov.uk</a></li>"
                "<li>[3] "
                "<span class=\"legal-term\" data-tip=\"Independent Office for Police Conduct — the police complaints watchdog for England and Wales. Handles complaints about police conduct, including unlawful seizure of property.\">Independent Office for Police Conduct (IOPC)</span> — police conduct complaints — "
                "<a href=\"https://www.ipoc.police.uk\" target=\"_blank\" rel=\"noopener noreferrer\">ipoc.police.uk</a></li>"
                "<li>[4] "
                "<span class=\"legal-term\" data-tip=\"UK Act of Parliament: Proceeds of Crime Act 2002. Part 5 (ss.45-63) covers detention of cash seized under anti-money-laundering and proceeds-of-crime powers.\">Proceeds of Crime Act 2002</span>, "
                "<span class=\"legal-term\" data-tip=\"Part 5 of POCA 2002 (ss.45-63): Detention of cash — police powers to seize, detain, and apply to court for forfeiture of cash.\">Part 5</span> — detention powers — "
                "<a href=\"https://www.legislation.gov.uk/uksi/2002/29/part/5/made\" target=\"_blank\" rel=\"noopener noreferrer\">legislation.gov.uk</a></li>"
                "<li>[5] "
                "<span class=\"legal-term\" data-tip=\"UK Act of Parliament: Proceeds of Crime Act 2002.\">Proceeds of Crime Act 2002</span>, "
                "<span class=\"legal-term\" data-tip=\"Section 283 POCA 2002: civil forfeiture of cash — magistrates' court may order forfeiture if satisfied, on the balance of probabilities, that cash is recoverable property.\">s.283</span> — civil forfeiture — "
                "<a href=\"https://www.legislation.gov.uk/ukpga/2002/29/section/283\" target=\"_blank\" rel=\"noopener noreferrer\">legislation.gov.uk</a></li>"
                "<li>[6] "
                "<span class=\"legal-term\" data-tip=\"In civil proceedings the standard of proof is the balance of probabilities — more likely than not (over 50%). This is lower than the criminal standard of beyond reasonable doubt.\">Civil standard of proof</span> — "
                "<span class=\"legal-term\" data-tip=\"The civil standard of proof: the court must be satisfied that it is more likely than not (over 50% probability) that the allegation is true. Applied in POCA civil forfeiture proceedings.\">balance of probabilities</span> — Civil Procedure Rules</li>"
                "<li>[7] "
                "<span class=\"legal-term\" data-tip=\"Under POCA 2002, 'recoverable property' means property that represents the proceeds of crime, or is intended for use in unlawful conduct. The court must be satisfied, on the balance of probabilities, that cash is recoverable property before ordering forfeiture under s.283.\">Recoverable property</span> — proceeds of crime definition under POCA 2002</li>"
                "<li>[8] Police detention without warrant — "
                "<span class=\"legal-term\" data-tip=\"POCA 2002 Part 5: police may initially detain seized cash for up to 48 hours without authority; beyond that requires a magistrates' court order.\">48 hours</span> limit — "
                "<span class=\"legal-term\" data-tip=\"Police and Criminal Evidence Act 1984, s.47: powers relating to seizure and detention of property.\">PACE Act 1984 s.47</span> / POCA 2002</li>"
                "<li>[9] "
                "<span class=\"legal-term\" data-tip=\"POCA 2002 Part 5: after initial 48-hour detention, a magistrates' court can authorise further detention. Total detention of seized cash under POCA can run up to two years.\">two years</span> total detention of cash</li>"
                "<li>[10] IOPC complaint process — "
                "<span class=\"legal-term\" data-tip=\"Independent Office for Police Conduct — the police complaints watchdog for England and Wales. Investigates complaints about police conduct including unlawful seizure of property; can refer to police force or Crown Prosecution Service.\">Independent Office for Police Conduct</span> — "
                "<a href=\"https://www.ipoc.police.uk\" target=\"_blank\" rel=\"noopener noreferrer\">ipoc.police.uk</a></li>"
                "</ol>"
            ),
        },
        {
            "summary": "⚖️ Magistrates Court Order — finding the continued-detention order",
            "content": (
                "<ol>"
                "<li>Check the seizure/detention paperwork given when the £20,000 was taken — it should name the court and any hearing dates. If you don't have it, the police records should.</li>"
                "<li>Ask the Metropolitan Police directly which magistrates' court heard the continued-detention application, when, and what order was made. If they won't say, make a Subject Access Request under UK GDPR Art. 15 to the Met — they must disclose personal data they hold about you, which can include the seizure record, custody/detention records, and court application details (one-month deadline to respond).</li>"
                "<li>Contact the magistrates' court itself — for a Met seizure this would typically be a London magistrates' court (often Westminster Magistrates' Court, or the court covering the borough where the cash was seized). Ask the court listings/admin office whether an application was heard and an order made. Getting an actual copy of the order may require a formal request, your solicitor's letter of authority, or a court application.</li>"
                "<li>Instruct a criminal defence / POCA solicitor — they can obtain the order, check whether the police followed the rules (48-hour limit, proper court authority), oppose further detention or the s. 283 forfeiture application, and apply for the £20,000's return. Evidence of lawful origin (bank statements, withdrawal records, invoices) is central.</li>"
                "</ol>"
            ),
        }
    ],
    section_order=["header", "companies_house", "background", "details", "gmaps", "socials"],
    session_storage_key="mdRefreshed",
    footer_icon="🌱",
    footer_brand="seedAI",
    output_filename="index.html",
    css_url="https://seedaiuk.github.io/redress/global.css",
    js_url="https://seedaiuk.github.io/redress/global.js",
)


def _prompt(label: str, default: str | None = None) -> str:
    """Prompt the user for input, with an optional default value."""
    suffix = f" [{default}]" if default else ""
    value = input(f"{label}{suffix}: ").strip()
    return value or default or ""


def _prompt_bool(label: str, default: bool = False) -> bool:
    """Prompt for a yes/no answer."""
    suffix = "Y/n" if default else "y/N"
    value = input(f"{label} [{suffix}]: ").strip().lower()
    if not value:
        return default
    return value in ("y", "yes", "true", "1")


def _prompt_list(label: str) -> list[str]:
    """Prompt for a comma-separated list."""
    raw = input(f"{label} (comma-separated): ").strip()
    if not raw:
        return []
    return [item.strip() for item in raw.split(",") if item.strip()]


def interactive_config() -> ProfileConfig:
    """Collect md profile data interactively from the terminal."""
    print("\n=== md — Interactive Profile Setup ===\n")

    company_name = _prompt("Company name", CONFIG.company_name)
    page_title = _prompt("Page title", f"{company_name} — OSINT Profile")
    h1_text = _prompt("H1 heading text", company_name)
    search_query = _prompt("Google Places search query", company_name)

    print("\n--- Google Maps details (press Enter to skip) ---")
    gmaps_name = _prompt("Business name", company_name)
    gmaps_address = _prompt("Address")
    gmaps_postcode = _prompt("Postcode")
    gmaps_phone = _prompt("Phone")
    gmaps_international = _prompt("International phone (e.g. +44...)")
    gmaps_website = _prompt("Website URL")
    gmaps_category = _prompt("Category")
    gmaps_services = _prompt_list("Services observed")
    gmaps_source = _prompt("Source note", "placeholder — run live lookup to confirm")

    print("\n--- Socials & Directories ---")
    social_url = _prompt("Primary social/directory URL (press Enter to skip)")
    socials: dict[str, dict[str, Any]] = {}
    if social_url:
        social_name = _prompt("Platform name (e.g. Facebook, Treatwell)", "Website")
        socials[social_name.lower()] = {
            "url": social_url,
            "visible_name": _prompt("Visible name", social_name),
            "visible_details": _prompt("Visible details"),
            "source": "observed (public page)",
        }

    print("\n--- Companies House (press Enter to skip) ---")
    ch_name = _prompt("Company name")
    companies_house = None
    if ch_name:
        companies_house = {
            "company_name": ch_name,
            "company_number": _prompt("Company number"),
            "incorporation_date": _prompt("Incorporation date"),
            "registered_office_address": _prompt("Registered office address"),
            "company_status": _prompt("Company status"),
            "nature_of_business": _prompt("Nature of business (SIC)"),
            "latest_accounts_made_up_to": _prompt("Latest accounts made up to"),
            "officers": [],
            "total_officers": "0",
            "company_secretary": "None listed",
            "management_changes": "None recorded",
            "source": "Companies House",
        }

    print("\n--- Live API ---")
    live_api = _prompt_bool("Enable live Places API lookup?", False)

    print("\n--- Output ---")
    output_filename = _prompt("Output filename", CONFIG.output_filename)

    print("\n=== Configuration complete ===\n")

    return ProfileConfig(
        company_name=company_name,
        company_short=company_name,
        page_title=page_title,
        h1_emoji="📄",
        h1_text=h1_text,
        search_query=search_query,
        live_api_enabled=live_api,
        also_known_as=_prompt_list("Also known as (aliases)"),
        gmaps_hardcoded={
            "name": gmaps_name,
            "address": gmaps_address,
            "postcode": gmaps_postcode,
            "phone": gmaps_phone,
            "international_phone": gmaps_international,
            "website": gmaps_website,
            "about_us_url": None,
            "category": gmaps_category,
            "services_observed": gmaps_services,
            "place_id": None,
            "rating": None,
            "reviews": None,
            "google_maps_url": None,
            "source": gmaps_source,
            "collected_on": None,
        },
        socials_hardcoded=socials,
        companies_house=companies_house,
        session_storage_key="mdRefreshed",
        footer_icon="🌱",
        footer_brand="seedAI",
        output_filename=output_filename,
    )


if __name__ == "__main__":
    from pathlib import Path

    parser = argparse.ArgumentParser(description="Render md OSINT profile")
    parser.add_argument(
        "--output",
        default=None,
        help="Output HTML file path (defaults to index.html next to this script)",
    )
    parser.add_argument(
        "--interactive",
        action="store_true",
        help="Prompt for profile data interactively in the terminal",
    )
    args = parser.parse_args()

    if args.interactive:
        config = interactive_config()
    else:
        config = CONFIG

    output_path = args.output or Path(__file__).resolve().parent / config.output_filename
    main(config, output_path)
