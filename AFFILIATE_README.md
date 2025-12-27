# 🎯 Affiliate Marketing Research & Strategy Tool

A comprehensive CLI tool for researching affiliate programs, analyzing ROI potential, and generating compliant ad copy for **SaaS, Finance, and Crypto** verticals with a focus on **Meta (Facebook/Instagram) advertising**.

## ⚡ Features

- **📊 Program Research**: Search 25+ curated affiliate programs across SaaS, Finance, and Crypto
- **💰 ROI Analysis**: Multi-scenario ROI projections with sensitivity analysis
- **✅ Compliance Checking**: Built-in Meta ads compliance validation
- **🎯 Competition Analysis**: Identify saturated vs. opportunity angles
- **📝 Ad Copy Generation**: AI-powered compliant ad variations with hooks, headlines, and CTAs
- **🎣 Template Libraries**: 100+ proven hooks and headlines by vertical
- **⚖️ Program Comparison**: Side-by-side program analysis

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
cd Claude

# Install dependencies (if not already installed)
pip install -r requirements.txt

# Make CLI executable
chmod +x affiliate_cli.py
```

### Basic Usage

```bash
# Research SaaS programs
python affiliate_cli.py research saas

# Get program details
python affiliate_cli.py info "Moosend"

# Calculate ROI projection
python affiliate_cli.py roi "Coinbase" --budget 1000

# Generate ad copy variations
python affiliate_cli.py ads "HubSpot" --count 5

# Check compliance
python affiliate_cli.py compliance "Binance"

# Analyze competition
python affiliate_cli.py competition "Semrush"
```

## 📚 Available Commands

### Research Commands

#### `research` - Search for programs
```bash
# Search by vertical
python affiliate_cli.py research saas
python affiliate_cli.py research finance
python affiliate_cli.py research crypto

# Search by keyword
python affiliate_cli.py research --keyword email

# Filter by minimum EPC
python affiliate_cli.py research finance --min-epc 5.0
```

#### `trending` - Show top programs by EPC
```bash
python affiliate_cli.py trending
```

#### `info` - Get detailed program information
```bash
python affiliate_cli.py info "Moosend"
python affiliate_cli.py info "eToro"
python affiliate_cli.py info "Binance"
```

#### `compare` - Compare two programs
```bash
python affiliate_cli.py compare "Moosend" "AWeber"
python affiliate_cli.py compare "Coinbase" "Binance"
python affiliate_cli.py compare "Semrush" "Ahrefs"
```

### Analysis Commands

#### `roi` - Calculate ROI projections
```bash
# Basic ROI calculation
python affiliate_cli.py roi "HubSpot" --budget 1000

# Specify traffic source
python affiliate_cli.py roi "Coinbase" --budget 500 --source meta
python affiliate_cli.py roi "Semrush" --budget 2000 --source google
```

**Output includes:**
- Conservative, Moderate, and Optimistic scenarios
- Impressions, clicks, conversions, and revenue projections
- ROI percentages
- Sensitivity analysis (what-if scenarios)
- Actionable recommendations

#### `compliance` - Check Meta ads compliance
```bash
# Get compliance guidelines for a program
python affiliate_cli.py compliance "Binance"

# Check specific ad text
python affiliate_cli.py compliance "eToro" --text "Make money with eToro trading!"
```

**Checks for:**
- Prohibited phrases (income claims, price predictions, etc.)
- Required disclaimers
- Special Ad Category requirements
- Platform-specific restrictions

#### `competition` - Analyze competition level
```bash
# Analyze competition
python affiliate_cli.py competition "Notion"

# Specify region
python affiliate_cli.py competition "Robinhood" --region "United States"
```

**Provides:**
- Competition level (Low/Medium/High)
- Estimated CPM ranges
- Saturated angles to avoid
- Opportunity angles to exploit
- Strategic recommendations
- Recommended budget

### Content Generation Commands

#### `ads` - Generate ad copy variations
```bash
# Generate 5 variations (default)
python affiliate_cli.py ads "Moosend"

# Specify number of variations
python affiliate_cli.py ads "Coinbase" --count 10

# Custom marketing angle
python affiliate_cli.py ads "HubSpot" --angle "CRM for startups"
```

**Each variation includes:**
- Full primary text (500 chars)
- Headline (40 chars)
- Description (30 chars)
- CTA button text
- Hook type (curiosity, problem, story, educational, social proof)
- Compliance status and notes

#### `hooks` - Get hook templates
```bash
# Get all hooks for a vertical
python affiliate_cli.py hooks saas --count 10
python affiliate_cli.py hooks finance --count 15
python affiliate_cli.py hooks crypto --count 20

# Filter by hook type
python affiliate_cli.py hooks saas --type curiosity
python affiliate_cli.py hooks finance --type educational
python affiliate_cli.py hooks crypto --type story
```

**Hook types:**
- `curiosity` - Pattern interrupts
- `problem` - Pain point focused
- `story` - Personal narratives
- `educational` - Value-first (best for finance/crypto compliance)
- `social_proof` - Numbers and testimonials
- `contrarian` - Challenge assumptions

#### `headlines` - Get headline templates
```bash
# Get headlines by intent
python affiliate_cli.py headlines --intent benefit
python affiliate_cli.py headlines --intent curiosity
python affiliate_cli.py headlines --intent social_proof
python affiliate_cli.py headlines --intent urgency

