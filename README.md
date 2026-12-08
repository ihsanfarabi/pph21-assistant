# PPh 21 Assistant

Payroll staff in Indonesia can ask this assistant about PPh 21, the income tax withheld from salaries. It answers with the rules that applied in the month they ask about, and cites the articles. The app and its test questions are in Indonesian.

The rules changed on 1 January 2024, so the same salary can have a different deduction in November 2023 and January 2024. An assistant that mixes the two sets of rules gives wrong numbers.

![A payroll question gets a worksheet for each month: Rp226,250 for November 2023 and Rp200,000 for January 2024, with the article behind each line. When a question leaves out the salary, the assistant asks for it, then answers Rp360,000 for March 2024.](docs/demo.gif)

[Watch the demo with full-size text (MP4)](docs/demo.mp4). The recording shows the live demo answering three questions with the Azure model, before the demo was shut down.

## How it works

```mermaid
flowchart LR
    Q[Question] --> P[Model reads the months<br>and salary data]
    P --> C{Complete and<br>in scope?}
    C -->|No| A[Ask for what is missing,<br>or say it cannot answer]
    C -->|Yes| T[Python calculates<br>each step of the deduction]
    C -->|Yes| S[Azure AI Search finds articles<br>in force that month]
    T --> W[Model writes<br>the explanation]
    S --> W
    W --> V[Python removes sentences<br>without valid support]
```

- **The model never calculates.** Python computes every deduction from the official rate tables. The page shows each step of the calculation with the article behind it, so payroll staff can check it by hand.
- **Articles are filtered by date before the search.** Each article has a start date, and ends when its replacement starts.
- **Every sentence needs a source.** Python removes a sentence if its article was not found, was not in force, or does not contain the amount it mentions.

**Stack.** Python 3.14 and FastAPI serve the HTML and JavaScript app. Azure AI Search combines keyword search with `text-embedding-3-small` vectors. Azure OpenAI runs `gpt-5.4-mini` through the Responses API with structured output. The evaluation runner tests paragraph search, query rewriting, model reranking, and full context. An OpenRouter judge calibrated against human labels grades the rule answers.

## Why the date filter matters

The original evaluation ran 30 questions once per configuration. The mean model cost per question was $0.0032 with the date filter and $0.0030 without it. Its rule questions needed 18 searches. Without the filter, **every search returned at least one article that did not apply** to the month in question, and 38 of the 90 results were invalid.

For example, for a payslip from November 2023, the unfiltered search returned Articles 8 and 10 of PMK 168/2023, a regulation that only applies from January 2024. [Filtered run](evals/runs/dengan-filter.md) · [Unfiltered run](evals/runs/tanpa-filter.md)

## Case study: the zakat answer that would underpay tax

After the first round of tuning, the assistant was tested on 10 new questions, three times each. The mean model cost per question in the three runs was $0.0095, $0.0103, and $0.0088. One payroll question asked whether the March deduction would change.

> An employee pays zakat through the company. Is the PPh 21 deduction on the March 2025 payslip lower because of it?

The assistant said yes every time, and cited a real article. The answer was wrong. Since 2024, the monthly deduction is a rate applied to gross pay. Zakat only counts in the last tax period of the year. A payroll team that followed the answer would have withheld too little.

1. **First guess: search missed the right article.** Article 15 sets the monthly method and was not in the results. With it added, the answer was still wrong in all three runs.
2. **Actual cause: the rule is spread over several articles.** Article 15 refers to Article 8 for the amount to tax, while Article 10 lists zakat as a deduction. The model combined them incorrectly.
3. **Fix: Python decides which method applies.** It gives the model that fact, along with the articles behind it. The answer was then correct in all three runs.

