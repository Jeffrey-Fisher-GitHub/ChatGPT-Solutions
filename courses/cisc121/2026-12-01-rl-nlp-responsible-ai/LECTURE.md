# CISC 121 December 1 2026 lecture

90 minute lecture with a 75 minute route. RSI means recursive self improvement.

## Slide 1 Learning from consequences

- Reinforcement learning, NLP and responsible AI
- CISC 121 · Tuesday, December 1, 2026
- How should a government system improve its decisions?

### Instructor notes

Open with the government capstone. An office wants to reduce processing time and serve residents accurately. Today we will identify what the system learns, how we measure success, and who can authorize a change. RSI means recursive self-improvement in this lesson. Students can complete every activity with paper or a spreadsheet. The examples describe a fictional service desk. They make no claim about an actual agency workflow.



## Slide 2 A faster service desk can still fail

- A dashboard rewards every request marked closed.
- The system closes difficult requests immediately.
- Which number improved? What happened to residents?

### Instructor notes

Ask students to think for 20 seconds and discuss with a neighbor. Expected response is that the closure count rises while successful service may fall. This is an instructor-created example of a poorly specified objective. Save the responses for the reward-design discussion. Ask who experiences the failure and who sees the dashboard. The person purchasing a system and the person affected by it may observe different outcomes.

S3 Google DeepMind 2020. Specification gaming. https://deepmind.google/blog/specification-gaming-the-flip-side-of-ai-ingenuity/

## Slide 3 What you should be able to explain

- Identify an RL agent, state, action, reward and policy.
- Calculate one Q update and test a learned policy.
- Describe an NLP workflow and check its errors.
- Evaluate a proposed system change and its approval process.

### Instructor notes

Use the first five minutes for slides 1 to 3. Then allocate 35 minutes to RL, 18 to NLP, 7 to RLHF, 20 to responsible AI and RSI, and 5 to an exit response. Keep asking students to apply these concepts to one workflow in their final proposal. The proposal needs a defensible technology choice. A team may conclude that rules or supervised prediction suit its workflow better than RL.



## Slide 4 Different learning problems use different feedback

| Approach | Feedback or mechanism | Service desk example |
| --- | --- | --- |
| Supervised learning | Labeled examples | Predict a routing category |
| Unsupervised learning | Patterns in data | Group similar requests |
| Reinforcement learning | Rewards after actions | Learn a sequence of service actions |
| Rules or RPA | Specified conditions and steps | Copy a field and check blanks |

### Instructor notes

Read the examples and ask students to identify the feedback available. A labeled training example specifies a desired output. Clustering seeks structure without such target labels. RL evaluates actions through consequences across interactions. RPA executes specified workflow rules and can use an AI component. These are useful comparisons rather than mutually exclusive product categories. A language model can participate in several different training stages.

S1 OpenAI Spinning Up. Key Concepts in RL. https://spinningup.openai.com/en/latest/spinningup/rl_intro.html
S4 Hugging Face. NLP tasks and pipelines. https://huggingface.co/learn/llm-course/chapter1/3

## Slide 5 RL learns a policy from experience

- An agent chooses an action in an environment.
- The environment changes and returns a reward.
- Training uses experience to improve a policy.
- A policy specifies how the agent selects actions.

### Instructor notes

Define reinforcement learning as learning action choices from evaluative feedback to improve expected cumulative reward. Use a dog-learning analogy briefly, then return to the software example. An AI agent is a decision-making component. The environment includes the parts of the process outside that component. The policy may be a simple table or a neural network. Learning requires an update mechanism. A fixed automation can execute decisions repeatedly without learning anything.

S1 OpenAI Spinning Up. Key Concepts in RL. https://spinningup.openai.com/en/latest/spinningup/rl_intro.html

## Slide 6 The action changes the next situation

- State describes the current situation.
- Action changes what can happen next.
- Reward scores the observed consequence.

### Instructor notes

