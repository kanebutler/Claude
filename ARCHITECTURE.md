# Affiliate Marketing Research & Strategy Tool - Architecture

## Project Structure

```
affiliate-marketing-tool/
├── src/
│   ├── models/              # Data models
│   │   ├── program.py       # Affiliate program model
│   │   ├── campaign.py      # Campaign model
│   │   ├── ad_copy.py       # Ad copy model
│   │   └── analytics.py     # Analytics/ROI models
│   ├── database/            # Program database and research
│   │   ├── programs/        # Program data by vertical
│   │   │   ├── saas.py
│   │   │   ├── finance.py
│   │   │   └── crypto.py
│   │   ├── research.py      # Research engine
│   │   └── comparator.py    # Program comparison
│   ├── generators/          # Content generators
│   │   ├── ad_copy.py       # Ad copy generator
│   │   ├── video_script.py  # Video script generator
│   │   ├── carousel.py      # Carousel ad generator
│   │   ├── landing_page.py  # Landing page generator
│   │   ├── email.py         # Email sequence generator
│   │   └── retargeting.py   # Retargeting ad generator
│   ├── analyzers/           # Analysis engines
│   │   ├── roi.py           # ROI calculator
│   │   ├── compliance.py    # Compliance checker
│   │   └── competition.py   # Competition analyzer
│   ├── templates/           # Template libraries
│   │   ├── hooks.py         # Hook templates by vertical
│   │   ├── headlines.py     # Headline templates
│   │   ├── copy_frameworks.py # Copy frameworks
│   │   └── landing_pages.py # Landing page templates
│   ├── exporters/           # Export functionality
│   │   ├── markdown.py      # Markdown export
│   │   ├── html.py          # HTML export
│   │   ├── json.py          # JSON export
│   │   └── csv.py           # CSV export
│   └── utils/               # Utilities
│       ├── formatters.py    # Output formatters
│       └── validators.py    # Input validators
├── cli.py                   # CLI interface
├── config.py                # Configuration
├── requirements.txt         # Dependencies
└── README.md                # Documentation
```

## Core Components

### 1. Data Models
- **Program**: Affiliate program details (commission, cookie duration, etc.)
- **Campaign**: Complete campaign with ads, landing page, emails
- **AdCopy**: Individual ad variations with compliance status
- **ROIProjection**: ROI calculations and scenarios

### 2. Database Module
- **ProgramDatabase**: In-memory database of affiliate programs
- **ResearchEngine**: Search and filter programs by criteria
- **Comparator**: Side-by-side program comparison

### 3. Generators
- **AdCopyGenerator**: Generate ad variations with hooks, headlines, CTAs
- **VideoScriptGenerator**: Scene-by-scene video scripts
- **CarouselGenerator**: Multi-card carousel ads
- **LandingPageGenerator**: Full landing page copy
- **EmailGenerator**: Complete email sequences
- **RetargetingGenerator**: Retargeting ad sequences

### 4. Analyzers
- **ROICalculator**: Multi-scenario ROI projections
- **ComplianceChecker**: Platform-specific compliance validation
- **CompetitionAnalyzer**: Competition and angle recommendations

### 5. Templates
- Hook library (curiosity, problem-aware, story, educational)
- Headline templates (benefit, social proof, urgency)
- Copy frameworks (problem-solution, story-based, educational)
- Landing page structures

## CLI Commands

### Research Phase
- `/research [vertical] [sub-niche]` - Search programs
- `/compare [program1] [program2]` - Compare programs
- `/trending` - Show trending opportunities

### Analysis Phase
- `/roi [program] [budget] [traffic_source]` - Calculate ROI
- `/compliance [program] [ad_platform]` - Check compliance
- `/competition [program] [region]` - Analyze competition

### Generation Phase
- `/ads [program] [format] [count]` - Generate ad copy
- `/video [program] [length] [style]` - Generate video script
- `/carousel [program] [cards] [angle]` - Generate carousel
- `/hooks [program] [count]` - Generate hooks
- `/headlines [program] [count]` - Generate headlines
- `/landing [program] [angle]` - Generate landing page
- `/emails [program] [sequence_type] [length]` - Generate emails
- `/retarget [program] [segment] [variations]` - Generate retargeting ads
- `/abtest [element] [program]` - Create A/B test plan

### Full Campaign
- `/campaign [program] [budget] [duration]` - Generate complete campaign

## Technology Stack

- **CLI Framework**: Typer (consistent with existing codebase)
- **Console Output**: Rich (for beautiful formatting)
- **Data Validation**: Pydantic
- **Templates**: Jinja2 (for complex templates)
- **Export**: Custom exporters for various formats

## Design Principles

1. **Modular**: Each component is independent and testable
2. **Extensible**: Easy to add new verticals, templates, or platforms
3. **Compliant**: Built-in compliance checking for all content
4. **Educational**: Includes explanations and best practices
5. **Production-Ready**: Professional output suitable for real campaigns