Compare the answers [before](evals/runs/soal-baru-1.md#baru-02) and [after](evals/runs/akhir-tahap-2-soal-baru.md#baru-02) (in Indonesian).

## Evaluation

The targets were set before the search code was written. The historical results below cover 30 questions run once at $0.0060 per question and 10 follow-up questions run once at $0.0112 per question. Costs exclude embeddings. [Original run](evals/runs/akhir-tahap-2.md) · [Follow-up run](evals/runs/akhir-tahap-2-soal-baru.md)

| Measure | Result | Target |
| --- | --- | --- |
| Deductions correct to the rupiah | 9 of 9 | 100% |
| Asks for missing details, or says it cannot answer | 7 of 7 | 100% |
| Rule answers correct and supported | 13 of 14 | ≥ 90% |
| Rule answers on 10 new questions | 7 of 10 | ≥ 90% |
| All required articles in the top five results | 11 of 14 | ≥ 90% |
| Average cost per question | $0.006 | Recorded |
| 95th percentile response time | 13.8 seconds | Recorded |

Both sets now count as development data. The zakat fix used one of the 10 follow-up questions. A separate set of 20 questions was reserved before retrieval tuning. Claude, an AI model that also helped build this project, graded the rule answers against written reference answers and the cited articles. An answer fails if a missing step or condition could lead to a wrong deduction.

[Questions and reference answers](evals/questions.yaml) · [Follow-up development questions](evals/new_questions.yaml) · [Full report](evals/runs/akhir-tahap-2.md)

### Development results

Each arm answered the same 40 questions three times. Of those questions, 24 ask about tax rules, nine require an exact calculation, and seven require clarification or a refusal. Each response counts once. [RAG report](evals/runs/dev-rag.md) · [Full-context report](evals/runs/dev-context.md)

| Measure | Original-question RAG | Full context | Target |
| --- | ---: | ---: | ---: |
| Correct and supported rule answers | 59/72 (81.9%) | 60/72 (83.3%) | ≥ 90% |
| All required articles in the top five | 60/72 (83.3%) | N/A | ≥ 90% for RAG |
| Deductions correct to the rupiah | 27/27 | 27/27 | 100% |
| Correctly asks for details or declines | 21/21 | 21/21 | 100% |
| Mean answer cost per question | $0.006831 | $0.013777 | Recorded |
| Answer latency, p95 | 11.4 s | 14.8 s | Recorded |
| Total judge cost | $0.110857 | $0.092621 | Recorded |

Answer costs exclude embeddings and judging. The judge graded 69 RAG answers and 65 full-context answers. The runner scored the rest automatically. On all three attempts at `baru-04`, RAG asked for a date that the question already supplied. Full context passed one more rule answer than RAG at about twice the mean answer cost. Under the selection rule, this qualified both arms for the held-out comparison.

### Do 64 articles need RAG?

On 20 held-out payroll questions, giving the model every article in force produced nine more correct, supported answers across 60 attempts. RAG cost less and responded faster. Both arms fell short of the 90% accuracy target. The question set was fixed before retrieval tuning, and a person checked its reference answers. Each arm answered it three times with the same answer model, date filter and calibrated judge. [Held-out questions and references](evals/holdout_questions.yaml) · [RAG report](evals/runs/uji-rag.md) · [Full-context report](evals/runs/uji-context.md)

| Held-out measure | Original-question RAG | Full context |
| --- | ---: | ---: |
| Questions × repetitions | 20 × 3 | 20 × 3 |
| Correct and supported rule answers | 36/60 (60%) | 45/60 (75%) |
| All required articles in the top five | 45/60 (75%) | N/A |
| Mean answer cost per question, excluding embeddings and judging | $0.008969 | $0.015587 |
| Answer latency, p95 | 13.0 s | 15.0 s |
| Total judge cost | $0.048126 | $0.048442 |

For the shop owner asking about two employees, RAG treated both salaries alike in all three attempts. Full context distinguished the household employee from the shop employee twice. It asked for the date on the third attempt. Four other questions accounted for 12 of the 15 full-context failures. Both arms asked for information already supplied or rejected the question on all three repetitions of each. One separate RAG failure was an Azure authentication service connection error and is included in the 36/60 score. [Shop question with RAG](evals/runs/uji-rag.md#uji-09-ulangan-1) · [Shop question with full context](evals/runs/uji-context.md#uji-09-ulangan-1) · [Azure failure](evals/runs/uji-rag.md#uji-01-ulangan-2)

For this corpus, full context gave the highest measured accuracy at about 74% higher answer cost and two additional seconds at p95. The app uses RAG. The held-out run measures the two fixed configurations and includes only rule questions. The calculation and clarification checks appear in the development results above.

### Judge calibration

A human reviewer graded 20 archived answers in a shuffled form with the original grades hidden. The reviewer accepted 12 and rejected 8. On one pass over these 20 answers, the OpenRouter judge (`qwen/qwen3.8-flash`) agreed on 18 (90%), meeting the 18/20 threshold on the first rubric. It accepted two answers the reviewer rejected for missing steps in the 2023 calculation. Both disagreements went in the lenient direction, so the judged accuracy figures may be slightly too high. The calibration cost $0.02764 in total. [Human labels](evals/labels.csv) · [Calibration report](evals/runs/judge-1.md)

### Retrieval experiments

Each run searched the same 24 development questions. A question passes recall@5 when all its required articles appear in the first five results for each requested month. Each change must improve recall and add at most three seconds to p95 compared with the best retained variant. Cost is mean model-token cost per question in USD and excludes embeddings.

| Search variant | Questions × repetitions | Recall@5 | Search p95 | Mean cost | Decision |
| --- | ---: | ---: | ---: | ---: | --- |
| [Original question, whole articles](evals/runs/cari-raw.md) | 24 × 1 | 20/24 (83%) | 1.1 s | $0.000000 | Baseline |
| [Model-generated concept queries](evals/runs/cari-rewrite.md) | 24 × 1 | 19/24 (79%) | 5.3 s | $0.001860 | Lower recall and higher latency |
| [Paragraph search, grouped by article](evals/runs/cari-ayat.md) | 24 × 1 | 19/24 (79%) | 0.9 s | $0.000000 | Lower recall |
| [Model reranks 20 whole articles](evals/runs/cari-rerank.md) | 24 × 3 | 63/72 (87.5%) | 12.4 s | $0.013480 | p95 increased by 11.3 s |

The app keeps the original-question search. Reranking found more required articles, but its p95 exceeded the allowed increase. Search quality here measures the retrieved articles. Answer accuracy requires a separate evaluation.

## Known limits

- The paragraph-index experiment splits on numeric markers at the start of a line. In Article 17 of UU 7/2021, paragraphs (2a) through (2e) stay in the chunk for paragraph (2). [Source text](pph21/data/text/uu-7-2021.md)
- It covers permanent employees with the same salary all year, from January 2022. It does not cover bonuses, holiday allowance (THR), civil servants, or tax filing.
- In the original-question baseline above, search missed at least one required article on 4 of the 24 development questions. Python supplies additional articles for facts it derives independently.
- RAG missed the distinction between a shop employee and someone employed only to run the owner’s household in all three answers to the same held-out question. [Question and graded answers](evals/runs/uji-rag.md#uji-09-ulangan-1)
- RAG asked for the month on all three attempts at a question that opened with "Pada Januari 2024". The parse prompt told the model to ignore background months. After the held-out run, the prompt was changed to read a month that opens a question as the tax period. This fix has not been checked against Azure, because the resources are gone. [January question](evals/runs/uji-rag.md#uji-12-ulangan-1)
- RAG rejected a question about four dependants with the input error `K/4` on all three attempts. After the held-out run, more than three dependants are counted as three, as PMK 101/2016 Pasal 1 allows. The answer states this limit, and an invalid status gets a plain message. [Dependant question](evals/runs/uji-rag.md#uji-14-ulangan-1)
- Both fixes came after the held-out run. The held-out scores above are from before the fixes, and those questions were not run again.
- The model occasionally inserts a word from another language.

## How the demo ran on Azure

The live demo ran on Azure Container Apps in Southeast Asia until December 2026. It was shut down to stop the monthly cost. The steps under "Run it yourself" rebuild it.

- The app signed in to Azure OpenAI, Azure AI Search, and the container registry with a managed identity, so it held no API keys. Its roles were AcrPull, Cognitive Services OpenAI User, and Search Index Data Reader. It could read the index but not change it.
- One small replica (0.25 CPU, 0.5 GiB) always ran. This kept the in-memory limit of 10 questions per visitor and 30 a day in place, and visitors did not wait for a cold start.
- Application Insights traced each request. Its Log Analytics workspace accepted at most 0.1 GB a day.
- Search ran on the free tier. At the daily question limit, the demo cost about $11–16 a month.
- CI runs the tests on every push and pull request. The image was built and deployed by hand.

## Run it yourself

You need [uv](https://docs.astral.sh/uv/), which installs Python 3.14 if needed. The tests run without an Azure account:

```bash
uv run pytest
```

To ask questions, you need an Azure OpenAI resource with `gpt-5.4-mini` and `text-embedding-3-small`, and an Azure AI Search service. Sign in with `az login`, then put both endpoints in `.env`:

```
AZURE_OPENAI_ENDPOINT=https://YOUR-RESOURCE.openai.azure.com/openai/v1/
AZURE_SEARCH_ENDPOINT=https://YOUR-SERVICE.search.windows.net
```

Your Azure account needs Cognitive Services OpenAI User on the Azure OpenAI resource. On the search service, it needs Search Service Contributor and Search Index Data Contributor, and the service must accept role-based access.

Build the search index once, then start the app at <http://localhost:8000>:

```bash
uv run --env-file .env python -m pph21.azure
uv run --env-file .env uvicorn pph21.main:app
```

Set `APPLICATIONINSIGHTS_CONNECTION_STRING` to trace each request through the API, search, and model in Application Insights. The traces record token counts and article IDs, but not the questions.

This is a portfolio project, not tax advice.
