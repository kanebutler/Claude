"""Finance affiliate programs database."""

from ...models import AffiliateProgram, ProgramVertical, CommissionType, ComplianceLevel

FINANCE_PROGRAMS = [
    # Trading Platforms
    AffiliateProgram(
        name="eToro",
        company="eToro Ltd",
        vertical=ProgramVertical.FINANCE,
        description="Social trading and multi-asset investment platform",
        commission_type=CommissionType.CPA,
        commission_rate="Up to $250 CPA",
        commission_details="CPA varies by region: $100-250 per qualified deposit",
        cookie_duration=30,
        payout_threshold=100.0,
        payout_frequency="monthly",
        epc=4.2,
        conversion_rate=2.5,
        average_order_value=180.0,
        meta_compliance=ComplianceLevel.YELLOW,
        meta_restrictions=[
            "Must use Special Ad Category for financial services",
            "No guaranteed returns or income claims",
            "Age 18+ targeting only",
            "Region restrictions apply"
        ],
        application_url="https://partners.etoro.com/",
        application_requirements=["Finance/investing audience", "Traffic proof", "Compliance knowledge"],
        approval_time="5-10 days",
        regions=["Europe", "Asia", "LatAm (US restricted)"],
        recommended_angles=[
            "Social trading and copy trading education",
            "Multi-asset portfolio diversification",
            "Beginner-friendly investing platform"
        ]
    ),

    AffiliateProgram(
        name="Robinhood",
        company="Robinhood Markets Inc",
        vertical=ProgramVertical.FINANCE,
        description="Commission-free stock and crypto trading app",
        commission_type=CommissionType.CPA,
        commission_rate="$5-20 per qualified signup",
        commission_details="Varies by promotion, typically $10 per signup",
        cookie_duration=30,
        payout_threshold=100.0,
        payout_frequency="monthly",
        epc=1.8,
        conversion_rate=3.5,
        average_order_value=50.0,
        meta_compliance=ComplianceLevel.YELLOW,
        meta_restrictions=[
            "Special Ad Category required",
            "No investment advice or guarantees",
            "Clear risk disclosure needed",
            "Age 18+ only"
        ],
        application_url="https://robinhood.com/us/en/about/affiliates/",
        application_requirements=["US audience", "Finance content", "Compliance adherence"],
        approval_time="7-14 days",
        regions=["United States only"],
        recommended_angles=[
            "Commission-free trading for beginners",
            "Mobile-first investing app",
            "Fractional shares and crypto access"
        ]
    ),

    # Forex/CFD
    AffiliateProgram(
        name="PU Prime",
        company="Pacific Union LLC",
        vertical=ProgramVertical.FINANCE,
        description="Forex and CFD trading platform",
        commission_type=CommissionType.CPA,
        commission_rate="Up to $455 per qualified trader",
        commission_details="$300-455 CPA based on trader deposit amount",
        cookie_duration=60,
        payout_threshold=100.0,
        payout_frequency="monthly",
        epc=6.8,
        conversion_rate=1.2,
        average_order_value=400.0,
        meta_compliance=ComplianceLevel.RED,
        meta_restrictions=[
            "Highly restricted on Meta",
            "CFD/Forex advertising heavily limited",
            "Requires regulatory compliance documentation",
            "Many regions prohibit advertising"
        ],
        application_url="https://www.puprime.com/partners",
        application_requirements=["Forex trading audience", "Compliance expertise", "Regional licensing"],
        approval_time="10-14 days with verification",
        regions=["Asia-Pacific", "Middle East (varies by regulation)"],
        recommended_angles=[
            "Advanced trading tools for experienced traders",
            "Low spread and tight execution",
            "Educational content only (avoid direct promotion)"
        ]
    ),

    AffiliateProgram(
        name="Vantage",
        company="Vantage Global Limited",
        vertical=ProgramVertical.FINANCE,
        description="Multi-asset trading platform",
        commission_type=CommissionType.CPA,
        commission_rate="Up to $800 CPA",
        commission_details="Tiered CPA: $500-800 based on client funding",
        cookie_duration=90,
        payout_threshold=100.0,
        payout_frequency="monthly",
        epc=7.2,
        conversion_rate=1.0,
        average_order_value=650.0,
        meta_compliance=ComplianceLevel.RED,
        meta_restrictions=[
            "CFD advertising severely restricted",
            "Requires financial services certification",
            "Region-specific regulations apply",
            "Educational angles only recommended"
        ],
        application_url="https://www.vantagemarkets.com/partners/",
        application_requirements=["Trading audience", "Regulatory knowledge", "Professional website"],
        approval_time="7-14 days with compliance review",
        regions=["Global (except restricted jurisdictions)"],
        recommended_angles=[
            "Trading education and tutorials",
            "Platform comparison content",
            "Risk management education"
        ]
    ),

    # Investment Apps
    AffiliateProgram(
        name="Acorns",
        company="Acorns Grow Inc",
        vertical=ProgramVertical.FINANCE,
        description="Micro-investing and automated savings app",
        commission_type=CommissionType.CPA,
        commission_rate="$5-15 per lead",
        commission_details="$10 average per new subscription",
        cookie_duration=30,
        payout_threshold=50.0,
        payout_frequency="monthly",
        epc=2.2,
        conversion_rate=4.0,
        average_order_value=38.0,
        meta_compliance=ComplianceLevel.YELLOW,
        meta_restrictions=[
            "Special Ad Category for financial services",
            "No guaranteed returns",
            "Educational focus required",
            "Age 18+"
        ],
        application_url="https://www.acorns.com/affiliate/",
        application_requirements=["Personal finance audience", "US traffic"],
        approval_time="5-7 days",
        network="Impact",
        regions=["United States only"],
        recommended_angles=[
            "Round-up savings and micro-investing",
            "Investing for complete beginners",
            "Automated portfolio building"
        ]
    ),

    AffiliateProgram(
        name="Personal Capital",
        company="Empower Retirement",
        vertical=ProgramVertical.FINANCE,
        description="Wealth management and financial planning platform",
        commission_type=CommissionType.CPA,
        commission_rate="$40-100 per qualified lead",
        commission_details="Higher payouts for qualified wealth management leads",
        cookie_duration=30,
        payout_threshold=100.0,
        payout_frequency="monthly",
        epc=5.5,
        conversion_rate=1.8,
        average_order_value=300.0,
        meta_compliance=ComplianceLevel.YELLOW,
        meta_restrictions=[
            "Special Ad Category required",
            "No guarantees on returns",
            "Advisor disclosure needed",
            "Age 25+ targeting recommended"
        ],
        application_url="https://www.personalcapital.com/affiliate-program",
        application_requirements=["Finance/wealth audience", "Quality content", "US traffic"],
        approval_time="7-10 days",
        network="CJ Affiliate",
        regions=["United States only"],
        recommended_angles=[
            "Free financial planning tools",
            "Net worth tracking and budgeting",
            "Retirement planning resources"
        ]
    ),

    # Banking
    AffiliateProgram(
        name="Chime",
        company="Chime Financial Inc",
        vertical=ProgramVertical.FINANCE,
        description="Mobile banking with no monthly fees",
        commission_type=CommissionType.CPA,
        commission_rate="$20-50 per qualified account",
        commission_details="$35 average per new account with direct deposit",
        cookie_duration=30,
        payout_threshold=50.0,
        payout_frequency="monthly",
        epc=3.2,
        conversion_rate=3.8,
        average_order_value=90.0,
        meta_compliance=ComplianceLevel.YELLOW,
        meta_restrictions=[
            "Special Ad Category for financial services",
            "FDIC disclosures required",
            "No misleading claims about banking",
            "Age 18+"
        ],
        application_url="https://www.chime.com/affiliate/",
        application_requirements=["Personal finance audience", "US traffic", "Mobile-focused content"],
        approval_time="5-7 days",
        regions=["United States only"],
        recommended_angles=[
            "Fee-free banking alternative",
            "Early direct deposit access",
            "Building credit with secured cards"
        ]
    ),

    AffiliateProgram(
        name="SoFi",
        company="SoFi Technologies Inc",
        vertical=ProgramVertical.FINANCE,
        description="All-in-one finance app for banking, investing, and loans",
        commission_type=CommissionType.CPA,
        commission_rate="$50-125 per sale",
        commission_details="Varies by product: $50-75 (banking), $100-125 (loans)",
        cookie_duration=45,
        payout_threshold=100.0,
        payout_frequency="monthly",
        epc=4.8,
        conversion_rate=2.2,
        average_order_value=200.0,
        meta_compliance=ComplianceLevel.YELLOW,
        meta_restrictions=[
            "Special Ad Category required",
            "Product-specific disclosures",
            "No guaranteed approval claims",
            "Age 18+"
        ],
        application_url="https://www.sofi.com/affiliate-program/",
        application_requirements=["Finance audience", "Quality content", "US traffic"],
        approval_time="7-10 days",
        network="Impact",
        regions=["United States only"],
        recommended_angles=[
            "All-in-one financial platform",
            "Student loan refinancing",
            "High-yield savings accounts"
        ]
    ),
]