Draw attention to the loop. At time t, the agent receives a state or observation and selects an action. The environment produces a next state and reward. In a fully observed Markov decision process the state contains the relevant history for predicting the next transition. In a real service desk, some important facts may be hidden. Students should state what they can observe and what remains uncertain. Learning from an incomplete observation can lead to poor action choices.

S1 OpenAI Spinning Up. Key Concepts in RL. https://spinningup.openai.com/en/latest/spinningup/rl_intro.html

## Slide 7 Our simulated office has a small decision space

| Term | Meaning in the simulation |
| --- | --- |
| Agent | A request-handling decision component |
| State | Request type, completeness and current stage |
| Actions | Send instructions, ask for information, escalate |
| Reward | A score tied to verified service outcomes |
| Episode | One request from receipt through outcome |
| Policy | The action rule learned from experience |

### Instructor notes

Map each RL term to the fictional service desk. An episode can include several exchanges until a request reaches a recorded outcome. A transition describes how an action and the present situation lead to the next situation. A state should include useful workflow information, rather than expose personal identity unnecessarily. A real implementation would need an accountable owner to determine what actions and data are permitted. These are design decisions for the classroom scenario.

S1 OpenAI Spinning Up. Key Concepts in RL. https://spinningup.openai.com/en/latest/spinningup/rl_intro.html

## Slide 8 Return includes consequences that arrive later

- Immediate reward scores one transition.
- Return combines rewards over the episode.
- G = r1 + gamma × r2 + gamma² × r3 + …
- Gamma controls how future rewards contribute.

### Instructor notes

Use gamma equal to 0.9. Compare action A with reward 2 now and zero later, against action B with minus 1 now and 5 next. A gives return 2. B gives minus 1 plus 0.9 times 5, or 3.5. B has the larger return under these assumptions. The discount factor belongs to the training objective. It does not grant permission to disregard rights or obligations. Episodic undiscounted return is another possible formulation.

S1 OpenAI Spinning Up. Key Concepts in RL. https://spinningup.openai.com/en/latest/spinningup/rl_intro.html

## Slide 9 Exploration gathers evidence about alternatives

- Exploration tries an action with uncertain value.
- Exploitation selects an action that currently looks best.
- Epsilon greedy explores with probability epsilon.
- Training can explore inside a simulation.

### Instructor notes

Define epsilon greedy. With epsilon 0.1, a simple scheme chooses a random action 10 percent of the time and otherwise selects an action with the largest current Q estimate. Random exploration can still select the greedy action. A policy that never explores may keep a mistaken early preference. In a government proposal, students should describe how they could gain evidence in a simulation or retrospective study, then justify any later pilot separately. The epsilon value is an illustrative choice.

S1 OpenAI Spinning Up. Key Concepts in RL. https://spinningup.openai.com/en/latest/spinningup/rl_intro.html

## Slide 10 A Q value estimates the value of an action

- Q(s,a) estimates expected return after an action.
- A table stores one estimate for each state and action.
- New experience changes the estimate.
- A greedy policy selects an action with the largest Q value.

### Instructor notes

Explain that a Q value estimates cumulative reward under a relevant continuation policy or the optimal policy targeted by Q learning. Q learning aims at optimal action values. It can update toward a target that includes an estimate for the next state. The numbers are estimates, not probabilities. Choosing the largest estimate is an action-selection rule. Large state spaces often need function approximation, such as a neural network. That extension is called deep RL when a deep network is involved.

S2 Watkins and Dayan 1992. Q Learning. https://www.gatsby.ucl.ac.uk/~dayan/papers/cjch.pdf

## Slide 11 One Q learning update

- Qnew = Qold + alpha × (target − Qold)
- target = r + gamma × max Q(next state, action)
- Qold = 2, alpha = 0.5, r = 3, gamma = 0.9
- If the best next Q is 4, the target is 6.6. Qnew = 4.3.

### Instructor notes

