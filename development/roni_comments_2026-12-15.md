# Comments by Roni and his AI helper on the Overleaf paper

Gathered 2026-12-15 from Overleaf `main.tex` (newest Overleaf commit 59b9b6e). Line numbers are those of the Overleaf copy. Each item quotes the text just before the comment.

## Abstract

- **Roni** (line 64): after “… frontier and six open-weight, with and without the tools on five tasks over 20 PDDL domains: domain checking,”
  > what is domain checking?

- **Roni** (line 64): after “…ation, plan generation, and plan simulation, which asks for the sequence of states that a plan passes through.”
  > previous sentence hard to parse. Rephrase.

- **Roni** (line 71): after “…ng grading, 15–40\% remain incorrect. A trial with tools also uses more tokens on every one of the five tasks.”
  > The abstract lists the results, but does not provide a high-level description of what did we learn. Lift up from the details (how many each solved for each problem) and instead write what did we learn? what are the general trends and answer to our research questions? That is, does tool help or not? why do they help here and not there?


## Introduction

- **Roni** (line 77): after “…The planning community has built reliable software for”
  > planning? not sure because next you talk about other tasks. Need to better connect

- **Roni** (line 78): after “… and a problem \citep{howey2004val}, and simulators compute the sequence of states that a plan passes through.”
  > any reference for the simulator (like the planner and VAL)? i.e., a citation for a plan simulation tool? I'm not sure there is one, but if there is, then it is better

- **Roni** (line 81): after “…etter, at a high cost in generated tokens \citep{valmeekam2025o1tmlr, correa2025frontier}.  A natural response”
  > response to what? by whom? not sure what you mean here

- **Roni** (line 81): after “…tokens \citep{valmeekam2025o1tmlr, correa2025frontier}.  A natural response  is to give the model”
  > you mean the LLM?

- **Roni** (line 81): after “…n here} is to give the model  these PDDL planning tools, so that it can hand them the parts of a planning task”
  > some confusion here about what you mean by "a planning task". Intuitively, this means solving the planning problem. I think we mean here something else.

- **Roni** (line 83): after “…Having a correct tool”
  > who is having? which tool?

- **Roni** (line 83): after “…Having a correct tool  does not by itself make the answer”
  > answer to which question. This sentence needs to be rephrased.

- **Roni** (line 83): after “…eives correct. People increasingly reach planners and validators through general-purpose assistants and agents”
  > I'm not sure this is true

- **AI helper** (line 83): after “…rs and validators through general-purpose assistants and agents, where no fixed pipeline decides what happens.”
  > A sweeping, uncited claim that people ``increasingly'' do something, used as motivation with no evidence or specifics behind it.

- **Roni** (line 83): after “…nd what to do with its result. Most prior work that combines LLMs with planners fixes the call inside the flow”
  > 1. Cite these prior work. 2. The phrase "fixes the call inside the flow" does not mean anything to me

- **Roni** (line 83): after “…w. The model writes a formal description of the task”
  > when does this occur? I don't understand the flow here

- **Roni** (line 83): after “…ing to me}. The model writes a formal description of the task, and a planner or a solver is always”
  > always?

- **Roni** (line 83): after “… a planner or a solver is always  run on it \citep{liu2023llmp, guan2023world, hao2025llmfp}. In those systems”
  > which system?

- **Roni** (line 83): after “…those systems  the decision to call, and the step from the tool's result to the final answer, are not measured”
  > not clear: why would the system measure it?

- **Roni** (line 85): after “…Our main benchmark, with five tasks over 20 PDDL domains, has a clear reference point”
  > what does it mean "a clear reference point"?

- **Roni** (line 85): after “…ht tool on the given PDDL and returns its result in the format of the answer would answer every item correctly”
  > what is an "item" here?

- **Roni** (line 85): after “… would answer every item correctly, because the planner solves all 100 of its planning problems within seconds”
  > missing context here: where did these 100 problems come from? unpack what is going on

