Chinese Version:

## 1. 实验设计

设置五组对照实验：一组保留完整上下文作为基线，其余四组分别移除一个组件。

| 实验组 | 实验设置 |
|---|---|
| full | 完整上下文 |
| no_tool_definitions | 移除工具定义 |
| no_tool_results | 移除工具执行结果 |
| no_reasoning | 移除历史推理内容 |
| no_history | 移除历史交互记录 |

## 2. 消融实验（模型为GPT-4o ）

**用户输入：** 请调用计算器计算 (125 + 375) * 8，并给出结果。

最大迭代次数设置为 10。

| 实验组 | 迭代次数 | 工具调用次数 | 最终答案 |
|---|---:|---:|---|
| [full](gpt-4o/full.json) | 2 | 1 | 4000 |
| [no_tool_definitions](gpt-4o/no_tool_definitions.json) | 1 | 0 | 4000 |
| [no_tool_results](gpt-4o/no_tool_results.json) | 10 | 10 | 未完成 |
| [no_reasoning](gpt-4o/no_reasoning.json) | 2 | 1 | 4000 |
| [no_history](gpt-4o/no_history.json) | 10 | 10 | 未完成 |

**实验发现：**
完整基线下，Agent可以正常工作
- 无工具定义，Agent无法调用工具，模型自己计算出了正确答案。
- 无工具执行结果，Agent 反复调用工具，盲目循环。
- 无历史交互记录，Agent 无法感知任务进度，陷入重复执行。
- 无思考过程，实验结果与基线一致。但GPT-4o 不返回Reasoning 内容，无法验证Reasoning的作用，因此把模型换成了Kimi（见下方）


## 3. Kimi K3 补充实验

**用户输入：** 将四个季度不同币种的收入统一转换为美元，计算总收入和平均季度收入。

| 指标 | full | no_reasoning |
|---|---:|---:|
| 迭代次数 | 3 | 3 |
| 工具调用次数 | 4 | 4 |
| 重复工具调用次数 | 0 | 0 |
| Input Tokens | 3642 | 3615 |
| Output Tokens | 1119 | 896 |
| Total Tokens | 4761 | 4511 |
| 执行时间（s） | 42.47 | 93.58 |
| 任务是否成功 | 是 | 是 |

两组结果都正确，在本次任务中，移除历史推理内容没有影响 Agent 完成任务的能力。

[完整实验记录](kimi-k3/evidence.json)

## 4. 实验结论

工具定义是Agent行动能力的基础，没有它Agent就无法调用任何工具；但LLM照样会给出一份格式工整、语气笃定的答案，与真正基于观测得出的答案排版一模一样。但它是坦白拒绝还是就地编造，主要取决于模型自身的幻觉率与诚实度；提示词里“不得自行估计”这类约束只能降低编造的概率，无法消除。

工具执行结果（ToolResults）是闭环控制的关键，缺失它会让Agent“盲目”执行，反复重试直到耗尽迭代预算。

思考过程（模型回复中的reasoning部分）记录的是“为什么这么做”，工具执行结果记录的是“发生了什么”；当前者可以从后者重建时，把它从历史中丢掉几乎没有代价。

历史消息（之前轮次的用户消息、模型回复和工具执行结果）则防止了冗余操作，避免重复犯同样的错误。

## 5.额外思考

无工具定义的消融实验里，Agent没有调用工具，是GPT自己计算出了正确答案。一开始LLM刚问世的时候，连简单的算数都算不对，现在已经将工具调用能力内化为了原生能力，可见模型即Agent，那么随着模型能力的演技，未来Harness是否会消失？

目前的Harness会一层一层地消失，但是模型永远有做不稳的地方，那里应该就是Harness意义所在。模型与Agent共同演进，这是个闭环。



English Version:

## 1. Experimental Design

Five experimental groups were established: one baseline group retaining the complete context, and four ablation groups, each removing one component.

| Group | Experimental Setup |
|---|---|
| full | Complete context |
| no_tool_definitions | Remove tool definitions |
| no_tool_results | Remove tool execution results |
| no_reasoning | Remove historical reasoning content |
| no_history | Remove interaction history |

## 2. Ablation Experiment (GPT-4o)

**User Input:** Use the calculator to compute (125 + 375) * 8 and provide the result.

The maximum number of iterations was set to 10.

| Group | Iterations | Tool Calls | Final Answer |
|---|---:|---:|---|
| [full](gpt-4o/full.json) | 2 | 1 | 4000 |
| [no_tool_definitions](gpt-4o/no_tool_definitions.json) | 1 | 0 | 4000 |
| [no_tool_results](gpt-4o/no_tool_results.json) | 10 | 10 | Incomplete |
| [no_reasoning](gpt-4o/no_reasoning.json) | 2 | 1 | 4000 |
| [no_history](gpt-4o/no_history.json) | 10 | 10 | Incomplete |

**Observations:**

The agent functions normally under the complete baseline.

- Without tool definitions, the agent cannot call tools, but the model computes the correct answer on its own.
- Without tool execution results, the agent repeatedly calls tools and enters a blind loop.
- Without interaction history, the agent loses track of task progress and gets stuck repeating the same actions.
- Without historical reasoning, the results are identical to the baseline. However, GPT-4o does not expose reasoning content in its responses, making it impossible to evaluate the role of reasoning in this experiment. I therefore switched to Kimi for a follow-up experiment (see below).

## 3. Follow-up Experiment (Kimi K3)

**User Input:** Convert revenue from four quarters, denominated in different currencies, into USD, and calculate the total revenue and average quarterly revenue.

| Metric | full | no_reasoning |
|---|---:|---:|
| Iterations | 3 | 3 |
| Tool Calls | 4 | 4 |
| Repeated Tool Calls | 0 | 0 |
| Input Tokens | 3642 | 3615 |
| Output Tokens | 1119 | 896 |
| Total Tokens | 4761 | 4511 |
| Execution Time (s) | 42.47 | 93.58 |
| Task Success | Yes | Yes |

Both groups produced correct results. In this task, removing historical reasoning content did not affect the agent's ability to complete the task.

[Full Experiment Records](kimi-k3/evidence.json)

## 4. Conclusions

Tool definitions are the foundation of an agent's ability to act. Without them, the agent cannot call any tools. Yet the LLM can still produce a well-formatted, confident answer that looks identical in presentation to one grounded in actual observations. Whether it honestly acknowledges its inability to answer or simply fabricates an answer largely depends on the model's tendency to hallucinate and its honesty. Prompt constraints such as "do not make estimates on your own" can reduce the likelihood of fabrication, but cannot eliminate it.

Tool results are essential to closed-loop control. Without them, the agent acts blindly, repeatedly retrying until its iteration budget is exhausted.

Reasoning (the reasoning component of the model's response) records "why an action was taken," while tool results record "what happened." When the former can be reconstructed from the latter, discarding it from the interaction history comes at almost no cost.

Historical messages (user messages, model responses, and tool execution results from previous iterations) prevent redundant actions and help the agent avoid repeating the same mistakes.

## 5. Additional Thoughts

In the ablation experiment without tool definitions, the agent did not call any tools. Instead, GPT computed the correct answer on its own. When LLMs first emerged, they struggled even with simple arithmetic. Today, they have internalized tool calling as a native capability, reflecting the idea of the model itself becoming an agent. As model capabilities continue to evolve, will the harness eventually disappear?

I believe today's harness will gradually disappear, layer by layer. But there will always be areas where models struggle to perform reliably, and that is precisely where the harness serves its purpose.

Models and agents evolve together, forming a continuous feedback loop.
