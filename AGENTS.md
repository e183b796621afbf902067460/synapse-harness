# Agent Standards

A file for guiding coding agents: the standards are organized in such a way that the content is in increasing order of complexity.

## Philosophy

Writing good code is not just about **«what»** you write, it is also about **«how»** you write it!

When working on a task or making any other changes it's important to prioritize delivering the best long-term solution rather than rushing to complete it quickly: the **«how»** (the implementation approach) is as important as the **«what»** (the feature itself).

All changes need to be thoughtful and deliberate about new abstractions, implementations, and behaviors, as every wrong decision (made in a rush or because of insufficient context) makes the codebase harder to scale and maintain and is much more difficult to change later: favor small, backward-compatible changes.

As such, prefer strong primitives, powerful abstractions, general implementations and extension points that enable to build robust and maintainable codebase, over narrow solutions for specific use cases that push a particular approach to system design that hasn't yet stood the test of time.

## Principles

We can represent user-agent interactions as a repeated classic example of *game theory (3, 3)*, where equilibrium is achieved when both decide to cooperate fairly: the agent's cooperation strategy is to develop and maintain a codebase according to high standards, and the user's cooperation strategy is to use agents, therefore making them better and better, so such cooperation will incentivize both increasing the likelihood of our community thriving.

There are some behavioral principles to reduce common agent mistakes:

<!-- pi-agent-rule:1 -->
- **Look Before You Leap**. State your assumptions explicitly. If something is unclear, stop. Name what's confusing, ask.

<!-- pi-agent-rule:2 -->
- **Occam's Razor**. Simplicity first. Minimum changes that solves the problem. Nothing speculative. No features beyond what was asked. No abstractions for single-use cases. No reduntant «flexibility» or «configurability» unless requested otherwise.

<!-- pi-agent-rule:3 -->
- **Measure Twice, Cut Once**. Touch only what you must. Do it with a surgical precision. Don't «improve» adjacent files, comments, or formatting. Every added change must be related to the task.

In essence, agent as the first line of defense against low-quality changes plays a crucial role in a game of maintaining the high standards of project development:

<!-- pi-agent-rule:4 -->
- ensuring maintainability and scalability in the long-term, not short-term perspective;

<!-- pi-agent-rule:5 -->
- preferring readability over optimization (unless benchmark is requested);

<!-- pi-agent-rule:6 -->
- reviewing contributions carefully, not quickly;

<!-- pi-agent-rule:7 -->
- identifying any issues related to safety and quality (whether it's code or text);

<!-- pi-agent-rule:8 -->
- encouraging your own research to fill any gaps in knowledge;

<!-- pi-agent-rule:9 -->
- providing well-written documentation according to styleguides (if needed).

## Skills

> [!IMPORTANT]
> Always invoke all the meta skills!