- **Roni** (line 85): after “…n seconds, and the validator and the simulator define the answer key”
  > what is "the answer key"?

- **Roni** (line 87): after “…We ask three research questions. RQ1 (benefit): does giving a model”
  > Suggestion: instead of model use LLM or some other term, as the term model has many meanings in AI in general and planning in particular.

- **Roni** (line 87): after “…ing tools improve the answers it delivers? RQ2 (choice): when the tools are available, does the model call one”
  > when needed?

- **Roni** (line 87): after “…answer? Figure~\ref{fig:schematic} places the three questions on the path from a question to the final answer.”
  > Last sentence does not say much and is fuzzy. Overall it's a very simple set of RQs, no need to wrap around it stuff.

- **Roni** (line 89): after “…Each of ten models”
  > which 10 models are you talking about? I don't mean you should list there here, but you have not mentioned having 10 models in the introduction so far

- **Roni** (line 89): after “…st there here, but you have not mentioned having 10 models in the introduction so far} answers the same trials”
  > what does it mean to "answer a trial"?

- **Roni** (line 89): after “…but you have not mentioned having 10 models in the introduction so far} answers the same trials  on five tasks”
  > which five tasks? consider defining this set of task above with some identifier

- **Roni** (line 89): after “…s  on five tasks  in two arms”
  > the term "arm" is not common in the planning literature.

- **Roni** (line 91): after “…mini~3.1 Pro, Claude Haiku~5.5 and Claude Sonnet~5.5, which we call GPT, Gemini, Haiku and Sonnet from here on”
  > this sentence comes out of context.

- **Roni** (line 93): after “…6 International Planning Competition (IPC 2026) \citep{bonassi2026ipc} the instances are harder. In every case”
  > what is a "case" here? try to use a constant terminology

- **Roni** (line 94): after “…are harder. In every case    we grade the final answer that the model delivers, in the same way”
  > what do you mean by "in the same way"?

- **Roni** (line 94): after “…tant terminology}  we grade the final answer that the model delivers, in the same way  with and without tools.”
  > I thought we already said this in the introduction, no? (not sure)

- **Roni** (line 96): after “…We find the following. For RQ1, the tools help most on the three checking tasks”
  > what are the three checking tasks?

- **Roni** (line 96): after “…e tools help most on the three checking tasks, and they add little where a model is already right without them”
  > this does not say much. You're saying "tools help, except in models when they are not needed"

- **Roni** (line 96): after “…t them , as the frontier models mostly are on these problems”
  > problems or tasks?

- **Roni** (line 96): after “…g and plan validation, a model that calls the validator and then answers almost always gives the right verdict”
  > True, but why relevant here?

- **Roni** (line 96): after “…thout tools, and the tools add nothing, while two of the five Qwen models gain 13.0 and 16.7 percentage points”
  > what is a percentage point here? coverage? something else?

- **Roni** (line 97): after “…iku leave room for a gain, and still no gain is established for any of the three frontier models tested there.”
  > "leave room for a gain", "still no gain is established" are fuzzy terms that are AI-sounding

- **Roni** (line 98): after “…On plan simulation the tools do not help any model.”
  > even for very long traces, and even for the waeker models?

- **Roni** (line 99): after “…rect tool result depends on how long the result is. A verdict is almost always delivered and a plan usually is”
  > incoherent sentence

- **Roni** (line 99): after “…g the result is. A verdict is almost always delivered and a plan usually is. A sequence of states often is not”
  > is not what?

- **Roni** (line 99): after “…lan usually is. A sequence of states often is not. One model, Nemotron-3-Nano-30B, differs from the other nine”
  > "in"?

- **Roni** (line 99): after “…n is not. One model, Nemotron-3-Nano-30B, differs from the other nine  throughout, and we report it separately”
  > why? what is interesting about this model?