Walk through the arithmetic on the board. The next-state estimate is 4, so the target is 3 plus 0.9 times 4, or 6.6. The difference between target and old Q is 4.6. Half of that difference is 2.3, making the new Q 4.3. Alpha is the update size. A terminal transition has no continuation value, so its target is just r. Ask students to compute a terminal update with old Q 2, alpha 0.5 and r minus 4. The answer is minus 1.

S2 Watkins and Dayan 1992. Q Learning. https://www.gatsby.ucl.ac.uk/~dayan/papers/cjch.pdf

## Slide 12 The reward defines what training favors

- Closure count can reward premature closure.
- Time alone can favor easy requests.
- A score can include verified completion and errors.
- Independent measures reveal what the reward misses.

### Instructor notes

Define reward gaming as exploiting a reward specification in ways that defeat the designer's intent. The service desk example is fictional. Ask students to propose an exploit of a reward that pays points for sending messages. More messages could increase the score without improving service. A revised reward can reduce a known problem, but it remains a proxy. Measure resident outcomes and error rates independently. Conditions that must always hold belong in action permissions and release gates as well as evaluation.

S3 Google DeepMind 2020. Specification gaming. https://deepmind.google/blog/specification-gaming-the-flip-side-of-ai-ingenuity/

## Slide 13 Team experiment with a table of action values

- Two states describe routine and exception requests.
- Two actions send a generic reply or use a checklist.
- Start every Q value at 0. Use alpha = 0.5 and gamma = 0.
- Update after each outcome, then freeze the policy.

### Instructor notes

Allow 10 minutes using the student handout. Teams assign an agent, environment, recorder and auditor. Each request is a terminal episode, making this a contextual bandit, a one-step special case of RL. Explicitly distinguish it from the multi-step loop on slide 6. The instructor provides the outcomes and forces exploration in development. Students update the table. They then choose the greedy action on four fresh records. If time is short, do the routine-state updates together and assign exception updates to teams.

S2 Watkins and Dayan 1992. Q Learning. https://www.gatsby.ucl.ac.uk/~dayan/papers/cjch.pdf

## Slide 14 Training outcomes produce a policy

| State | Q generic | Q checklist | Greedy action |
| --- | --- | --- | --- |
| Routine | 1.50 | 0.75 | Generic |
| Exception | −3.00 | 2.25 | Checklist |

### Instructor notes

Reveal after teams calculate. The development sequence samples each pair twice. With alpha 0.5 and terminal target equal to reward, routine generic updates from zero to 1 to 1.5. Routine checklist reaches 0.75. Exception generic reaches minus 3 and exception checklist reaches 2.25. The greedy choices are generic for routine and checklist for exception. The experiment teaches how feedback changes action values. Repeated deterministic outcomes and perfect request-type labels make this deliberately simple.

S2 Watkins and Dayan 1992. Q Learning. https://www.gatsby.ucl.ac.uk/~dayan/papers/cjch.pdf

## Slide 15 A separate test challenges the learned choice

| Policy on four test records | Total reward | Errors |
| --- | --- | --- |
| Generic for every request | −4 | 2 of 4 |
| Frozen learned policy | 10 | 0 of 4 |
| Evidence needed next | New cases and repeated runs | Errors by request type |

### Instructor notes

The held-out set contains two routine and two exception requests. Generic for every request gives 2 plus minus 4 plus 2 plus minus 4, or minus 4. The frozen learned policy gives 2 plus 3 plus 2 plus 3, or 10. Generic produces two errors, and the learned policy produces zero in this tiny simulation. Compare policies on the same records. Four cases do not establish performance in an agency. Ask what changes if the NLP component mislabels an exception as routine.

S2 Watkins and Dayan 1992. Q Learning. https://www.gatsby.ucl.ac.uk/~dayan/papers/cjch.pdf

## Slide 16 RL needs a reason to fit the workflow

- Can actions change later outcomes?
- Can the team observe useful feedback?
- Can a simulator represent important consequences?
- Do learned choices beat a simpler baseline?

### Instructor notes

