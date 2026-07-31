# **Strategic Architecture and Implementation Plan for the Latent User Need Extraction System**

The extraction of latent user needs—the core mandate of the "Silent Stakeholder" paradigm—represents a profound shift from traditional sentiment analysis and keyword extraction to second-order semantic inference. When analyzing a product, the explicit signals found in user complaints, feature requests, and bug reports often contradict or obfuscate the underlying root cause of user friction. Furthermore, product roadmaps, represented by GitHub issues and milestones, typically address the symptoms rather than the disease, leading to a divergence between what engineering teams build and what users fundamentally require.  
Building an artificial intelligence system capable of bridging the gap between a noisy, unstructured user signal corpus and a highly structured engineering backlog requires a meticulously orchestrated architecture. This analysis provides an exhaustive blueprint for constructing this system prior to writing any code. It details the theoretical foundations, the necessary engineering competencies, the subagent roles, the Model Context Protocol (MCP) integrations, the data dependencies, and a comprehensive implementation strategy. The resulting system is designed to yield highly calibrated, evidence-backed verdicts regarding unmet needs that are ignored, under-prioritized, or misunderstood by current development trajectories.

## **Foundational Knowledge Base and Theoretical Constructs**

Before initiating the coding phase, a deep mastery of three theoretical domains is mandatory. These domains transition the system from a simple summarization engine into a rigorous analytical inference machine capable of withstanding live defense.

### **The Jobs-to-be-Done (JTBD) Framework**

To extract needs that users do not explicitly state, the system must employ the Jobs-to-be-Done (JTBD) framework. Formulated by Clayton Christensen, JTBD posits that users "hire" products to accomplish specific outcomes rather than for their granular features1. Standard natural language processing identifies what users are complaining about (e.g., a hidden export button); JTBD inference determines the underlying objective (e.g., the need to distribute financial reports to external stakeholders efficiently)1.  
In machine learning terms, achieving this requires a "forward synthesis" framework rather than a "reverse synthesis" paradigm. Reverse synthesis generates explicit queries based on known tools or features, which introduces an "artificial explicitness" bias that fails to capture the implicit, event-driven nature of real-world needs3. Forward synthesis grounds the generation in latent user needs prior to mapping them against the product's actual capabilities, preserving the implicit nature of authentic human interaction and avoiding hallucinated alignment3.  
The extraction system must be trained to parse noisy complaints as indicators of a blocked JTBD, formulating natural language statements known as Customer Needs (CNs). These CNs must reveal desired underlying benefits independently of the specific attributes that might fulfill them. For instance, a user might express dissatisfaction with battery life in a mobile application (an opinion), but the underlying CN is the desire for longer, uninterrupted use while traveling4. Research indicates that while prompt engineering on foundational Large Language Models (LLMs) can generate CNs, these outputs often lack depth and nuance; however, utilizing models enhanced with Supervised Fine-Tuning (SFT) on professionally identified CNs allows the system to perform at or above the level of professional human analysts2.

### **Probabilistic Confidence Calibration**

The architectural rubric demands a calibrated confidence score where a 90% certainty and a 55% certainty are mathematically distinct, justified, and defensible. LLMs, particularly instruction-tuned variants aligned via Reinforcement Learning from Human Feedback (RLHF), suffer from severe miscalibration, typically exhibiting extreme overconfidence in their predictions5.  
To solve this, the system must employ rigorous confidence calibration techniques, specifically tracking and minimizing the Expected Calibration Error (ECE). ECE measures the alignment between a model's predicted confidence and its empirical accuracy7. A well-calibrated confidence score means that the predicted probability accurately reflects the true likelihood of correctness; for example, if a model predicts a match with 0.6 confidence, it should be empirically correct 60% of the time9. ECE is formalized mathematically as:  
![][image1]  
where the predictions are partitioned into ![][image2] equally spaced bins, ![][image3] is the total number of samples, ![][image4] is the empirical accuracy of bin ![][image5], and ![][image6] is the average predicted confidence in that bin11. Other critical metrics include the Maximum Calibration Error (MCE), which measures the worst-case miscalibration across all bins, and the Root Mean Square Calibration Error (RMSCE), which penalizes larger calibration errors more heavily10.  
To correct inherent miscalibration, the architecture must implement post-hoc adjustment mechanisms such as Temperature Scaling (TS). TS is a highly effective, low-cost technique that scales the logits ![][image7] by a single learnable parameter ![][image8] before applying the softmax or sigmoid activation function10. The calibrated probability is given by:  
![][image9]  
A higher temperature parameter ![][image10] softens the probability distribution, pushing overconfident predictions closer to 0.5 without altering the fundamental accuracy or the F1 score of the classification10. Furthermore, advanced techniques such as Calibrating LLM Confidence by Probing Perturbed Representation Stability (CCPS) can be utilized. CCPS analyzes the internal representational stability of the LLM when subjected to targeted perturbations, reducing ECE by up to 55% and significantly improving the Brier score11. For the Live Defense requirement, relying on these mathematical calibration techniques ensures the generated confidence score is not a decorative hallucination but a mathematically defensible metric.

### **Adversarial Multi-Agent Debate**

A single LLM acting as an evaluator or judge is highly susceptible to documented biases, including positional bias, verbosity bias (favoring longer responses), cognitive bias, and self-preference (favoring its own generated outputs)14. To generate bulletproof evidence traces and accurately defend gap verdicts, the system must utilize an adversarial multi-agent debate framework16.  
In this paradigm, multiple agents assume specialized, adversarial roles to evaluate the latent needs against the GitHub roadmap, reducing single-referee bias and preventing the "Echo Chamber" effect common in standard Retrieval-Augmented Generation (RAG) pipelines15. The architecture typically involves a Tribunal structure comprising a Prosecutor, a Defender, and a Judge19.  
If a latent unmet need is synthesized from the user signals, the Prosecutor agent is optimized to surface challenging evidence, arguing that the need is entirely unaddressed by the engineering team (an "Ignored" verdict)19. Conversely, the Defender agent queries the roadmap vector space to find supporting evidence, aggressively surfacing closed issues, backlog items, or milestone titles that suggest the engineering team is aware of the problem and actively addressing it (an "Under-prioritized" or "Misunderstood" verdict)19. The Judge agent synthesizes this debate, weighing the dialectic arguments to produce the final verdict and a hardened evidence trace, ensuring that false-positive suppression is treated as a first-class design requirement rather than a tacit assumption14.

## **Essential Skills and Competencies**

To implement this architecture successfully and construct a system capable of passing rigorous live defense, the development team must possess mastery across several specialized technical domains.

### **GraphQL API Engineering**

