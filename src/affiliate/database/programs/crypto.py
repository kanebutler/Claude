"""Crypto affiliate programs database."""

from ...models import AffiliateProgram, ProgramVertical, CommissionType, ComplianceLevel

CRYPTO_PROGRAMS = [
    # Major Exchanges
    AffiliateProgram(
        name="Binance",
        company="Binance Holdings Ltd",
        vertical=ProgramVertical.CRYPTO,
        description="Global cryptocurrency exchange and trading platform",
        commission_type=CommissionType.REVENUE_SHARE,
        commission_rate="40-50% of trading fees",
        commission_details="40% standard, up to 50% for high-volume affiliates",
        cookie_duration=365,
        payout_threshold=10.0,
        payout_frequency="monthly",
        epc=8.5,
        conversion_rate=2.8,
        average_order_value=320.0,
        meta_compliance=ComplianceLevel.YELLOW,
        meta_restrictions=[
            "Crypto advertising restricted in many regions",
            "No price predictions or guarantees",
            "Educational content only",
            "Age 18+ required",
            "Region-specific compliance needed"
        ],
        application_url="https://www.binance.com/en/activity/affiliate",
        application_requirements=["Crypto audience", "Traffic proof", "Compliance knowledge"],
        approval_time="3-5 days",
        regions=["Global (except restricted: US, China, etc.)"],
        recommended_angles=[
            "Crypto trading education for beginners",
            "Exchange comparison and features",
            "How to research cryptocurrencies safely"
        ]
    ),

    AffiliateProgram(
        name="MEXC",
        company="MEXC Global",
        vertical=ProgramVertical.CRYPTO,
        description="Cryptocurrency exchange with extensive altcoin selection",
        commission_type=CommissionType.REVENUE_SHARE,
        commission_rate="Up to 70% of trading fees",
        commission_details="Tiered: 40-70% based on trading volume",
        cookie_duration=365,
        payout_threshold=50.0,
        payout_frequency="monthly",
        epc=7.2,
        conversion_rate=2.2,
        average_order_value=280.0,
        meta_compliance=ComplianceLevel.YELLOW,
        meta_restrictions=[
            "Crypto ads heavily restricted",
            "No financial advice or predictions",
            "Educational angles only",
            "Regional compliance required",
            "Age 18+"
        ],
        application_url="https://www.mexc.com/affiliate",
        application_requirements=["Crypto content creator", "Active audience"],
        approval_time="2-4 days",
        regions=["Global (varies by regulation)"],
        recommended_angles=[
            "Finding new altcoin listings early",
            "Lower-fee exchange alternatives",
            "Cryptocurrency basics and safety"
        ]
    ),

    AffiliateProgram(
        name="Bybit",
        company="Bybit Fintech Limited",
        vertical=ProgramVertical.CRYPTO,
        description="Crypto derivatives and spot trading platform",
        commission_type=CommissionType.REVENUE_SHARE,
        commission_rate="Up to 50% of trading fees",
        commission_details="50% commission on referred users' trading fees",
        cookie_duration=365,
        payout_threshold=10.0,
        payout_frequency="monthly",
        epc=9.2,
        conversion_rate=2.5,
        average_order_value=380.0,
        meta_compliance=ComplianceLevel.RED,
        meta_restrictions=[
            "Derivatives trading heavily restricted",
            "Cannot advertise leverage or futures on Meta",
            "Extremely limited ad approval rates",
            "Educational content only viable approach"
        ],
        application_url="https://www.bybit.com/en-US/affiliates/",
        application_requirements=["Crypto trading audience", "Professional content"],
        approval_time="3-5 days",
        regions=["Global (except restricted jurisdictions)"],
        recommended_angles=[
            "Advanced trading education",
            "Risk management tutorials",
            "Understanding crypto derivatives (educational)"
        ]
    ),

    AffiliateProgram(
        name="Coinbase",
        company="Coinbase Inc",
        vertical=ProgramVertical.CRYPTO,
        description="User-friendly cryptocurrency exchange and wallet",
        commission_type=CommissionType.REVENUE_SHARE,
        commission_rate="50% of trading fees for 3 months",
        commission_details="50% commission on trading fees for first 3 months per user",
        cookie_duration=30,
        payout_threshold=100.0,
        payout_frequency="monthly",
        epc=5.8,
        conversion_rate=3.5,
        average_order_value=180.0,
        meta_compliance=ComplianceLevel.YELLOW,
        meta_restrictions=[
            "Crypto advertising restricted",
            "No investment advice",
            "No price speculation",
            "Educational focus required",
            "Age 18+"
        ],
        application_url="https://www.coinbase.com/affiliates",
        application_requirements=["Crypto/finance audience", "US compliance for US traffic"],
        approval_time="5-7 days",
        network="Impact",
        regions=["100+ countries (varies)"],
        recommended_angles=[
            "How to buy your first Bitcoin safely",
            "Beginner's guide to crypto wallets",
            "Understanding cryptocurrency basics"
        ]
    ),

    AffiliateProgram(
        name="Kraken",
        company="Payward Inc",
        vertical=ProgramVertical.CRYPTO,
        description="Secure cryptocurrency exchange with advanced features",
        commission_type=CommissionType.REVENUE_SHARE,
        commission_rate="20% of trading fees (up to $1000)",
        commission_details="20% commission on trading fees, capped at $1000 per referral",
        cookie_duration=90,
        payout_threshold=50.0,
        payout_frequency="monthly",
        epc=4.5,
        conversion_rate=2.0,
        average_order_value=220.0,
        meta_compliance=ComplianceLevel.YELLOW,
        meta_restrictions=[
            "Crypto advertising restricted",
            "Educational content preferred",
            "No guarantees or predictions",
            "Age 18+",
            "Regional restrictions"
        ],
        application_url="https://www.kraken.com/features/fee-schedule/affiliate-program",
        application_requirements=["Crypto audience", "Quality content"],
        approval_time="7-10 days",
        regions=["Global (except restricted regions)"],
        recommended_angles=[
            "Security-focused crypto exchange",
            "Advanced trading features for serious traders",
            "Crypto staking and earning"
        ]
    ),

    # Wallets & Hardware
    AffiliateProgram(
        name="Ledger",
        company="Ledger SAS",
        vertical=ProgramVertical.CRYPTO,
        description="Hardware wallet for cryptocurrency security",
        commission_type=CommissionType.CPA,
        commission_rate="10-15% per sale",
        commission_details="10% on Ledger Nano S Plus, 15% on Nano X",
        cookie_duration=30,
        payout_threshold=50.0,
        payout_frequency="monthly",
        epc=3.8,
        conversion_rate=1.8,
        average_order_value=180.0,
        meta_compliance=ComplianceLevel.GREEN,
        meta_restrictions=[
            "Security product (less restricted)",
            "No crypto investment advice",
            "Focus on security education"
        ],
        application_url="https://www.ledger.com/affiliates",
        application_requirements=["Crypto/security audience"],
        approval_time="3-5 days",
        network="Impact",
        regions=["Global"],
        recommended_angles=[
            "Hardware wallet security vs software wallets",
            "Protecting crypto from exchange hacks",
            "Cold storage for long-term holders"
        ]
    ),

    AffiliateProgram(
        name="Zengo",
        company="Zengo Ltd",
        vertical=ProgramVertical.CRYPTO,
        description="Keyless cryptocurrency wallet with biometric security",
        commission_type=CommissionType.REVENUE_SHARE,
        commission_rate="$10 per $500 traded",
        commission_details="$10 commission for every $500 your referrals trade",
        cookie_duration=90,
        payout_threshold=50.0,
        payout_frequency="monthly",
        epc=2.2,
        conversion_rate=3.0,
        average_order_value=75.0,
        meta_compliance=ComplianceLevel.GREEN,
        meta_restrictions=[
            "Wallet product (easier to advertise)",
            "Security focus acceptable",
            "No trading advice"
        ],
        application_url="https://zengo.com/affiliates/",
        application_requirements=["Crypto audience", "Content creation"],
        approval_time="3-5 days",
        regions=["Global"],
        recommended_angles=[
            "Simplifying crypto wallet security",
            "No seed phrase vulnerability",
            "Beginner-friendly crypto storage"
        ]
    ),

    # Crypto Tax & Tools
    AffiliateProgram(
        name="CoinLedger",
        company="CoinLedger Inc",
        vertical=ProgramVertical.CRYPTO,
        description="Cryptocurrency tax software",
        commission_type=CommissionType.RECURRING,
        commission_rate="25% recurring",
        commission_details="25% recurring commission on all plans",
        cookie_duration=60,
        payout_threshold=50.0,
        payout_frequency="monthly",
        epc=6.5,
        conversion_rate=2.5,
        average_order_value=260.0,
        meta_compliance=ComplianceLevel.GREEN,
        meta_restrictions=[
            "Tax software (less restricted)",
            "Educational content encouraged",
            "No crypto trading promotion needed"
        ],
        application_url="https://coinledger.io/affiliates",
        application_requirements=["Crypto/tax audience", "Finance content"],
        approval_time="2-4 days",
        network="PartnerStack",
        regions=["United States, Canada, Australia, UK"],
        recommended_angles=[
            "Crypto tax reporting made simple",
            "Avoiding crypto tax mistakes",
            "Tax-loss harvesting strategies"
        ]
    ),
]
