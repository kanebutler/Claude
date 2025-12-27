"""Hook templates library organized by vertical and type."""

from typing import List, Dict
from ..models import ProgramVertical, HookType


class HookLibrary:
    """Library of proven ad hooks by vertical and type."""

    # SaaS Hooks
    SAAS_HOOKS = {
        HookType.CURIOSITY: [
            "The tool my team refused to stop using...",
            "Why I canceled 4 subscriptions for this one app",
            "I automated 6 hours of work. Here's how.",
            "My inbox used to stress me out. Not anymore.",
            "The software hack that changed my workflow",
            "Nobody talks about this {category} feature...",
            "I tested 12 {category} tools. This one won.",
        ],
        HookType.PROBLEM: [
            "Still copying and pasting between apps?",
            "Your spreadsheet shouldn't take 3 hours",
            "If your CRM feels like a second job...",
            "Tired of tools that promise and underdeliver?",
            "Your team doesn't need another meeting",
            "Paying for 5 tools that do the same thing?",
        ],
        HookType.CONTRARIAN: [
            "I was wrong about {category}",
            "Forget everything you know about {task}",
            "This isn't another {category} tool",
            "Stop using {competitor} for {task}",
            "You don't need a {expensive_category}",
        ],
        HookType.STORY: [
            "Before I found {product}, I was drowning in {task}",
            "My boss asked how I finished so fast...",
            "I almost gave up on {goal}. Then I tried this.",
            "The moment I realized I was doing {task} wrong",
        ],
    }

    # Finance Hooks (Compliant - NO income claims)
    FINANCE_HOOKS = {
        HookType.EDUCATIONAL: [
            "3 things your bank doesn't want you to know",
            "I finally understood investing when...",
            "The question most beginners are afraid to ask",
            "Here's what the fine print actually means",
            "Why I switched from {traditional} to {modern}",
            "What I wish I knew before opening my first account",
            "The investing mistake I made at 25",
        ],
        HookType.STORY: [
            "My parents never taught me about money",
            "I used to think investing was only for...",
            "The money mistake I made at 25",
            "What I learned after reading 50 finance books",
            "I was scared to start investing. Here's what helped.",
        ],
        HookType.PROBLEM: [
            "Your savings account is losing money to inflation",
            "Confused by all the investing options?",
            "Paying $12/month in banking fees?",
            "Trading apps weren't built for beginners",
            "Retirement feels impossible to plan",
        ],
        HookType.EDUCATIONAL: [
            "How I organize my finances in 10 min/week",
            "The app that actually made budgeting simple",
            "Finally, an investing platform that makes sense",
            "Understanding {concept} in plain English",
        ],
    }

    # Crypto Hooks (Compliant - NO price predictions)
    CRYPTO_HOOKS = {
        HookType.EDUCATIONAL: [
            "Crypto explained like you're 10",
            "What is blockchain, actually?",
            "The beginner's guide to not getting scammed",
            "How to research before you invest",
            "Understanding crypto wallets in 60 seconds",
            "The difference between coins and tokens",
        ],
        HookType.STORY: [
            "I thought crypto was a scam. I was half right.",
            "My first crypto mistake cost me. Here's what I learned.",
            "Why I finally decided to learn about crypto",
            "From skeptic to holder: My crypto journey",
        ],
        HookType.PROBLEM: [
            "Lost access to your crypto wallet?",
            "Exchange fees eating your portfolio?",
            "Confused about crypto security?",
            "Don't know where to start with crypto?",
            "Scared of sending crypto to the wrong address?",
        ],
        HookType.EDUCATIONAL: [
            "What this week's crypto news means for you",
            "The regulation update everyone's talking about",
            "Why institutions are paying attention now",
            "How to keep your crypto safe",
            "The security features most people ignore",
            "Don't make this common beginner mistake",
        ],
    }

    @classmethod
    def get_hooks(
        cls,
        vertical: ProgramVertical,
        hook_type: HookType = None,
        count: int = 5
    ) -> List[str]:
        """
        Get hooks for a specific vertical and type.

        Args:
            vertical: Program vertical
            hook_type: Optional hook type filter
            count: Number of hooks to return

        Returns:
            List of hook templates
        """
        if vertical == ProgramVertical.SAAS:
            hooks_dict = cls.SAAS_HOOKS
        elif vertical == ProgramVertical.FINANCE:
            hooks_dict = cls.FINANCE_HOOKS
        elif vertical == ProgramVertical.CRYPTO:
            hooks_dict = cls.CRYPTO_HOOKS
        else:
            return []

        # If specific type requested
        if hook_type:
            return hooks_dict.get(hook_type, [])[:count]

        # Otherwise return mix of all types
        all_hooks = []
        for hooks_list in hooks_dict.values():
            all_hooks.extend(hooks_list)

        return all_hooks[:count]


def get_hooks(vertical: ProgramVertical, hook_type: HookType = None, count: int = 5) -> List[str]:
    """Convenience function to get hooks."""
    return HookLibrary.get_hooks(vertical, hook_type, count)