The standard GitHub REST API is inadequate for the deep, interconnected roadmap analysis required by this task. Extracting highly relational data from ProjectV2 (GitHub Projects), nested milestones, linked issues, and custom status fields requires advanced proficiency in GitHub's GraphQL schema21.  
The GraphQL API enforces strict node limits and complexity scores to protect against abusive requests23. Therefore, the system must implement robust cursor-based pagination (utilizing first: 100 and after: endCursor arguments) to traverse large, paginated datasets safely23. Engineers must be skilled in crafting nested queries that pull an issue, its associated milestone, the author, the creation date, and the specific project board fields simultaneously to accurately reconstruct the engineering team's planned features and epics24.

### **Semantic Search and Vector Database Orchestration**

The system must process a massive, noisy corpus of user signals (hundreds of thousands of reviews and tickets) and map them against the structured roadmap. This requires expertise in embedding technologies and vector database management.  
Engineers must understand how to clean and structure text, generate high-dimensional embeddings (using models like text-embedding-3-large or open-source equivalents), and perform stance-conditioned retrieval18. Stance-conditioned retrieval involves generating distinct queries optimized to surface both supporting and challenging evidence simultaneously, ensuring the evidence pool is adversarially balanced for the multi-agent debate phase18.

### **Agentic Orchestration and LLM Tool Calling**

Expertise in structuring multi-agent workflows is critical. This involves managing conversation state, enforcing schema validation via structured JSON generation, and handling complex agent interactions where outputs from one agent serve as the operational prompt for another27.  
Frameworks that support stateful, cyclic graphs are necessary to manage the Adversarial Tribunal. The engineering team must understand how to implement dynamic tool calling, allowing agents to autonomously query the vector databases, fetch specific GitHub issue text, and trigger re-evaluations if the evidence trace is deemed insufficient by the Judge agent29. Furthermore, utilizing Parameter-Efficient Fine-Tuning (PEFT) techniques, such as Low-Rank Adaptation (LoRA), on smaller auxiliary models for highly specific extraction tasks (e.g., parsing structured JSON from noisy app reviews) can dramatically increase pipeline speed and deterministic reliability27.

### **Model Context Protocol (MCP) Engineering**

To allow an orchestration model like Claude to act as the primary interface, the backend analytical pipeline must be wrapped in an MCP Server. The Model Context Protocol standardizes how AI applications provide context and expose tools to LLMs, functioning analogously to a universal hardware port for AI integrations32.  
This requires deep proficiency in using development kits such as the mcp-python-sdk to expose the multi-agent extraction pipeline as a set of callable tools34. Engineers must understand how to define strict JSON schemas for tool parameters, handle asynchronous execution, and manage environment variables securely, ensuring that sensitive parameters (such as GitHub Personal Access Tokens) are not exposed via network headers32.

## **Data Source Dependencies and Pipeline Engineering**

The foundation of the Silent Stakeholder mission rests on assembling two sides of one real product from open datasets. The selection and processing of these datasets dictate the ultimate accuracy of the gap verdicts.

### **The User Signal Corpus**

The prompt provides five distinct datasets representing the noisy signals generated by users. These datasets are characterized by extreme volume, contradictions, sarcasm, and conflicting requests.

| Dataset Source | Identifier / Type | Characteristics |
| :---- | :---- | :---- |
| **HuggingFace** | sealuzh/app\_reviews | Contains approximately 288,000 user reviews spanning various Android applications. It is rich in emotional expression, revealing user experiences, frustrations, and expectations35. |
| **Kaggle** | dmytrobuhai/play-market-2025-1m-reviews-500-titles | A massive corpus featuring over 1 million cleaned user reviews and detailed metadata for 335 games and 217 applications from the Google Play Market38. |
| **HuggingFace** | Kerassy/trustpilot-reviews-123k | Contains 123,181 English-US reviews from Trustpilot, providing a broader e-commerce and SaaS service context40. |
| **Kaggle** | mirzayasirabdullah07/customer-support-tickets-dataset-200k-records | A large-scale multi-feature customer service ticket dataset ideal for natural language processing, representing direct user support interactions42. |
| **HuggingFace** | Tobi-Bueck/customer-support-tickets | Contains approximately 61,800 ticket records in English and German. It features detailed problem descriptions, system interruptions, and technical support requests, categorized into various IT and service domains43. |

To execute the mission, the system must isolate **ONE** specific application that exists both in the user signal corpus and has a public, active GitHub roadmap. For instance, the sealuzh/app\_reviews dataset contains historical data on open-source applications sourced from the F-Droid repository36. The pipeline must filter the chosen corpus strictly for the selected app's identifier, cleaning the text to remove null values and standardizing the language.  
Advanced preprocessing should involve emotion classification to weigh the severity of the signals. Utilizing a fine-tuned DistilBERT model, the pipeline can assign probability distributions across specific emotions (e.g., joy, sadness, anger, fear) to the user reviews. By moving beyond simple positive/negative sentiment polarity, the system gains multidimensional insights; for example, an expression of "anger" (60% confidence) combined with "sadness" (30% confidence) clearly signals irritation and helplessness, which serves as a high-value indicator of an unmet latent need31.

### **The Roadmap Corpus (GitHub GraphQL)**

The engineering roadmap side requires extracting the planned features, epics, and priorities directly from the selected application's GitHub repository.  
The pipeline must utilize the GitHub GraphQL API to target the ProjectV2 schema. The queries must be designed to capture the full lifecycle of an issue, from creation to milestone assignment and project board status. A robust extraction query must handle cursor pagination meticulously, iterating through the endCursor until the hasNextPage boolean returns false23.  
The extracted data must be serialized into a local database structure that maps issues to milestones, creating a chronological and thematic graph of engineering intent. This graph serves as the ground truth for what the team is actually building, providing the Defender agent with the necessary material to argue against claims of ignored user needs.

## **Subagent Architecture and Roles**

The extraction system cannot function as a monolithic LLM call. To satisfy the requirement for rigorous evidence traces and calibrated confidence, it must be decomposed into a specialized, asynchronous multi-agent pipeline following an Orchestrator-Planner-Executor-Writer paradigm29.

### **1\. Data Ingestion and Normalization Agent**

This foundational agent manages the ETL (Extract, Transform, Load) process. It connects to the chosen user signal dataset and the GitHub GraphQL endpoint. It strips redundant data, executes the DistilBERT emotion classification to tag user signals with emotional severity31, and chunks the text. It then generates high-dimensional embeddings for both datasets, storing them in two distinct vector database collections: the Roadmap Space and the User Signal Space. Critically, it ensures that every embedded chunk retains its original source\_id as metadata, satisfying the strict "No evidence, no gap" requirement of the rubric.

### **2\. Latent Need (JTBD) Synthesizer Agent**