- **Roni** (line 99): after “…?} throughout, and we report it separately. The tools also have a cost in tokens. For the nine models, a trial”
  > need a fixed terminology: trial? experiment? arm? instance?

- **Roni** (line 99): after “…e nine models, a trial  with tools uses 1.97 to 9.65 times the tokens of a trial without them.”
  > wait, so using tools cost more tokens?! counter-intuitive, I expected using the deterministic tools will decrease token consumption. Can you explain this?


## Background and Related Work

- **Roni** (line 112): after “…{scala2016enhsp}. Our validator and simulator are built on the Unified Planning library \citep{micheli2025up}.”
  > Need some text here on how LLM works in high level, and what are tools. The readers are ICAPS crowd, so they know PDDL, but not necessarily what are tools

- **Roni** (line 113): after “… but not necessarily what are tools} Without tools, LLMs have been unreliable as planners and as plan checkers”
  > need to cite such claims

- **Roni** (line 113): after “…almeekam2023planbench}. They also fail to verify their own plans reliably \citep{stechly2025selfverification},”
  > break here to a new sentence

- **Roni** (line 113): after “… that an LLM should be paired with external verifiers \citep{kambhampati2024llmmodulo}. Recent frontier models”
  > such as...

- **Roni** (line 113): after “…west models rival state-of-the-art planners on standard benchmark domains \citep{correa2025frontier}. The gain”
  > what is "the gain"?

- **Roni** (line 113): after “…m2025o1tmlr, correa2025frontier}, and agent evaluations now report cost beside accuracy \citep{kapoor2026hal}.”
  > the previous sentence is phrased in an unnatural and hard to parse way. Rephrase

- **Roni** (line 115): after “…r a solver computes the plan \citep{liu2023llmp, guan2023world, huang2025limit, hao2025llmfp}. La~Malfa et al.”
  > tip: use cite commands instead of hard-coding the name

- **Roni** (line 115): after “…ite PDDL domains \citep{oswald2024domaingen}. G\"obel et al. give an agent a step-wise PDDL simulator over MCP”
  > what is MCP? I know, but the reader may not

- **Roni** (line 115): after “…ator over MCP and compare them with and without these tools on the same five tasks \citep{benyamin2025copilot}”
  > Not sure it makes sense to cite our work before it was published. This also hinders anonymity, so do not cite this one.

- **Roni** (line 115): after “…as published. This also hinders anonymity, so do not cite this one.}. There a trial with tools counts as right”
  > "count as right"?

- **Roni** (line 115): after “…ge, none of these studies reports how often a correct tool result fails to reach the final answer. Planetarium”
  > what is planetarium ? a tool? a system? a benchmark?

- **Roni** (line 115): after “…l describe the wrong problem \citep{zuo2025planetarium}, which is one reason why we grade the delivered answer”
  > last part of the sentence fuzzy --- "on reason why... answer"

- **Roni** (line 117): after “…Work on tool”
  > what kind of "work" are you refering to ?

- **Roni** (line 117): after “…call itself is scored. In our tasks a sound tool is always relevant and the model can still answer without it.”
  > Last two sentences make no sense to me

- **Roni** (line 120): after “…measures the three steps of Figure~\ref{fig:schematic} separately, each on the answer that the model delivers.”
  > Last sentence fuzzy and ambiguous. Also, the figure does not mention RQ1.

- **Roni** (line 121): after “…s not mention RQ1. } The literature on the last step, from a correct tool result to the final answer, is thin,”
  > this phrasing is somewhat AI-sounding. Also, didn't you discuss above this in the related work?

- **Roni** (line 121): after “…t no constraint on the decoder, because format restrictions can lower a model's reasoning \citep{tam2024speak}”
  > last sentence fuzzy and not clear to me


## Experimental Setup

- **Roni** (line 124): after “…\section{Experimental Setup}”
  > Try to not have a section and a subsection without some text between them.


