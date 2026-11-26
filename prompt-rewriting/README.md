# Workflow vs. Agent

As models become more capable, I've been thinking about which parts of an Agent Harness are still necessary and which can be removed.

Prompt rewriting is an interesting example. Instead of passing the user's original request directly to an image generation model, a common workflow uses an additional LLM to rewrite the prompt first. But does this still help when the image generation model itself is capable enough?

I ran a small experiment to find out.

## Experimental Setup

I used the same image generation model for both approaches to isolate the effect of prompt rewriting.

- **Native:** User Prompt → GPT-Image 2
- **Workflow:** User Prompt → Kimi K3 → Rewritten Prompt → GPT-Image 2

Both approaches generate a 1024 × 1024 image. I tested two types of requests: one with specific requirements and another that is more open-ended.

## 1. Specific Requirements

**Original prompt:**

> 帮我做一张新款降噪耳机的产品海报，主打“深夜独处也清净”这句文案，风格简约高级

| Native Generation | With Prompt Rewriting |
|---|---|
| ![](images/headphone-poster_native_gptimage.png) | ![](images/headphone-poster_rewritten.png) |

The difference is quite noticeable. The rewritten prompt produces a beautiful product image, but the most important requirement — the specified slogan — is missing.

The native approach, on the other hand, produces an actual product poster with the requested Chinese text.

In this case, adding another LLM did not improve the result. Instead, the workflow appears to have lost an important part of the user's original intent.

[Experiment records](results/headphone-poster_evidence.json)

## 2. Open-ended Requirements

**Original prompt:**

> 帮我画一个 AGI 实现以后程序员的工作场景

| Native Generation | With Prompt Rewriting |
|---|---|
| ![](images/agi-programmer_native_gptimage.png) | ![](images/agi-programmer_rewritten.png) |

This comparison is more interesting.

The native approach focuses on how a programmer's responsibilities might change in the AGI era, including task delegation, decision-making, and collaboration with multiple agents.

The workflow approach produces a more cinematic interpretation of a programmer working alongside AGI.

I wouldn't necessarily say one is better than the other. Both are reasonable interpretations of an open-ended request. Prompt rewriting can help shape a particular visual direction, but it may also narrow the model's creative freedom.

[Experiment records](results/agi-programmer_evidence.json)

## What I Learned

Not every additional LLM call makes an Agent better.

Some Harness components exist simply because models were once incapable of handling certain tasks reliably. As those capabilities become native to the model, these components may become redundant or even introduce new problems.

This experiment also made me reconsider the design of my own Agent project, **inteplan**. Rather than introducing another LLM to rewrite user requests, I would prefer to preserve the original input and focus on enriching the context, providing useful tools, and enforcing reliable execution.

I think a good Harness should evolve with the model, rather than accumulate workarounds for limitations that no longer exist.