Operating exclusively on the User Signal Space, this agent employs the forward synthesis framework. It is explicitly prompted to ignore surface-level feature requests and focus on extracting the fundamental Job-to-be-Done.  
To manage the massive scale of the data, the pipeline utilizes topic modeling frameworks such as BERTopic to group the embedded user complaints into distinct semantic clusters47. The Synthesizer Agent analyzes these clusters, inferring the latent needs and contextual relevance29. For example, if a cluster contains tickets complaining about "app crashes on network switch," "lost data when entering elevator," and "VPN timeout errors," the agent synthesizes the latent CN: "The user requires persistent, stateful data synchronization that seamlessly survives dynamic network interruptions." The agent generates a preliminary list of the top 10 to 15 latent needs, ranked by cluster density and emotional severity.

### **3\. The Adversarial Tribunal (The Verdict Engine)**

This composite agent network maps the synthesized latent needs against the Roadmap Space and subjects them to hostile evaluation to determine the final gap verdict14.

* **The Defender (Engineering Advocate):** The Defender receives a proposed latent need and executes a retrieval query against the Roadmap Space. Its singular objective is to prove that the engineering team is already addressing the JTBD. It searches for closed issues, active pull requests, and milestone titles that exhibit semantic overlap with the latent need. It compiles this evidence into a defense brief.  
* **The Prosecutor (User Advocate):** The Prosecutor receives the latent need, the Defender's brief, and executes a stance-conditioned retrieval query against the User Signal Space18. It argues that the engineering roadmap fails to resolve the actual friction points. It cross-references the roadmap items with specific user complaints to expose flaws in the engineering approach, acting as a logic-level lie detector to prevent the system from accepting superficial roadmap alignment20.  
* **The Judge:** The Judge evaluates the adversarial debate transcript. Based on the strength of the evidence presented by both sides, it issues a definitive Gap Verdict categorized into one of three strict classifications:  
  * **IGNORED:** The Prosecutor proves the JTBD exists in user signals with high severity, and the Defender completely fails to retrieve any semantic match in the GitHub backlog. The team is entirely blind to the need.  
  * **UNDER-PRIORITIZED:** The Defender proves the JTBD is represented in the backlog (e.g., an open issue exists), but the Prosecutor demonstrates that it is relegated to distant milestones or lacks recent commit activity despite ongoing, high-volume user frustration.  
  * **MISUNDERSTOOD:** The Defender proves the roadmap is actively shipping features addressing the broad topic, but the Prosecutor's evidence trace proves the specific implementation violates the actual latent need (e.g., engineering is building a complex analytics dashboard, but the user JTBD simply requires an automated weekly CSV export).

### **4\. Probabilistic Calibration Agent**

Before the final output is finalized, this agent assigns the mandatory Confidence Score. It does not rely on the LLM generating an arbitrary percentage. Instead, it computes the score based on the Expected Calibration Error (ECE) framework.  
It calculates a base probability using the Judge agent's verbalized confidence5. It then applies Temperature Scaling based on the density and convergence of the evidence trace10. If a latent need is backed by a highly dense cluster of 500 distinct source\_ids and the adversarial debate yielded a unanimous verdict, the variance drops, and the temperature scaling allows the score to approach 90%+. If the need is backed by a sparse cluster of 15 reviews and the Tribunal debate was highly contested, the temperature parameter softens the score toward the 50%-60% range10. The agent outputs this calibrated percentage alongside a mathematical justification detailing the ECE adjustment logic, ensuring the score can be rigorously defended during live evaluation.

## **Model Context Protocol (MCP) Integration**

To satisfy the operational requirement of connecting the system to Claude, the entire backend analytical pipeline must be wrapped in an MCP Server. The Model Context Protocol ensures that Claude can act as the primary orchestrator, dynamically invoking the pipeline tools without requiring complex, hardcoded API integrations within the LLM prompt itself32.

### **Server Architecture and Tool Schemas**

The backend server is constructed using Python and the mcp-python-sdk34. The server exposes the multi-agent pipeline to the Claude client via strictly defined tool schemas. The primary tool, extract\_latent\_needs, acts as the trigger for the entire analytical process.  
**Tool Schema: extract\_latent\_needs**

* **Description:** Initiates the multi-agent pipeline to analyze a specific product, executing the JTBD synthesis, adversarial debate, and confidence calibration.  
* **Parameters:**  
  * github\_repo\_owner (string): The owner of the GitHub repository.  
  * github\_repo\_name (string): The name of the GitHub repository.  
  * dataset\_huggingface\_id (string): The identifier of the chosen user signal dataset.  
* **Returns:** A structured JSON payload containing an array of the Top 3-5 unmet needs. Each object in the array strictly adheres to the rubric, containing the\_need, confidence\_score (with mathematical justification), evidence\_trace (array of source\_ids), and the gap\_verdict.

To facilitate the live defense requirement, a secondary tool must be exposed to allow the human operator to interrogate the system's reasoning on the fly.  
**Tool Schema: query\_evidence\_trace**

* **Description:** Fetches the raw text and metadata of specific user reviews or GitHub issues that back up a latent need, allowing for deep-dive verification during evaluation.  
* **Parameters:**  
  * source\_id\_list (array of strings): The specific IDs returned in the evidence trace.  
* **Returns:** The unedited, raw text from the original corpora corresponding to the requested IDs.

### **Configuration and Transport**

The MCP server is connected to the Claude desktop application by modifying the claude\_desktop\_config.json file. This configuration dictates how the Claude client spins up the local Python server environment and manages the stdio transport layer49.

JSON  
{  
  "mcpServers": {  
    "silent\_stakeholder\_engine": {  
      "command": "uv",  
      "args": \[  
        "run",  
        "mcp-server-silent-stakeholder"  
      \],  
      "env": {  
        "GITHUB\_TOKEN": "your\_personal\_access\_token",  
        "HUGGINGFACE\_TOKEN": "your\_hf\_token"  
      }  
    }  
  }  
}

In this configuration, sensitive parameters such as the GitHub Personal Access Token and the HuggingFace API key are injected directly into the environment variables of the server process. The MCP specification explicitly dictates that server developers should not mark sensitive parameters with x-mcp-header, as header values are visible to network intermediaries; environment variables ensure a secure transport layer32.

## **Exhaustive Implementation Plan**

The following step-by-step roadmap outlines the precise execution required to transform this theoretical architecture into a production-ready system capable of passing rigorous live defense and meeting the stringent rubric of the Silent Stakeholder mission.

### **Phase 1: Environment Provisioning and Data Pipeline Establishment**

The initialization phase focuses on establishing the secure environment and the ETL pipelines.