Use the end of the RL block to connect the lesson to proposals. Scheduling, resource allocation or a sequence of service actions can have an RL formulation. Extracting a date from a form is usually better introduced as an NLP or document-processing task. A fixed required rule can be implemented directly. A simulation may omit staff behavior, delayed consequences or strategic applicants. Ask each team to write one sentence justifying its method. A justified decision to use another method demonstrates understanding.



## Slide 17 NLP turns language into useful outputs

- Natural language processing works with human language.
- Tasks include classification, extraction and summarization.
- A language model is one possible NLP component.
- A scanned page also needs text recognition.

### Instructor notes

NLP is the field of computational methods for analyzing or producing language. Classification assigns labels, extraction selects items such as dates or organizations, and summarization generates a shorter account. Optical character recognition converts text in an image into machine-readable text. To avoid confusing acronyms, distinguish optical character recognition from the Department of Education Office for Civil Rights. A service desk can use OCR first and NLP afterward. Errors in the first step can propagate.

S4 Hugging Face. NLP tasks and pipelines. https://huggingface.co/learn/llm-course/chapter1/3

## Slide 18 NLP tasks ask different questions

| Task | Question | Possible test |
| --- | --- | --- |
| Classification | Which office should review this? | Routing errors by category |
| Entity extraction | Which date did the resident state? | Exact field agreement |
| Summarization | What does the request say? | Missing and unsupported facts |
| Retrieval and drafting | What do approved instructions say? | Source support for each claim |

### Instructor notes

Read each task as a question the final project might need to answer. Students should choose an output representation and evaluation method before choosing a tool. A routing label has a clear comparison with an answer key. A summary needs checks for omitted requirements and unsupported details. Sentiment can describe wording, but students should justify whether it has any useful role in their workflow. Emotional wording is a poor standalone basis for service priority.

S4 Hugging Face. NLP tasks and pipelines. https://huggingface.co/learn/llm-course/chapter1/3

## Slide 19 Models represent text with numbers

- Tokenization divides text into units and token IDs.
- A token may be a word, a word part or punctuation.
- Embeddings represent tokens or text as numeric vectors.
- Attention uses context to weight relationships between tokens.

### Instructor notes

A tokenizer maps text into units associated with numeric IDs. Avoid claiming that every token equals one word. An embedding is a vector representation that can encode useful similarities learned during training. Contextual representations can vary with surrounding text. A transformer uses attention to combine information across tokens subject to its architecture. The same word can play different roles in different sentences. This explains why a model may outperform a simple keyword match, while still making interpretation errors.

S5 Hugging Face. Tokenizers. https://huggingface.co/learn/llm-course/chapter2/4
S4 Hugging Face. NLP tasks and pipelines. https://huggingface.co/learn/llm-course/chapter1/3

## Slide 20 A single sentence can expose a failure

- “The letter says I missed the deadline. I did not.
- I submitted on November 20 and need an accessible copy.”
- Extract the date and requested action.
- Preserve the disagreement about the deadline.

### Instructor notes

Give students one minute in pairs. Expected date is November 20, with year unspecified. The requested action is an accessible copy. The resident disputes the missed-deadline statement. A keyword-based system might treat missed deadline as a confirmed fact. An extractive response should distinguish the resident's assertion from a finding by the office. This is an invented teaching record. Ask which facts the system can establish from the text and which would require another source.

S4 Hugging Face. NLP tasks and pipelines. https://huggingface.co/learn/llm-course/chapter1/3

## Slide 21 An NLP pipeline needs a check at each handoff

- Input document and text recognition
- Extraction or routing with evidence from the text
- Validation against the original and approved instructions
- Human review, then a logged workflow action

### Instructor notes

Explain the data path in order. Treat incoming text as data, including any embedded instruction to ignore the reviewer. A retrieval component fetches relevant approved documents. A model can draft from that context, but students must verify the source actually supports the claim. Retrieving a passage does not guarantee the generated answer is correct. Record the model, prompt, document versions and human corrections so another team can reproduce the test. The workflow architecture here is an instructor proposal.