# Specify count
python affiliate_cli.py headlines --intent benefit --count 20
```

## 📊 Program Database

### SaaS Programs (8)
- **Email Marketing**: Moosend (40% recurring), AWeber (200% + 30% recurring)
- **CRM/Sales**: HubSpot (30% recurring), Pipedrive (30-40% recurring)
- **SEO Tools**: Semrush ($200-350/sale), Ahrefs ($200-350/sale)
- **Project Management**: ClickUp (25% recurring), Notion (50% recurring)

### Finance Programs (8)
- **Trading**: eToro (up to $250 CPA), Robinhood ($5-20/lead)
- **Forex/CFD**: PU Prime ($455 CPA), Vantage (up to $800 CPA)
- **Investment Apps**: Acorns ($5-15/lead), Personal Capital ($40-100/lead)
- **Banking**: Chime ($20-50/account), SoFi ($50-125/sale)

### Crypto Programs (9)
- **Exchanges**: Binance (40-50% fees), MEXC (up to 70%), Bybit (50%), Coinbase (50% for 3mo), Kraken (20%)
- **Wallets**: Ledger (10-15%), Zengo ($10 per $500 traded)
- **Tax Software**: CoinLedger (25% recurring)

## 🎨 Example Workflows

### Workflow 1: Finding the Right Program
```bash
# 1. Research high-paying SaaS programs
python affiliate_cli.py research saas --min-epc 4.0

# 2. Get details on top programs
python affiliate_cli.py info "Semrush"
python affiliate_cli.py info "HubSpot"

# 3. Compare them
python affiliate_cli.py compare "Semrush" "HubSpot"

# 4. Calculate ROI
python affiliate_cli.py roi "Semrush" --budget 1000
```

### Workflow 2: Launching a Campaign
```bash
# 1. Check program info
python affiliate_cli.py info "Coinbase"

# 2. Analyze competition
python affiliate_cli.py competition "Coinbase"

# 3. Check compliance requirements
python affiliate_cli.py compliance "Coinbase"

# 4. Generate ad variations
python affiliate_cli.py ads "Coinbase" --count 5

# 5. Calculate expected ROI
python affiliate_cli.py roi "Coinbase" --budget 500
```

### Workflow 3: Ad Copy Creation
```bash
# 1. Get hook ideas
python affiliate_cli.py hooks finance --type educational

# 2. Get headline templates
python affiliate_cli.py headlines --intent benefit --count 10

# 3. Generate full ad variations
python affiliate_cli.py ads "Acorns" --count 5 --angle "investing for beginners"

# 4. Validate compliance
python affiliate_cli.py compliance "Acorns" --text "Start investing with just $5..."
```

## ⚠️ Compliance Guidelines

### Meta Ads Restrictions

**Finance & Crypto (HEAVILY RESTRICTED):**
- ❌ NO income/earnings claims ("Make $X per day")
- ❌ NO guaranteed returns ("Guaranteed 10% ROI")
- ❌ NO before/after financial comparisons
- ❌ NO price predictions (crypto)
- ✅ Use Special Ad Category for Financial Services
- ✅ Educational angles ("Learn how to...")
- ✅ Tool/platform positioning
- ✅ Security and safety focus

**SaaS (EASIER):**
- ✅ Feature comparisons OK
- ✅ Before/after workflows OK
- ✅ Productivity claims OK
- ❌ Avoid disparagement of competitors

### Compliance Levels

- 🟢 **GREEN**: Easy to advertise (most SaaS, hardware wallets, tax software)
- 🟡 **YELLOW**: Some restrictions (finance apps, major crypto exchanges)
- 🔴 **RED**: Very difficult (Forex/CFD, derivatives, some crypto)

## 🏗️ Architecture

```
src/affiliate/
├── models/              # Data models (Program, Campaign, AdCopy, Analytics)
├── database/            # Program data by vertical
│   └── programs/        # SaaS, Finance, Crypto programs
├── analyzers/           # ROI, Compliance, Competition analysis
├── generators/          # Content generators (ads, landing pages, etc.)
├── templates/           # Hook, headline, and framework libraries
└── exporters/           # Export functionality (future)
```

## 🔧 Development

### Project Structure
- `affiliate_cli.py` - Main CLI interface
- `src/affiliate/` - Core functionality
- `ARCHITECTURE.md` - Detailed architecture documentation

### Adding New Programs

Edit the relevant file in `src/affiliate/database/programs/`:
- `saas.py` - SaaS programs
- `finance.py` - Finance programs
- `crypto.py` - Crypto programs

Use the `AffiliateProgram` model with all required fields.

## 📝 Notes

### Data Sources
Program data is curated from:
- Affiliate network pages (Impact, ShareASale, CJ, PartnerStack)
- Program-specific affiliate pages
- Industry benchmarks and reports

### Compliance Disclaimer
This tool provides guidance based on Meta's 2025 policies. Always:
- Review Meta's current advertising policies
- Test ads in Ads Manager
- Consult legal/compliance if unsure
- Include required disclaimers on landing pages

### ROI Projections
ROI calculations use industry benchmarks and should be treated as estimates. Actual results vary based on:
- Creative quality
- Landing page conversion rate
- Audience targeting
- Offer strength
- Seasonal factors

## 🎯 Roadmap

**Coming Soon:**
- ✅ ~~Ad copy generation~~ (DONE)
- 🚧 Video script generator
- 🚧 Carousel ad generator
- 🚧 Landing page generator
- 🚧 Email sequence generator
- 🚧 Retargeting ad sequences
- 🚧 A/B testing framework
- 🚧 Campaign export (PDF, HTML, Markdown)
- 🚧 Web UI interface

## 📄 License

This tool is provided for educational and research purposes. Use affiliate programs in compliance with their terms of service and platform advertising policies.

## 🤝 Contributing

This is a specialized tool for affiliate marketing research. Contributions to expand the program database or improve compliance checking are welcome.

---

**Built for affiliate marketers who value compliance, data-driven decisions, and high-quality creative.**