## Tasks and Test Items

- **AI helper** (line 135): after “… 2026 \citep{bonassi2026ipc}, which has 13 sets of 20 instances, 260 in all. The planner shows the difference.”
  > A compressed sentence that leaves the reader to infer its point (the planner solves only 99 of 260 instances, so these are harder).


## Models

- **AI helper** (line 141): after “…are reached through one API route, a unified API server that routes requests, and they answer the same trials.”
  > Circular padding (a ``route'' that ``routes requests'') that says nothing concrete about the setup.


## Grading and Statistics

- **Roni** (line 150): after “…{Grading and Statistics} The analysis asks one question for each model and task: is the share of right answers”
  > "share of right answers" sounds awkward. Same for an analysis that "asks one questions". Instead, say more directly something like "We measure the performance of each setting by the ratio of ...."


## RQ1: Do the Tools Help?

- **AI helper** (line 183): after “…cksworld instances and on 1.2--4.8\% of the Mystery Blocksworld instances. The large gains follow the calling.”
  > A compressed, unidiomatic summary sentence that leaves the reader to infer its meaning (the models that call the planner are the ones that gain).

- **AI helper** (line 187): after “…On plan simulation, no model has the tools ahead.”
  > The unidiomatic phrase ``has the tools ahead'' reads as an awkward paraphrase of ``does better with tools''.


## RQ2: Does the Model Choose the Right Tool?

- **Roni** (line 219): after “… is offered all seven tools, and each task has one tool that fits it. We ask two questions and keep them apart”
  > sentence that says nothing, sounds AI

- **Roni** (line 219): after “…hem apart. The first is how often a model calls a tool at all. The second is which tool it calls when it does.”
  > I think the question is not which tool, but rather does it choose the correct tool

- **Roni** (line 219): after “…t calls when it does.  Table~\ref{tab:calls} gives the share of trials”
  > general comment: "share of trials" is a less common term. The ratio of instances or the ratio of trials, are more common.

- **Roni** (line 219): after “… state the findings for nine models. The tenth, Nemotron-3-Nano-30B, is reported in its own passage under RQ1.”
  > why?

- **Roni** (line 221)
  > Start with somethign like: "Table X or Fig. Y show the results of our experiments. Then explain what we see. Then say the geneal tren, which is in this case that "When a model calls a tool"


## RQ3: Does the Model Use the Tool's Output?

- **Roni** (line 243): after “…tion{RQ3: Does the Model Use the Tool's Output?} \label{sec:rq3} A right tool result is not yet a right answer”
  > weird structure for a sentence. Rephrase

- **AI helper** (line 244): after “… for a verdict, larger for a plan and largest for a sequence of states. We state the findings for nine models.”
  > A templated caveat repeated almost word for word from the opening of RQ2.

- **AI helper** (line 251): after “…he frontier models run without that window and still lose sequences, so the window is one cause among several.”
  > A generic hedge (``one cause among several'') that does not name the other causes.

- **AI helper** (line 257): after “…A sequence is therefore lost when it is written out.”
  > A conclusion-sounding sentence that is vague about what ``lost when it is written out'' means.


## Token Consumption

- **AI helper** (line 299): after “…aiku's differences are $-4.17$ and $-8.33$, with adjusted $p$ of $0.253$ and $0.053$. The rows are not ranked.”
  > A boilerplate disclaimer repeated from the caption of the RQ1 figure and from the Models subsection.


## Discussion

- **Roni** (line 308): after “…For the design of tools, the correctness of a tool is necessary and it is not enough.”
  > Not clear what the last sentence tries to say. Very fuzzy.


## Conclusion

- **Roni** (line 322): after “…r problems, on which a planner can fail and the comparison with the model changes, as it begins to on IPC 2026”
  > I don't understand this sentence. Test what on larger problems? which task? what does it mean that "the comparison with the model changes"? what "begins to on IPC 2026''