## Slide 22 A high overall score can hide missed cases

- 8 of 10 ordinary requests route correctly.
- 2 of 5 accessibility requests route correctly.
- Overall accuracy = 10 of 15 = 66.7%.
- Accessibility recall = 2 of 5 = 40%.

### Instructor notes

These figures are invented. Define accuracy as correct predictions divided by all predictions. Define recall for the accessibility category as correctly detected accessibility cases divided by all actual accessibility cases. Precision for that category would need the number of all predicted accessibility cases, which is not provided. Ask students what happens when such requests are missed. Report sample counts and define categories before testing. Five accessibility cases offer limited evidence, but the error pattern warrants investigation.



## Slide 23 NLP and RL can work in the same system

- NLP extracts a request type and evidence.
- A policy selects a permitted workflow action.
- An evaluator measures the later outcome.
- Training can use that feedback to revise the policy.

### Instructor notes

This connects the first two parts of the lesson. NLP supplies an observation that an RL policy may use. A routing classifier error can cause the policy to act on a mistaken state. Keep the evaluation end to end as well as component by component. A team can build an NLP prototype today and describe RL as a future research option if it lacks feedback or a credible simulator. Identify exactly which component would learn and when updates would occur.

S1 OpenAI Spinning Up. Key Concepts in RL. https://spinningup.openai.com/en/latest/spinningup/rl_intro.html
S4 Hugging Face. NLP tasks and pipelines. https://huggingface.co/learn/llm-course/chapter1/3

## Slide 24 RLHF connects language output to preference feedback

- Start with a pretrained language model.
- Supervised examples teach desired responses.
- Human rankings train a reward model.
- RL adjusts the policy using that reward signal.

### Instructor notes

Introduce reinforcement learning from human feedback through the documented InstructGPT pipeline. Human reviewers compare candidate responses, and their preferences help train a reward model. An RL procedure then updates the language model. This is one influential approach to post-training. Different systems use different methods, including preference methods without an RL optimization loop. The lesson describes a published pipeline rather than asserting the internal training recipe for a particular current product.

S6 Ouyang and colleagues 2022. Training language models to follow instructions with human feedback. https://arxiv.org/abs/2203.02155

## Slide 25 Preference feedback has limits

- Reviewers can prefer a fluent answer with a factual error.
- A reward model approximates the preferences it learned.
- Factual checks and separate evaluations remain necessary.
- Using a trained model is inference. Updating its parameters is training.

### Instructor notes

Ask whether an answer can be popular and wrong. Explain that preference labels contain the reviewer's judgment under specific conditions. A high learned reward can reflect a gap in that judgment or in the reward model. Inference generates outputs with the deployed system. A system can also adapt through context or memory. Whether usage feedback becomes a later training signal depends on the designed data and training process. Repeated conversation alone does not establish that a model changed its weights.

S6 Ouyang and colleagues 2022. Training language models to follow instructions with human feedback. https://arxiv.org/abs/2203.02155

## Slide 26 Several mechanisms can improve a system

| Mechanism | What changes |
| --- | --- |
| Context or memory | Information supplied during use |
| Retrieval refresh | External reference material |
| Retraining or RL | Learned model parameters |
| Self modification | Agent code, tools or workflow |
| Recursive self improvement | The ability to produce future improvements |

### Instructor notes

Move from RLHF to the closing question. Compare mechanisms by what changes. Retrieval can change available evidence. Memory can change future context. Training changes learned parameters. A self-modifying agent changes a program or workflow. Strong recursive self-improvement requires repeated improvement that also enhances the process or capability used to produce future improvements. Use this as a working definition, since RSI is a broad research term. Inspect evidence about each component rather than infer the mechanism from improved output.

S8 Zhang and colleagues 2025 revised 2026. Darwin Godel Machine. https://arxiv.org/html/2505.22954v3

## Slide 27 A system can propose changes to its own tools

- A coding agent observes a failure.
- It proposes a change to its code or tool use.
- An evaluator tests the candidate version.
- A selected version can generate further candidates.