> 1. **Environment Setup:** Initialize a strict Python environment using modern package managers like uv or poetry. Install the core dependencies: mcp-python-sdk for the protocol layer34, gql for the GraphQL client24, pandas and duckdb for processing the massive Kaggle/HuggingFace datasets51, and langgraph or autogen for agentic orchestration16.  
> 2. **Target Acquisition:** Select a specific, open-source application that maintains an active GitHub ProjectV2 roadmap and has a substantial presence in the sealuzh/app\_reviews or Tobi-Bueck/customer-support-tickets datasets. This ensures the necessary volume of data on both the roadmap and user signal sides.  
> 3. **Roadmap Extraction:** Implement the GraphQL client to execute paginated queries against the selected repository. The query must extract the nodes for issues, capturing the title, body, createdAt, closedAt, and nested milestone objects. The script must iterate through the endCursor until all open and recently closed issues are serialized into a local database23.  
> 4. **Signal Ingestion:** Stream the selected user signal dataset. Filter the records strictly for the target application. Execute a data cleaning routine to remove nulls, standardizing the text for downstream embedding36.

### **Phase 2: Semantic Space Construction**

This phase transforms the raw text into mathematically searchable vector spaces.

> 1. **Emotion Classification:** Process the cleaned user signals through a fine-tuned DistilBERT emotion classifier. Append the dominant emotion (e.g., joy, anger, sadness) and its probability score to each record's metadata31.  
> 2. **Vectorization:** Process both the serialized GitHub issues and the emotion-tagged user signals through a high-performance embedding model.  
> 3. **Dual-Collection Storage:** Store the resulting vectors in a vector database (such as ChromaDB or Qdrant), maintaining strict separation between the roadmap\_vectors collection and the user\_signal\_vectors collection. Ensure that the original dataset IDs are mapped as immutable metadata to guarantee the integrity of the evidence trace26.

### **Phase 3: Subagent Orchestration and Execution**

This phase implements the analytical core of the system.

> 1. **JTBD Clustering:** Implement BERTopic or a similar clustering algorithm over the user\_signal\_vectors to group semantically similar complaints47. Pass these clusters to the Latent Need Synthesizer Agent, prompting it to generate concise Customer Need (CN) statements based on the forward synthesis framework2.  
> 2. **Adversarial Debate Loop:** Construct the stateful LangGraph workflow for the Tribunal.  
   * Trigger the **Defender Agent** to perform retrieval against the roadmap\_vectors for each synthesized CN, attempting to find proof of engineering alignment.  
   * Trigger the **Prosecutor Agent** to perform stance-conditioned retrieval against the user\_signal\_vectors, attempting to break the Defender's alignment claims by surfacing contradictory user evidence18.  
   * Trigger the **Judge Agent** to evaluate the transcripts and issue the final gap verdicts (IGNORED, UNDER-PRIORITIZED, MISUNDERSTOOD), rigidly appending the source\_ids utilized in the debate to formulate the evidence trace14.

### **Phase 4: Calibration and Output Formatting**

This phase ensures the mathematical rigor of the outputs.

> 1. **Temperature Scaling:** Implement the Probabilistic Calibration Agent. Extract the Judge's verbalized confidence score. Calculate the density of the supporting evidence (number of distinct source\_ids). Apply the Temperature Scaling formula to the logits to generate a calibrated percentage, minimizing the Expected Calibration Error10.  
> 2. **JSON Structuring:** Force the final output of the pipeline into the strict JSON schema required by the MCP tool definition, ensuring the Top 3-5 needs are ranked by the strength of the evidence trace.

### **Phase 5: MCP Deployment and Live Defense Preparation**

The final phase connects the system to Claude and prepares the operator for the live evaluation.

> 1. **MCP Wrapper Integration:** Instantiate the mcp-python-sdk server. Register the extract\_latent\_needs and query\_evidence\_trace functions as exposed tools33. Configure the claude\_desktop\_config.json file to establish the connection50.  
> 2. **Traceability Audits (Red-Teaming):** Run the system end-to-end iteratively. For every output, manually invoke the query\_evidence\_trace tool to verify that the raw text of the IDs provided logically supports the latent need. If the IDs are hallucinated or semantically weak, adjust the strictness threshold of the Prosecutor agent14.  
> 3. **Defense Rehearsal:** Prepare for the live defense by generating readouts of the Expected Calibration Error (ECE) metrics and the exact Temperature Scaling logic used for the confidence scores. When the evaluator asks, "Defend this confidence score," the operator must be prepared to explain the mathematical adjustment based on evidence density10. When asked, "Why is this a gap?", the operator must reference the specific adversarial arguments generated by the Multi-Agent Tribunal.

By implementing this architecture—grounded in Jobs-to-be-Done theory, fortified by adversarial multi-agent debate to prevent hallucination, and strictly measured through probabilistic calibration—the resulting system transcends simple complaint summarization. It uncovers the deep, unarticulated friction points between what is being built and what is fundamentally required. Connected seamlessly to Claude via the Model Context Protocol, this infrastructure ensures that every identified gap is supported by a mathematically defensible confidence score and an immutable evidence trace, fully satisfying the rigorous demands of the Silent Stakeholder mission.

#### **Источники**

