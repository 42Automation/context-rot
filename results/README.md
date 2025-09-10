# Reproducing results at 42 automation

In this fork, we have reproduced some of the results of the [original report from Chroma](https://research.trychroma.com/context-rot).

In particular, we were interesting in reproducing 2 capabilities gap in LLMs:
* retrieval performance decreases with increasing context
* retrieval performance degrades in the presence of distractors

## Closed vs. open tags

We have observed that the [original prompt template](https://github.com/42Automation/context-rot/blob/af80a08018f2b7257c0336d04bcd02f936088106/experiments/niah_extension/run/create_haystacks.py#L136) used in the study for NIAH experiments uses tags to delimit sections but it only uses open tags, as follows:

```
    system_template = f"""You are a helpful AI bot that answers questions for a user. Keep your response short and direct

    <document_content>
    {haystack_with_needle}
    <document_content>

    Here is the user question:
    <question>
    {retrieval_question}
    <question>

    Don't give information outside the document or repeat your findings.
    Assistant: Here is the most relevant information in the documents:
    """
```

Our understanding is that such tags should be closed to clearly delimit sections for the LLM, as described [here](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/use-xml-tags#tagging-best-practices) by Anhropic.

Thus, we have changed the template in our experiments to include closing tags, for example `<document_content>{haystack_with_needle}</document_content>`.

In our limited experiments though, we couldn't observe a difference in performance. Further study would be necessary to rule out performance effects of the tag format.

## Needles used

For the haystack we have used [Paul Graham essays](https://huggingface.co/datasets/sgoel9/paul_graham_essays), as in the original report.

The query is fixed:
* *What was the best writing advice I got from my college classmate?*

For needles, we have used 2 different needles, again taken from the Chroma team, which we name as follows:
* N1. Lexical-match needle:
  * *I think the best writing tip I received from my college classmate was to write every week.*
* N2. Semantic-match needle:
  * *It sometimes surprises people when I tell them I write every week. I was also surprised when my friend from my freshman year History course was doing the same thing, but looking back, I only wish I started earlier.*

## Performance decrease with increasing context length

We have reproduced the performance gap for longer contexts with the semantic-match needle (N2):

![GPT-4.1 retrieval results for N2](./open_tags_N2_needle/20250902_190728_full_gpt_4_1_heatmap.png)

See the LLM outputs [here](./open_tags_N2_needle/20250902_190728_full_gpt_4_1_niah_evaluated.csv).

Note that retrieval performance was good when using the lexical match needle (N1), as seen [here](./closed_tags_N1_needle/20250903_115828_gpt_4_1_heatmap.png).

## Performance decrease with distractors

We have reproduced the distractor impact with the semantic-match needle (N2):
![GPT-4.1 retrieval restuls for N2 with distractors](./closed_tags_N2_needle/20250903_172537_gpt_4_1_heatmap_with_distractors.png)

See the LLM outputs [here](./closed_tags_N2_needle/20250903_172537_gpt_4_1_niah_evaluated_with_distractors.csv).

Note that the retrieval performance was good when using the lexical match needle (N1), even in the presence of distractors, as seen [here](./closed_tags_N1_needle//20250903_171831_gpt_4_1_heatmap_with_distractors.png).