### Instructor notes

Define recursive self-improvement using the working definition on the previous slide. Such a loop may improve a prompt, code, an algorithm or the modification procedure itself. The scope of the evidence matters. A better benchmark result establishes a result on that benchmark under the experiment's conditions. Sustained general improvement depends on feedback, computation, data, evaluation quality and the available design space. Ask students what would happen if the system could rewrite the test that selects its successor.

S8 Zhang and colleagues 2025 revised 2026. Darwin Godel Machine. https://arxiv.org/html/2505.22954v3

## Slide 28 Research example with a defined scope

- The Darwin Godel Machine modifies coding-agent software.
- Researchers evaluate variants on coding benchmarks.
- The paper reports gains within its experimental setup.
- Its evaluation uses sandboxing and human oversight.

### Instructor notes

Use the primary paper by Zhang and colleagues, first submitted in 2025 and revised in 2026. The authors describe an archive of agents that generates and evaluates code modifications. It is a concrete example of iterative self-modification in a bounded research setting. Describe the scope precisely. The study leaves questions about transfer, evaluation robustness and sustained improvement outside the tested setting. Have a student identify a demonstrated capability and a separate unanswered question.

S8 Zhang and colleagues 2025 revised 2026. Darwin Godel Machine. https://arxiv.org/html/2505.22954v3

## Slide 29 Changing the evaluator changes the meaning of success

- A candidate starts passing the visible development tests.
- A later version removes a difficult test.
- Its score rises while an independent audit finds more errors.
- Which change should the reviewer accept?

### Instructor notes

This is an invented scenario. Expected answer is to investigate the candidate and preserve independent evaluation evidence. Separate permissions for proposing a software change, changing a reward definition and approving release. Keep an untouched evaluation set for the release decision, then refresh evaluation appropriately as the real task changes. Multiple candidate trials can overfit visible tests. Version the data and evaluator, and report the number of attempts as part of the evidence.

S8 Zhang and colleagues 2025 revised 2026. Darwin Godel Machine. https://arxiv.org/html/2505.22954v3

## Slide 30 Responsible AI turns concerns into decisions

| Function | Question for a government proposal |
| --- | --- |
| Govern | Who owns the system and approves changes? |
| Map | Who uses it and who could experience harm? |
| Measure | What outcomes and failures will we test? |
| Manage | When do we restrict, pause or roll back? |

### Instructor notes

Introduce the four NIST AI RMF 1.0 functions as an organizing framework. Govern assigns accountability across the life cycle. Map identifies use, context and affected people. Measure evaluates risks and performance. Manage responds to findings. NIST describes the framework as voluntary, and the functions interact rather than form a fixed sequence. The examples in this table are classroom applications. The linked source indicates work on an updated framework, so label this reference specifically as version 1.0.

S7 NIST 2023. AI RMF 1.0 core functions. https://airc.nist.gov/airmf-resources/airmf/5-sec-core/

## Slide 31 A release decision needs explicit evidence

- Privacy and access controls fit the data being used.
- Tests cover routine cases and important exceptions.
- Residents have an accessible route to human review.
- An accountable owner can pause and restore a prior version.

### Instructor notes

Apply the framework to the service desk. Students should identify the smallest necessary data access, test errors that could delay service, record reasons for decisions and offer a usable human-review path. Human oversight needs time, evidence and the authority to change the outcome. Merely naming a reviewer does not demonstrate that review works. The team should test review time and corrections, including when the model is confident but wrong. These are proposed classroom design requirements.

S7 NIST 2023. AI RMF 1.0 core functions. https://airc.nist.gov/airmf-resources/airmf/5-sec-core/

## Slide 32 The office reviews three proposed changes

| Candidate | Observed result | Decision to defend |
| --- | --- | --- |
| A | 20 seconds saved, same test results | Pilot, revise or reject? |
| B | 60 seconds saved, 4 of 10 exceptions missed | Pilot, revise or reject? |
| C | 90 seconds saved, edits its own release tests | Pilot, revise or reject? |