> 1. How to use the jobs to be done (JTBD) framework to identify outcomes \- Contentsquare, [https://contentsquare.com/blog/jobs-to-be-done/](https://contentsquare.com/blog/jobs-to-be-done/)  
> 2. Transforming the Voice of the Customer: Large Language Models for Identifying Customer Needs \- Artem Timoshenko, [https://artemtimoshenko.com/assets/papers/GPT%20VOC%20Jan%202026%20SSRN.pdf](https://artemtimoshenko.com/assets/papers/GPT%20VOC%20Jan%202026%20SSRN.pdf)  
> 3. FinToolSyn: A forward synthesis Framework for Financial Tool-Use Dialogue Data with Dynamic Tool Retrieval \- arXiv, [https://arxiv.org/html/2603.24051](https://arxiv.org/html/2603.24051)  
> 4. Can Large Language Models Extract Customer Needs as well as Professional Analysts?, [https://www.researchgate.net/publication/389580576\_Can\_Large\_Language\_Models\_Extract\_Customer\_Needs\_as\_well\_as\_Professional\_Analysts](https://www.researchgate.net/publication/389580576_Can_Large_Language_Models_Extract_Customer_Needs_as_well_as_Professional_Analysts)  
> 5. Just Ask for Calibration: Strategies for Eliciting Calibrated Confidence Scores from Language Models Fine-Tuned with Human Feedback \- ResearchGate, [https://www.researchgate.net/publication/376394186\_Just\_Ask\_for\_Calibration\_Strategies\_for\_Eliciting\_Calibrated\_Confidence\_Scores\_from\_Language\_Models\_Fine-Tuned\_with\_Human\_Feedback](https://www.researchgate.net/publication/376394186_Just_Ask_for_Calibration_Strategies_for_Eliciting_Calibrated_Confidence_Scores_from_Language_Models_Fine-Tuned_with_Human_Feedback)  
> 6. Thermometer: Towards Universal Calibration for Large Language Models \- arXiv, [https://arxiv.org/html/2403.08819v1](https://arxiv.org/html/2403.08819v1)  
> 7. arXiv:2409.09629v2 \[cs.CL\] 21 Sep 2024, [https://arxiv.org/pdf/2409.09629](https://arxiv.org/pdf/2409.09629)  
> 8. Fine-grained Approaches for Confidence Calibration of LLMs in Automated Code Revision, [https://arxiv.org/html/2604.06723v1](https://arxiv.org/html/2604.06723v1)  
> 9. Confidence Estimation for LLM-Based Dialogue State Tracking \- arXiv, [https://arxiv.org/html/2409.09629v2](https://arxiv.org/html/2409.09629v2)  
> 10. \[Literature Review\] Confidence Calibration in Large Language Model-Based Entity Matching, [https://www.themoonlight.io/en/review/confidence-calibration-in-large-language-model-based-entity-matching](https://www.themoonlight.io/en/review/confidence-calibration-in-large-language-model-based-entity-matching)  
> 11. Calibrating LLM Confidence by Probing Perturbed Representation Stability \- ACL Anthology, [https://aclanthology.org/2025.emnlp-main.530.pdf](https://aclanthology.org/2025.emnlp-main.530.pdf)  
> 12. Confidence-Probing & Calibration \- Emergent Mind, [https://www.emergentmind.com/topics/confidence-probing-and-calibration](https://www.emergentmind.com/topics/confidence-probing-and-calibration)  
> 13. LLM Confidence Calibration in Production: Measuring and Fixing, [https://tianpan.co/blog/2026-04-16-llm-confidence-calibration-production](https://tianpan.co/blog/2026-04-16-llm-confidence-calibration-production)  
> 14. AMT-X: Phase-Structured Multi-Turn Red-Teaming with Checklist-Gated Evaluation \- arXiv, [https://arxiv.org/pdf/2607.11151](https://arxiv.org/pdf/2607.11151)  
> 15. AMT-X: A Phase-Structured Multi-Turn Red-Teaming Framework with Checklist-Gated Dual-Metric Evaluation for LLM Safety \- arXiv, [https://arxiv.org/html/2607.11151v1](https://arxiv.org/html/2607.11151v1)  
> 16. FalseReject: A Resource for Improving Contextual Safety and Mitigating Over-Refusals in LLMs via Structured Reasoning \- arXiv, [https://arxiv.org/html/2505.08054v2](https://arxiv.org/html/2505.08054v2)  
> 17. 122106 PDFs | Review articles in FORENSICS \- ResearchGate, [https://www.researchgate.net/topic/Forensics/publications/2](https://www.researchgate.net/topic/Forensics/publications/2)  
> 18. Courtroom-Style Multi-Agent Debate with Progressive RAG and Role-Switching for Controversial Claim Verification \- arXiv, [https://arxiv.org/pdf/2603.28488](https://arxiv.org/pdf/2603.28488)  
> 19. Insurance \- Rotascale, [https://rotascale.com/solutions/insurance/](https://rotascale.com/solutions/insurance/)  
> 20. Courtroom-Style Multi-Agent Debate with Progressive RAG and Role-Switching for Controversial Claim Verification \- arXiv, [https://arxiv.org/html/2603.28488v2](https://arxiv.org/html/2603.28488v2)  
> 21. GitHub GraphQL API documentation, [https://docs.github.com/en/graphql](https://docs.github.com/en/graphql)  
> 22. taylor-lindores-reeves/mcp-github-projects, [https://github.com/taylor-lindores-reeves/mcp-github-projects](https://github.com/taylor-lindores-reeves/mcp-github-projects)  
> 23. Using pagination in the GraphQL API \- GitHub Docs, [https://docs.github.com/en/graphql/guides/using-pagination-in-the-graphql-api](https://docs.github.com/en/graphql/guides/using-pagination-in-the-graphql-api)  
> 24. githubv4 package \- github.com/shurcooL/githubV4 \- Go Packages, [https://pkg.go.dev/github.com/shurcooL/githubV4](https://pkg.go.dev/github.com/shurcooL/githubV4)  
> 25. Github Graphql Filter issues by Milestone \- Stack Overflow, [https://stackoverflow.com/questions/46498143/github-graphql-filter-issues-by-milestone](https://stackoverflow.com/questions/46498143/github-graphql-filter-issues-by-milestone)  
> 26. Behind the scenes: how we shipped AI Query Assist \- Dexibit, [https://dexibit.com/behind-the-scenes-weaving-generative-ai-into-dexibit/](https://dexibit.com/behind-the-scenes-weaving-generative-ai-into-dexibit/)  
> 27. tanmayavinashdeshpande/qlora-app-review-extraction \- Ollama, [https://ollama.com/tanmayavinashdeshpande/qlora-app-review-extraction](https://ollama.com/tanmayavinashdeshpande/qlora-app-review-extraction)  
> 28. kunwarVivek/mcp-github-project-manager, [https://github.com/kunwarVivek/mcp-github-project-manager](https://github.com/kunwarVivek/mcp-github-project-manager)  
> 29. Towards AI Search Paradigm \- arXiv, [https://arxiv.org/html/2506.17188v1](https://arxiv.org/html/2506.17188v1)  
> 30. (PDF) Towards AI Search Paradigm \- ResearchGate, [https://www.researchgate.net/publication/392917549\_Towards\_AI\_Search\_Paradigm](https://www.researchgate.net/publication/392917549_Towards_AI_Search_Paradigm)  
> 31. Extracting Emotions from Customer Reviews Using Text Mining, Large Language Models and Fine-Tuning Strategies \- MDPI, [https://www.mdpi.com/0718-1876/20/3/221](https://www.mdpi.com/0718-1876/20/3/221)  
> 32. Tools \- What is the Model Context Protocol (MCP)?, [https://modelcontextprotocol.io/specification/2026-07-28/server/tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)  
> 33. Model context protocol (MCP) \- OpenAI Agents SDK, [https://openai.github.io/openai-agents-python/mcp/](https://openai.github.io/openai-agents-python/mcp/)  
> 34. MCP Python SDK – Model Context Protocol Clients and Servers \- Stainless, [https://www.stainless.com/mcp/mcp-python-sdk-model-context-protocol-clients-and-servers/](https://www.stainless.com/mcp/mcp-python-sdk-model-context-protocol-clients-and-servers/)  
> 35. Text Classification Datasets \- Hugging Face, [https://huggingface.co/datasets?task\_categories=task\_categories:text-classification\&p=5\&sort=trending](https://huggingface.co/datasets?task_categories=task_categories:text-classification&p=5&sort=trending)  
> 36. Android Apps and User Feedback: A Dataset for Software Evolution and Quality Improvement \- ResearchGate, [https://www.researchgate.net/publication/318317815\_Android\_Apps\_and\_User\_Feedback\_A\_Dataset\_for\_Software\_Evolution\_and\_Quality\_Improvement](https://www.researchgate.net/publication/318317815_Android_Apps_and_User_Feedback_A_Dataset_for_Software_Evolution_and_Quality_Improvement)  
> 37. Datasets with unknown license \- Hugging Face, [https://huggingface.co/datasets?license=license%3Aunknown](https://huggingface.co/datasets?license=license:unknown)  
> 38. Play Market 2025 \- 1M Reviews, 500+ Titles \- Kaggle, [https://www.kaggle.com/datasets/dmytrobuhai/play-market-2025-1m-reviews-500-titles](https://www.kaggle.com/datasets/dmytrobuhai/play-market-2025-1m-reviews-500-titles)  
> 39. Play Market 2025 \- 1M Reviews, 500+ Titles | Kaggle, [https://www.kaggle.com/datasets/dmytrobuhai/play-market-2025-1m-reviews-500-titles/data](https://www.kaggle.com/datasets/dmytrobuhai/play-market-2025-1m-reviews-500-titles/data)  
> 40. Kerassy (Jay Broughton) \- Hugging Face, [https://huggingface.co/Kerassy](https://huggingface.co/Kerassy)  
> 41. Distilling Human-Aligned Privacy Sensitivity Assessment from Large Language Models, [https://arxiv.org/html/2603.29497v1](https://arxiv.org/html/2603.29497v1)  
> 42. Customer Support Tickets Dataset (200K+ Records) \- Kaggle, [https://www.kaggle.com/datasets/mirzayasirabdullah07/customer-support-tickets-dataset-200k-records](https://www.kaggle.com/datasets/mirzayasirabdullah07/customer-support-tickets-dataset-200k-records)  
> 43. Datasets \- Hugging Face, [https://huggingface.co/datasets?other=ticket](https://huggingface.co/datasets?other=ticket)  
> 44. Tobi-Bueck/customer-support-tickets · Datasets at Hugging Face, [https://huggingface.co/datasets/Tobi-Bueck/customer-support-tickets](https://huggingface.co/datasets/Tobi-Bueck/customer-support-tickets)  
> 45. jeremiasdavison/it-support-ticket-classifier \- Hugging Face, [https://huggingface.co/jeremiasdavison/it-support-ticket-classifier](https://huggingface.co/jeremiasdavison/it-support-ticket-classifier)  
> 46. Extracting Emotions from Customer Reviews Using Text Mining, Large Language Models and Fine-Tuning Strategies \- ResearchGate, [https://www.researchgate.net/publication/395125899\_Extracting\_Emotions\_from\_Customer\_Reviews\_Using\_Text\_Mining\_Large\_Language\_Models\_and\_Fine-Tuning\_Strategies](https://www.researchgate.net/publication/395125899_Extracting_Emotions_from_Customer_Reviews_Using_Text_Mining_Large_Language_Models_and_Fine-Tuning_Strategies)  
> 47. Refining Topic Modeling Pipelines with LLM-Powered Insights | by Vladyslav Fliahin | Data Science Collective | Medium, [https://medium.com/data-science-collective/refining-topic-modeling-pipelines-with-llm-powered-insights-e99b9141a5ca](https://medium.com/data-science-collective/refining-topic-modeling-pipelines-with-llm-powered-insights-e99b9141a5ca)  
> 48. When Can We Trust LLM Graders? Calibrating Confidence for Automated Assessment, [https://www.researchgate.net/publication/403380093\_When\_Can\_We\_Trust\_LLM\_Graders\_Calibrating\_Confidence\_for\_Automated\_Assessment](https://www.researchgate.net/publication/403380093_When_Can_We_Trust_LLM_Graders_Calibrating_Confidence_for_Automated_Assessment)  
> 49. Build an MCP server \- Model Context Protocol, [https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server](https://modelcontextprotocol.io/docs/2026-07-28/develop/build-server)  
> 50. Claude Desktop MCP Setup — HeyClaude, [https://heyclau.de/entry/mcp/desktop-mcp-setup](https://heyclau.de/entry/mcp/desktop-mcp-setup)  
> 51. vasu1111/customer-support-tickets · Discussions \- Hugging Face, [https://huggingface.co/datasets/vasu1111/customer-support-tickets/discussions](https://huggingface.co/datasets/vasu1111/customer-support-tickets/discussions)  
> 52. MedAgents: Large Language Models as Collaborators for Zero-shot Medical Reasoning | Request PDF \- ResearchGate, [https://www.researchgate.net/publication/384211466\_MedAgents\_Large\_Language\_Models\_as\_Collaborators\_for\_Zero-shot\_Medical\_Reasoning](https://www.researchgate.net/publication/384211466_MedAgents_Large_Language_Models_as_Collaborators_for_Zero-shot_Medical_Reasoning)  
> 53. What Do Product Teams Need to Know About AI Engineering? \- Ainna, [https://ainna.ai/resources/faq/ai-engineering-faq](https://ainna.ai/resources/faq/ai-engineering-faq)

[image1]: <data:image/png;base64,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>

[image2]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABYAAAAaCAYAAACzdqxAAAABTUlEQVR4Xu2TsUoDQRRFr6ighBAEUSQWkk5SiAh2dipYWGiTwi6lrYW1hT+QTwgkFtqJlXaW1jZWKoSAYCPYqvfmzbgzkY1jY7UHDuzO3Xm7+2YGKPhvxukcXXBOxfEPJuk8sufH4jhDhfRAj37QG1qKnoh5oZ/0EDZPHzaSB9ql93R2KPMs0XNY4cU4yqdFN+k7XRvKxBZt0z6scBJlekBXYJN243jAJa3D2iWT2KczsBeo8GkcY5VWYOuh/CqO81EbxARsYifIpumZu67B8uMszmcZtnAeTXwK7tUCv1D6k0da/U5HoDbcBfcq/Oqu9QcNd602qAXyt70+4Ba2cJ43WHEdmutgfMeNa+ckoTZoN3jUBhU4oUfBuNqg8aQ26DhqocJjeQErsBGMiaT9q0J7sNV+pk1kR1M7RAX8y/SF225MrsPaVFBQ8Be+AFFkPBDuAmWCAAAAAElFTkSuQmCC>

[image3]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAwAAAAbCAYAAABIpm7EAAAAwElEQVR4XmNgGAVDGnADsRsQs0L5zECsDMQOQMwBFYMDRiBuZoAo/g/E24HYCSruAcT/gFgYrhoIpIFYhwFiEkjDeyQ5YyD+CsSSSGJwK22A+DkQKyHJlTNADAE5GQOAJPcwoEruYIBowAAsQLwGiFvRxEHO+4kmBgYg5/xmQHUOPwPE9Byo+AUkOYYiqCQPkpg+A8TDII+DNC1HkmM4CcR/kQUYIM4EBSkoIDzR5BikgFgGXRAIBBjQgnQUDA4AAOUQHQGFuz9oAAAAAElFTkSuQmCC>

[image4]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAEoAAAAaCAYAAAAQXsqGAAADU0lEQVR4Xu2YS8hNURTHl1BEHhF55VGUIsqjFGXgmRhgIIwYSMmAUDIwMcBMRjIxkMjMc2BwoyRMFBMln1KiJMoAeazfXXt3912dc+/57j10yvnVv3v3Xvvus886a629zxWpqan5D7mmOuw7/wFTVY9VQ7yhioxVXVAN9wZlnGpKjkYk4/phuWqb76waLPCr70yYJOaU36of4XvUTNXPYMPZ/XBDLLIqy3PVXd+ZAc545TuV82K2vd4wSNaKOb2SjFS9Vc32Bsd8MWfs8wZll5jtnDf0wDHVDt9ZBZaorquGeYMDZ5B2K71BbBPAUau8oQeY/4p0X0+T02IhSCifElvE2bYRxizVQ9UTsUL8TSyNIkNVB1WfVFdVT8XmSneXi6rNSTuL8WLX8A5l/j2q72LXKYNRYvWSB9iVL9J+Q/dcO/JS2nP6l9i4yNHQjkX2VmiTRsCimHtZaOfB+I+qy6rtQUTYB9V7saJeJqyx28NrslC1KWnjXe/lDWKOWZP0LRIriEDt4YI4JzJG2hfADb4Jn52g9jDXZNdPRJ0Qi1i297LgWtSqwoxWLRBLO5ySOorFv1PNSfpSYvEldfMo6ijSjrmy6sY0Mdsjb+iDwo66IzZ4sVi6xYhKC+kl6XyT/KbbBYs6inko5FlMFLOTmmXRbd1NeGoMTM8r0VFp2hAp1DLSLQsijXko1nlwky+kVbPyYJ4B3xlYIWZvJH0bVTPETvlLw3eYJ1bffK31MN8h3+mhDviU2R36cBQiJVkEffeTccCTiCnCLkjKprBobi7SbdfrFJkUd2wHpHXz1E4eHg8xbiJELYU/0hC7hywK73pckIunE78O7SOqM2EMcBRg7PTQXi+2E0Z4wcW+U6zwUsy5ubTWcIA8nrQjvMOtE0txnH1SWq8tq8WKOHN/lvYI2a/aKu2pSlpGR+Mgf8xIIVCIcqK9ECyUmjQh6eN7VtjOFRubZQN+hz3rBZanXuRkPhgeiDkjMiBW9IHoY4PKA4du8Z1Vgcgo87WBCIo1Jo0gjiy8U/JJdngY2xB7Ca8k1MC8Xa0XnkkrEyjssSbiiNuqm2I7uod/D3zNrRRsDLwCpWneD2mhpjamJYF21n9ewCm/zIPrX6P+h7OmpqamBP4Azmau8v+cX1cAAAAASUVORK5CYII=>

[image5]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABIAAAAaCAYAAAC6nQw6AAAA+ElEQVR4Xu2QMQuBURSGj1CKMhCFUv6ExSQDi8VA+QMGux8g5QfYjRarLBYps4Gs3+YXWAx43+/eq9M1WgzfU09f3nPvdc4RiYj4Q07wCHcwCy8wgA94hzHYh2d4sN8qL2p4aArj8AW3sGnzNnzCOdy7C/bcUv0O6cAMLIs5MFK1lpiH6iojPLfxMknZbwPeYE3VJmIupVWWsNlMZR9YXMt3MRBzSTOAV1j08hCOFcCul3MsdungH67gQswO82J2+8GNwF05OLI/wtBmfICPjlUthGP5I7BLdsSFO9gxz7GLHiyoWkgJVryMree8jPAR7ifpFyIifuUNPk4r5B6wW+QAAAAASUVORK5CYII=>

[image6]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAFQAAAAaCAYAAAApOXvdAAADlklEQVR4Xu2YTahNURTHl1DkO/KRjzdTMqBIEUVRFOUzyoyEkvTKx0B5kqGJSGRihFAmPpLBTQbCkJRST4koRFG+rV9rb/e89c5+9953z+O+nF/965y1z9l377X3XmudK1JSUlLSUgxWnVQN8g1/gfuqDd7YyuCsVaqHqoOuDWg/oxrlGwKTEhqSfagJ5qleeWOrgpO+qBapnqp+qcZ2eULknWqHs0UGijnviOqb2MJEh7apDon1eSm+0EuGiu1UP7aWY5PqptiA96ieqQZk2rE/UU3I2PI4K/auf46+cChqlh+q/d7YahxXnfPGAM44oZrvGxwzVG9V231DoCiH4swi+ulTcGbKoZNVnaoxzu7ZLDbRhb5BLP7SRlhpFvonrNSdGNkRK1VfVVdVt8QGw6AiE1XfVVeCuMYWiauIpqnOix3p96oL0jWxxOeivGPbg70WD8Se8xPdIjaX3WKxtlmGqW6r5viGFOvE4kRbuOc4MtCl4R77I9XMcA9cY4vvDFddFHvvrmprsBPMse0K90DiIFkgrkdn2oC4WI9DOe48tz6IHXta9Vp1LPNcEbDoJL6axOD9OGMjISwLbfBT9bHa/IfP0vVI8YP05Y8gtoqz9XTkK6pP3pgD/ZKQPJRgtFH2FAUnsK7ENE7sxy/7hgy0P/dGsUlnd1J0qD8afeFQ4mtq3DEG35N0DdsodTuUI8fAUpODlEOx5TmUPrP0hUM53iQKfxqATcKJIyRQCRRB3Q6NK03QTUF73pFP7dBmHXpNLMz0BHG+U2w3eii3CEUVsdgOI1VTw/Vc1epwTVgj/k4P9ymOiiXLungpNukYM4GBUHwDn3++nWtspzK2oo58rSxP/yxm3o7BcbxLko3jXS5Wq7Ip4sZh0d9INc4yluh8T8NZfq1YmXFALCGhw1L9AeLQDdU2sVKKUoQsji3GKJ7lTwwmQz9tYtmbAWMjPDAJSpwFYiUPWiPdv72pLtih2QUEnpsiNnn67FAtluonJ8noQxBlYGSnapZYiFgSbISCuCCMvSLdy68IX2EkP0JJQ0QHpFYKR44PKqK+S8HEqGNrfSk1wgixBBadRsiI4YKSjno5Rb/4UqoFx7TDG5uAHRljoN+RfICgvZJfalXEau5+D3Vu6t+mRumQ6j9GK8T6jlwX+zqcnbFFCH93pLjy65+yT/XCG3tJNk4TrrL/E3Cfio8bJX/X9lvKf+xLSkpK/hN+A7XV0ps0K06AAAAAAElFTkSuQmCC>

[image7]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABAAAAAZCAYAAAA4/K6pAAAA1UlEQVR4XmNgGAWjABNwALEDEDNC+axAbA2XJQJ8BOL/QDydAaI5A4h3oqjAAyYBMTeUbQbEy4A4GCFNGHAhseWB+CISHwYCoBgvMABib3RBKHAAYhF0QWRwDog1kfgCDJCABQFZIOZDksMAQQwQpyMDkDc8oHILoXxhFBVQcAuIFwHxHQZILMAwKDBBIAWI+YF4ORCzQMXgABRdZQyQuJcB4tMMEM2XkBUBgSUQR6CJEQ3Egfg6AyQ8utHkiAKgcPgBxOZA3IgmRzQAeZUZXXAUUAEAAK+1GvY2IsLjAAAAAElFTkSuQmCC>

[image8]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAADUAAAAaCAYAAAAXHBSTAAABxUlEQVR4Xu2WsStHURTHj1CkGCUWNhGDMLCQRRLJYDCxKhuR1SCbWJRkUrIq+QNQBpOsP6UUSYRF4fvtvlfvd967v/e897DcT32Ge8791b3v3HvuT8ThcDgScgy/4AKc9DzwYquB2I0X+w8u4DOcgvtwDVYWzVA8wqXAuAIewjvYEogPwI/A+K+og0+wxxuXwU8xRYikGk6rWL+YxbNKQTrhlYpp2uAObNaJlHBD53BCxfnRraemVcILWBTzgyEV5/hUxaJYh++wQ8xXzUIXfIPDKr4nZo1VKm6lID/8gYUaOA+v4RgsL04nwv/A3FxUnEVJBI+etbQp4OVmk6ElL3cEcZvS8UhYHU6+1YmcGISXcAXWqlwUtsXb4pE0ipl8pBM5wnt2Bl8lvnK2xdvikXAy26VuEnnhV4p3jXcujlExi+9W8Q0vXq/iIXj0WCEevSaVywqbBJvFPZxRuVLwGXkRs7kgibsfq8MqLetESvzux8qMSLruR+bgphQ/DwX4EBiHaIDt8ETM7rfguJjSxp15G2wCvDO8O1nfKj7AfKv6vDHXxHVa/1HkDY/LroQf9Kywyr1wG86q3K+TtSoOh8PhcPh8AwfcWS98ZrTnAAAAAElFTkSuQmCC>

[image9]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAmwAAAA4CAYAAABAFaTtAAAEwElEQVR4Xu3dT6htUxwH8CUU+f8nEnollFJIvBT1BgYMSAyQyAgZUkTRkwyVMDJ5STKRiUQxeEVSJMqfMqLEQCilTPzZ3/ZZ7rrr7nPevde7f87z+dSvu/bvnHfO7p3B+bbW2vuUAgAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAADAvz7qGzvs3b6xwNt9YwddPtQVfXODThlqb99c4IShHumbAMDu9+NQf0/UVBD4pW/M/FrG8LATPusbC+QcX+qbO2DPUE/3zU14sRk/W9Z+hm09MHtePtfbZmMAYIm8OtT3zfFRZfySv7Lp5Qv/hua4Sog7dqiPhzq9e2w7bCSwxZtDnd83t9mffWOTPmzGf5Txc4vTyvj55W/cO9S1s3H8NNQxzTEAsAR+H+rxrpcv/Eeb47+acauGhH68XTYa2M4tO7use+lQr/XNTbigrATqs4e6rnnsrjJ+ftWNZSW8xc1D7W+OAYAlkC/385rjhIr0zpodn1lWz8BVmanajpB2cRlDyZSpwHbTUEfPxreUtefYhpnt9tZQV/XNmX2zv5mxzH6zRd5pxnW5s8psZ6q6uxlHXvu3rgcA7GKXlbUBJseZlakyzrJp6/YyLoF+2fTy76aW2o4b6pxDVA1YvceGOr6Mr53XiQNDPTMbt4Ete9T2z8aZNXyvjOeefXqtPHZi16v685qqPgC2Lilr94+l6r9JUDppNm5lH2Ce90WZDse9RbN0eZ1b+2an/8wBgF0sMzHv981Olkbb5dE4tYzLctfPjvN3PUFjoxKssv/q56aXsFFDTxvYzmjGbcDrfVfG4HW4ZabrYHOc/5+Ew9ahglIftKZmCHPc96oskx7qPWI9zwEAdon1zMZMBbZ4vRlnNqvOeh1uCZX3z8ZZGm3DxtSSaPapzdtzF1sV2DJ7lhnLKufcLk3GoqD0Vd8oK8ukrTv6RuNAWR1u51l0HgDALpK9afninrc8WGVP2Mt9s6yePcrrZEZpyn9ZEo28dg1YD5XVIagNbB+UcaYvwTEBMrJE24fNrVoSTUhsXzfvc2FzXHtT7/1pM/589jd7BE9u+tVUsKvy+s/3zQkCGwAsgT1lDGH54t5XFgemeRcd1I3vT5WtDQBfl/EqyISXfkawDWx5LFdD5lYj9dymws1WnWvurXbnbJw9f/c0j1VTFx18M9SDZTyv1NVlvOAjS7w/NM+L7Oers41VAmSCZL069Mkyfr7zPtNcdLCeWTgAYMnMCzkJCrk/27dd/3DLUmhmpvoZwTawJaDUq0nznIuax6oslx7sm4dR3jdX2c5zTVl9wUCuCE3VcTt7l+f2y5/7y/SFHRuR23r0s44AwBGgv3HugbKyJJobwWZGZyscLOOes8g51KXOamoP2yK5cW69XclOWe+NczOzmOXk9nw/acablRvnzlvWBQCWXPvTVAlPD5cxtOU+aVvluaHuG+qFod7oHouNBLZl+2mq7GV7pTnO7GH7iwWbsbf4aSoAOOLt5K8ETPk//fj7E31jg/z4OwAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAADL7R9WzsGWhAxqggAAAABJRU5ErkJggg==>

[image10]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAA8AAAAaCAYAAABozQZiAAAAt0lEQVR4XmNgGAVkgR1A/B+Iy4A4BIpXQcVakcSqoGIgGg7eAnElEp8FiNcwQBQqIYmDwG8gjoZxOIE4BiEHBjYMEEUgzejgKgOSgZpArIiQA4NyBojGf2jiIHAMiAXRBZHBAwaI5q1o4kQBmJNRAoYYwMEA0fgEiGXQ5AgCaQaEk0EGkQRAgQUKKBd0CUIAZBPIRrKcDLINZCtJASUJxDpAvIsB4t+pQBwAxKpAzIqkbhSMAtIAAKxUJHg501lGAAAAAElFTkSuQmCC>