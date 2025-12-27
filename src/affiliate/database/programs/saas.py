"""SaaS affiliate programs database."""

from ...models import AffiliateProgram, ProgramVertical, CommissionType, ComplianceLevel

SAAS_PROGRAMS = [
    # Email Marketing
    AffiliateProgram(
        name="Moosend",
        company="Moosend Ltd",
        vertical=ProgramVertical.SAAS,
        description="Email marketing and automation platform",
        commission_type=CommissionType.RECURRING,
        commission_rate="40% recurring",
        commission_details="40% recurring commission for the lifetime of the customer",
        cookie_duration=90,
        payout_threshold=100.0,
        payout_frequency="monthly",
        epc=2.5,
        conversion_rate=3.5,
        average_order_value=95.0,
        meta_compliance=ComplianceLevel.GREEN,
        meta_restrictions=[],
        application_url="https://moosend.com/affiliate-program/",
        application_requirements=["Active website or social media", "Relevant audience"],
        approval_time="1-3 days",
        regions=["Global"],
        recommended_angles=[
            "Email marketing for small businesses",
            "Affordable Mailchimp alternative",
            "Automation for e-commerce stores"
        ]
    ),

    AffiliateProgram(
        name="AWeber",
        company="AWeber Communications",
        vertical=ProgramVertical.SAAS,
        description="Email marketing platform for small businesses",
        commission_type=CommissionType.HYBRID,
        commission_rate="200% first month + 30% recurring",
        commission_details="200% of customer's first month payment, then 30% recurring",
        cookie_duration=365,
        payout_threshold=30.0,
        payout_frequency="monthly",
        epc=3.2,
        conversion_rate=2.8,
        average_order_value=140.0,
        meta_compliance=ComplianceLevel.GREEN,
        meta_restrictions=[],
        application_url="https://www.aweber.com/affiliates.htm",
        application_requirements=["Marketing experience", "Content creation"],
        approval_time="2-5 days",
        regions=["Global"],
        recommended_angles=[
            "Email marketing for coaches and creators",
            "Newsletter platform comparison",
            "Marketing automation made simple"
        ]
    ),

    # CRM/Sales
    AffiliateProgram(
        name="HubSpot",
        company="HubSpot Inc",
        vertical=ProgramVertical.SAAS,
        description="CRM and inbound marketing platform",
        commission_type=CommissionType.RECURRING,
        commission_rate="30% recurring up to 1 year",
        commission_details="30% recurring monthly commission for up to 12 months",
        cookie_duration=90,
        payout_threshold=100.0,
        payout_frequency="monthly",
        epc=4.5,
        conversion_rate=2.2,
        average_order_value=450.0,
        meta_compliance=ComplianceLevel.GREEN,
        meta_restrictions=[],
        application_url="https://www.hubspot.com/partners/affiliates",
        application_requirements=["Professional website", "Marketing expertise", "Target audience"],
        approval_time="5-7 days",
        network="Impact",
        regions=["Global"],
        recommended_angles=[
            "All-in-one CRM for growing teams",
            "Free CRM with paid upgrades path",
            "Sales and marketing alignment tool"
        ]
    ),

    AffiliateProgram(
        name="Pipedrive",
        company="Pipedrive Inc",
        vertical=ProgramVertical.SAAS,
        description="Sales CRM and pipeline management",
        commission_type=CommissionType.RECURRING,
        commission_rate="30-40% recurring",
        commission_details="33% recurring (Essential/Advanced) or 40% (Professional/Enterprise)",
        cookie_duration=90,
        payout_threshold=100.0,
        payout_frequency="monthly",
        epc=3.8,
        conversion_rate=3.0,
        average_order_value=290.0,
        meta_compliance=ComplianceLevel.GREEN,
        meta_restrictions=[],
        application_url="https://www.pipedrive.com/en/affiliates",
        application_requirements=["Sales/marketing audience", "Content creation ability"],
        approval_time="3-5 days",
        network="PartnerStack",
        regions=["Global"],
        recommended_angles=[
            "Visual sales pipeline management",
            "CRM for sales teams that actually sell",
            "Simple alternative to Salesforce"
        ]
    ),

    # SEO Tools
    AffiliateProgram(
        name="Semrush",
        company="Semrush Inc",
        vertical=ProgramVertical.SAAS,
        description="All-in-one SEO and digital marketing platform",
        commission_type=CommissionType.HYBRID,
        commission_rate="$200 new subscription + $10 trial + $0.01 per free signup",
        commission_details="$200 for new paid subscriptions, $10 for trials, $0.01 for free signups",
        cookie_duration=120,
        payout_threshold=50.0,
        payout_frequency="monthly",
        epc=5.2,
        conversion_rate=1.8,
        average_order_value=550.0,
        meta_compliance=ComplianceLevel.GREEN,
        meta_restrictions=[],
        application_url="https://www.semrush.com/partners/",
        application_requirements=["SEO/marketing audience", "Quality content"],
        approval_time="1-3 days",
        network="Impact",
        regions=["Global"],
        recommended_angles=[
            "Complete SEO toolkit for agencies",
            "Keyword research and competitor analysis",
            "Content marketing and SEO together"
        ]
    ),

    AffiliateProgram(
        name="Ahrefs",
        company="Ahrefs Pte Ltd",
        vertical=ProgramVertical.SAAS,
        description="SEO tools for backlinks and keyword research",
        commission_type=CommissionType.CPA,
        commission_rate="$200-350 per sale",
        commission_details="$200-350 based on plan tier",
        cookie_duration=60,
        payout_threshold=100.0,
        payout_frequency="monthly",
        epc=6.5,
        conversion_rate=1.5,
        average_order_value=850.0,
        meta_compliance=ComplianceLevel.GREEN,
        meta_restrictions=[],
        application_url="https://ahrefs.com/affiliates",
        application_requirements=["SEO audience", "Professional content"],
        approval_time="Manual review, 5-10 days",
        regions=["Global"],
        recommended_angles=[
            "Backlink analysis and link building",
            "SEO tool comparison (vs Semrush)",
            "Content gap and opportunity finder"
        ]
    ),

    # Project Management
    AffiliateProgram(
        name="ClickUp",
        company="ClickUp Inc",
        vertical=ProgramVertical.SAAS,
        description="All-in-one productivity and project management platform",
        commission_type=CommissionType.HYBRID,
        commission_rate="25% recurring + bonuses",
        commission_details="25% recurring commission plus volume bonuses",
        cookie_duration=60,
        payout_threshold=100.0,
        payout_frequency="monthly",
        epc=2.8,
        conversion_rate=3.2,
        average_order_value=180.0,
        meta_compliance=ComplianceLevel.GREEN,
        meta_restrictions=[],
        application_url="https://clickup.com/affiliates",
        application_requirements=["Productivity/business audience"],
        approval_time="2-4 days",
        regions=["Global"],
        recommended_angles=[
            "Replace multiple tools with one platform",
            "Project management for remote teams",
            "Notion alternative with more features"
        ]
    ),

    AffiliateProgram(
        name="Notion",
        company="Notion Labs Inc",
        vertical=ProgramVertical.SAAS,
        description="All-in-one workspace for notes, docs, and collaboration",
        commission_type=CommissionType.RECURRING,
        commission_rate="50% recurring up to $1000",
        commission_details="50% recurring commission, capped at $1000 per customer",
        cookie_duration=30,
        payout_threshold=100.0,
        payout_frequency="monthly",
        epc=3.5,
        conversion_rate=4.0,
        average_order_value=160.0,
        meta_compliance=ComplianceLevel.GREEN,
        meta_restrictions=[],
        application_url="https://www.notion.so/affiliates",
        application_requirements=["Active Notion user", "Relevant audience"],
        approval_time="3-7 days",
        regions=["Global"],
        recommended_angles=[
            "Second brain and knowledge management",
            "Team wiki and documentation",
            "Student organization and note-taking"
        ]
    ),
]