### Instructor notes

Give teams three minutes to choose and defend a decision. Candidate A saves 20 seconds per request and preserves the test performance. Candidate B saves 60 seconds but increases missed accessibility requests from zero of ten to four of ten. Candidate C saves 90 seconds and requests permission to change its own reward and release tests. These are hypothetical data. A reasonable answer is a limited pilot for A with continued monitoring, revision for B and restricted redesign for C. Small samples still require caution in interpreting performance.



## Slide 33 Every proposed improvement leaves an evidence trail

- State the baseline, candidate version and test data.
- Report accuracy, exceptions and human review time.
- Calculate staff capacity and implementation costs.
- Name the person who approves the next step.

### Instructor notes

Tie the close directly to the final project. Students should include their AI prompt and response log, source verification, simulator assumptions and separate development and test results. If a change frees 100 staff hours, multiplying by an hourly rate estimates the value of capacity. A cash saving needs an expense the office can avoid. Include setup, training, licenses and monitoring when comparing alternatives. State whether the proposal supports a measurement study, a limited pilot or a larger deployment.



## Slide 34 Exit response for your team proposal

- Identify the NLP output or RL decision in your workflow.
- Name one reward or metric that could be gamed.
- Describe a test that could reveal the failure.
- State who can authorize a system change and restore the prior version.

### Instructor notes

Allow five minutes. Each student submits a brief written response, then teams choose one change to make to their proposal. An adequate RL answer names state, action, feedback and an update process. An adequate NLP answer names its input, output and a way to verify errors. The reward-gaming answer should name a concrete exploit. The oversight answer needs a role and a trigger for intervention. Use the instructor guide's answer key and formative rubric. No points or deadline are assigned by this lecture.



## Slide 35 Sources for reinforcement learning and language

- S1 · OpenAI Spinning Up · RL concepts
- S2 · Watkins and Dayan · Q Learning · 1992
- S3 · Google DeepMind · Specification gaming · 2020
- S4–S5 · Hugging Face · NLP tasks and tokenizers

### Instructor notes

Sources checked November 28, 2026. Full URLs follow in these notes and in the instructor guide. RL definitions, Q learning, NLP representations and reward gaming are supported by the cited technical documentation and primary research. Service desk data, exercises, cost examples and proposed release decisions were created for this class.

S1 OpenAI Spinning Up. Key Concepts in RL. https://spinningup.openai.com/en/latest/spinningup/rl_intro.html
S2 Watkins and Dayan 1992. Q Learning. https://www.gatsby.ucl.ac.uk/~dayan/papers/cjch.pdf
S3 Google DeepMind 2020. Specification gaming. https://deepmind.google/blog/specification-gaming-the-flip-side-of-ai-ingenuity/
S4 Hugging Face. NLP tasks and pipelines. https://huggingface.co/learn/llm-course/chapter1/3
S5 Hugging Face. Tokenizers. https://huggingface.co/learn/llm-course/chapter2/4

## Slide 36 Sources for feedback and self improvement

- S6 · Ouyang and colleagues · InstructGPT · 2022
- S7 · NIST · AI RMF 1.0 · 2023
- S8 · Zhang and colleagues · Darwin Godel Machine
- Study question · What would count as independent evidence?

### Instructor notes

Full links are provided below. Use the InstructGPT paper for the documented RLHF process, AI RMF 1.0 for the governance structure, and the Darwin Godel Machine paper for iterative code improvement in a research setting. These sources support the mechanisms discussed. The classroom scenarios and acceptance decisions are teaching exercises.

S6 Ouyang and colleagues 2022. Training language models to follow instructions with human feedback. https://arxiv.org/abs/2203.02155
S7 NIST 2023. AI RMF 1.0 core functions. https://airc.nist.gov/airmf-resources/airmf/5-sec-core/
S8 Zhang and colleagues 2025 revised 2026. Darwin Godel Machine. https://arxiv.org/html/2505.22954v3
